# SPDX-License-Identifier: AGPL-3.0-only
"""One durable, explicit native cancellation attempt per unpaid COD order.

Saleor orderCancel has no client idempotency or expected-version input. A lost
response is therefore never retried, even under a new UUID or a new inquiry.
"""
import uuid
from decimal import Decimal
from collections import Counter
from django.conf import settings
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from apps.core.errors import DomainError, ErrorCode
from apps.accounts.administration import identifier
from apps.accounts.models import User
from apps.stores.models import Store
from . import cancellations as c, orders, order_client
from .demo_shipping import reference, digest, text
from .models import OrderPlacement, OrderCancellationExecution as Execution, DemoShipmentEvent, SellerOrderWork, OrderSellerEntitlement

EXTRA='''authorizeStatus totalAuthorized{amount currency} transactions{id} payments{id}
    giftCards{id} fulfillments{id} metadata{key value}'''
PREFLIGHT='query($id:ID!){order(id:$id){'+orders.PROOF_FIELDS+' '+EXTRA+'}}'
CANCEL='mutation($id:ID!){orderCancel(id:$id){errors{code} order{'+orders.FIELDS+'}}}'


def actor(request,lock=False):
    user=c.actor(request,staff=True,lock=lock)
    if not user.has_perm('commerce.execute_order_cancellations'):raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    if not c.config()['execution_enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
    return user


def replay(user,ref,hashed):
    previous=Execution.objects.filter(actor=user,client_reference=ref).first()
    if previous:
        if previous.digest!=hashed:raise DomainError(ErrorCode.CONFLICT,'clientReference')
        if previous.request_id is None or not c.retained().filter(pk=previous.request_id).exists():
            raise DomainError(ErrorCode.CANCELLATION_EXPIRED,'clientReference')
        if previous.request.requester_kind=='SELLER':seller_gate(user)
        return c.project(previous.request,True),False


def seller_gate(user):
    if not user.has_perm('commerce.execute_seller_order_cancellations'):raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    if not c.config()['seller_execution_enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)


def local_guard(user,row,order,expected_revision):
    c.check_revision(row,expected_revision)
    if order.payment_method=='HELD_TRANSFER' and not user.has_perm('commerce.execute_held_transfer_cancellations'):
        raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    if order.payment_method=='FUZCAKE_WALLET' and not user.has_perm('commerce.manage_wallet_payments'):
        raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    if user.pk in (row.requester_id,order.user_id) and not (order.payment_method=='FUZCAKE_WALLET' and settings.FUZCAKE_ENABLED and user.has_perm('commerce.manage_wallet_payments')):
        raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    if row.requester_kind not in ('CUSTOMER','SELLER') or row.status!='AWAITING_NATIVE_CANCELLATION' or row.attention_reasons:raise DomainError(ErrorCode.CANCELLATION_STATE)
    if row.requester_kind=='SELLER':seller_gate(user)
    from apps.auctions.checkout import cancellable_review
    from .multi_shop import cancellable_review as cancellable_multi_shop
    if (order.state!='CREATED' and not cancellable_review(order) and not cancellable_multi_shop(order)) or c.eligibility(order,order.snapshot):raise DomainError(ErrorCode.CANCELLATION_STATE)
    if Execution.objects.filter(placement=order).exists():raise DomainError(ErrorCode.CONFLICT,'orderId')
    if SellerOrderWork.objects.filter(entitlement__placement=order,status='HANDED_OVER').exists():raise DomainError(ErrorCode.CANCELLATION_STATE)
    if DemoShipmentEvent.objects.filter(shipment__placement=order).exclude(status__in=['CREATED','CANCELED']).exists():
        raise DomainError(ErrorCode.CANCELLATION_STATE)


def seller_scope(row,order,native,lock=False):
    """Prove full native coverage from historical bindings, never today's SKU/catalog ownership."""
    if row.requester_kind!='SELLER':return
    entitlement=OrderSellerEntitlement.objects.filter(pk=row.entitlement_id,placement=order,seller_id=row.requester_id).first()
    if entitlement is None:raise DomainError(ErrorCode.SELLER_ORDER_MAPPING_CHANGED)
    stores=Store.objects.select_for_update() if lock else Store.objects
    store=stores.filter(pk=entitlement.store_id,owner_id=row.requester_id,is_suspended=False).first()
    if store is None or not User.objects.filter(pk=row.requester_id,is_active=True,role__in=['SELLER','ADMIN']).exists():
        raise DomainError(ErrorCode.CANCELLATION_STATE)
    if order.shop_allocations.exists():
        from .multi_shop import validate_allocations
        from .order_governance import verify_full_binding
        validate_allocations(order)
        verify_full_binding(order,native)
        return
    if OrderSellerEntitlement.objects.filter(placement=order).exclude(pk=entitlement.pk).exists():
        raise DomainError(ErrorCode.SELLER_ORDER_MAPPING_CHANGED)
    try:
        expected=Counter()
        if not isinstance(order.seller_snapshot,list) or not order.seller_snapshot:raise ValueError('Missing historical binding')
        for line in order.seller_snapshot:
            if line['store_id']!=store.pk or line['seller_id']!=row.requester_id:raise ValueError('Another historical seller')
            if type(line['quantity']) is not int or line['quantity']<1:raise ValueError('Invalid historical quantity')
            if any(not isinstance(line[key],str) or not 1<=len(line[key])<=255 for key in ('product_id','variant_id')):raise ValueError('Invalid historical identity')
            expected[(line['product_id'],line['variant_id'])]+=line['quantity']
        actual=Counter()
        for line in native['lines']:
            variant=line['variant']
            if any(not isinstance(value,str) or not 1<=len(value)<=255 for value in (variant['product']['id'],variant['id'])):raise ValueError('Invalid native identity')
            actual[(variant['product']['id'],variant['id'])]+=line['quantity']
        if actual!=expected or sum(expected.values())!=entitlement.quantity:raise ValueError('Incomplete whole order coverage')
    except (KeyError,TypeError,ValueError):raise DomainError(ErrorCode.SELLER_ORDER_MAPPING_CHANGED) from None


def native_guard(native,order,expected):
    native_id,snapshot=orders.native_order(native,order)
    if native_id!=order.native_order_id:orders.invalid_provider()
    if parse_datetime(snapshot['updated_at'])!=expected:raise DomainError(ErrorCode.CONFLICT,'expectedOrderUpdatedAt')
    if c.eligibility(order,snapshot):raise DomainError(ErrorCode.CANCELLATION_STATE)
    # Missing financial facts are not evidence of an unpaid order.
    if any(native.get(key)!=[] for key in ('transactions','payments','giftCards','fulfillments')):
        raise DomainError(ErrorCode.CANCELLATION_STATE)
    if native.get('authorizeStatus')!='NONE' or Decimal(orders.money(native.get('totalAuthorized'),order.currency)['amount'])!=0:
        raise DomainError(ErrorCode.CANCELLATION_STATE)
    metadata=native.get('metadata')
    if not isinstance(metadata,list) or [item.get('value') for item in metadata if isinstance(item,dict) and item.get('key')=='cxtra.payment_method']!=[order.payment_method]:
        raise DomainError(ErrorCode.CANCELLATION_STATE)
    return snapshot


def reserve(request,id,ref,hashed,expected_revision,expected,native,message,note):
    # Fail before any write if wrapped in ATOMIC_REQUESTS/GraphQL atomic mutation.
    with transaction.atomic(durable=True):
        user=actor(request)
        previous=replay(user,ref,hashed)
        if previous:return None,previous
        c.prior(user,ref,hashed)
        preview=c.retained().filter(pk=id).first()
        if preview is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
        # Seller status changes take user locks. Lock both identities in stable order
        # before the order, consistent with account/onboarding administration.
        locked_ids={user.pk}
        if preview.requester_kind=='SELLER':locked_ids.add(preview.requester_id)
        list(User.objects.select_for_update().filter(pk__in=sorted(locked_ids)).order_by('pk'))
        user=actor(request,lock=True)
        previous=replay(user,ref,hashed)
        if previous:return None,previous
        c.prior(user,ref,hashed)
        order=OrderPlacement.objects.select_for_update().get(pk=preview.placement_id)
        _,row=c.bound(request,id,staff=True,lock=True)
        if row.requester_kind!=preview.requester_kind or row.requester_id!=preview.requester_id:raise DomainError(ErrorCode.CONFLICT,'id')
        local_guard(user,row,order,expected_revision)
        if row.native_updated_at!=expected:raise DomainError(ErrorCode.CONFLICT,'expectedOrderUpdatedAt')
        snapshot=native_guard(native,order,expected)
        seller_scope(row,order,native,lock=True)
        from .order_governance import require_cancellation_consents
        require_cancellation_consents(row)
        if parse_datetime(snapshot['updated_at'])<parse_datetime(order.snapshot['updated_at']):raise DomainError(ErrorCode.CONFLICT,'order')
        c.cache_native(order,native)
        execution=Execution.objects.create(placement=order,request=row,actor=user,client_reference=ref,digest=hashed)
        row.revision+=1;row.save(update_fields=['revision','updated_at'])
        c.append(row,user,ref,hashed,'NATIVE_CANCEL_RESERVED',message,note)
        return execution,None


def finalize(execution_id,native=None,rejected=False):
    with transaction.atomic():
        preview=Execution.objects.get(pk=execution_id)
        order=OrderPlacement.objects.select_for_update().get(pk=preview.placement_id)
        execution=Execution.objects.select_for_update().get(pk=execution_id)
        row=c.Request.objects.select_for_update().get(pk=execution.request_id)
        if native is not None:
            native_id,snapshot=orders.native_order(native,order)
            if native_id!=order.native_order_id or snapshot['status']!='CANCELED':orders.invalid_provider()
            c.cache_native(order,native)
            execution.state='CONFIRMED';execution.confirmation_source='SALEOR_RESPONSE'
            row.native_status='CANCELED';row.native_updated_at=parse_datetime(snapshot['updated_at']);row.observed_at=timezone.now();row.attention_reasons=[]
            if row.status in c.ACTIVE:
                row.status='COMPLETED';row.closed_at=timezone.now()
        elif execution.state=='CONFIRMED':return c.project(row,True)
        else:execution.state='REJECTED' if rejected else 'UNKNOWN'
        execution.save(update_fields=['state','confirmation_source','updated_at'])
        row.revision+=1
        row.save(update_fields=['status','closed_at','native_status','native_updated_at','observed_at','attention_reasons','revision','updated_at'])
        c.append(row,execution.actor,uuid.uuid4(),digest(['execution',execution.pk,execution.state,row.revision]),
            'NATIVE_CANCEL_'+execution.state,source='SALEOR_WRITE')
        return c.project(row,True)


def execute(request,id,client_reference,expected_revision,expected_order_updated_at,message,internal_note=''):
    user=actor(request);id=identifier(id);ref=reference(client_reference);expected=orders.timestamp(expected_order_updated_at)
    message=text(message,'message',c.config()['message_max_length'],True)
    note=text(internal_note,'internalNote',c.config()['message_max_length'])
    hashed=digest(['execute',id,expected_revision,expected.isoformat(),message,note])
    previous=replay(user,ref,hashed)
    if previous:return previous
    c.prior(user,ref,hashed)
    _,row=c.bound(request,id,staff=True)
    local_guard(user,row,row.placement,expected_revision)
    data=order_client.query(PREFLIGHT,{'id':row.placement.native_order_id})
    if not isinstance(data,dict) or not isinstance(data.get('order'),dict):orders.invalid_provider()
    native_guard(data['order'],row.placement,expected)
    seller_scope(row,row.placement,data['order'])
    execution,previous=reserve(request,id,ref,hashed,expected_revision,expected,data['order'],message,note)
    if previous:return previous
    try:
        # No native capability is supplied by the client and no automatic write retry exists.
        user=actor(request)
        if execution.request.requester_kind=='SELLER':seller_gate(user)
        result=order_client.query(CANCEL,{'id':execution.placement.native_order_id})
        result=result.get('orderCancel') if isinstance(result,dict) else None
        if not isinstance(result,dict) or not isinstance(result.get('errors'),list):orders.invalid_provider()
        if result.get('order') is not None:
            if result['errors']:orders.invalid_provider()
            return finalize(execution.pk,result['order']),True
        # Only the pinned validation rejection is definite; all other failures stay unresolved.
        rejected=bool(result['errors']) and all(isinstance(error,dict) and error.get('code')=='CANNOT_CANCEL_ORDER' for error in result['errors'])
        return finalize(execution.pk,rejected=rejected),True
    except Exception:
        # The intent has already committed. Neither network nor local finalization failure
        # may erase the latch, unlock the review hold or cause another native attempt.
        try:return finalize(execution.pk),True
        except Exception:raise DomainError(ErrorCode.CANCELLATION_OUTCOME_UNKNOWN) from None
