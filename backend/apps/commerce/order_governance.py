# SPDX-License-Identifier: AGPL-3.0-only
"""Participant cancellation consent, private order support and manual held-transfer custody.

All writes lock the actor then order, recheck scope and append an audit atomically.
The custody ledger records operator assertions. It never calls a bank or PSP.
"""
from decimal import Decimal, InvalidOperation
from collections import Counter
import uuid
from django.conf import settings
from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from apps.accounts.models import User
from apps.accounts.services import require_user
from apps.accounts.administration import identifier
from apps.core.errors import DomainError, ErrorCode
from .demo_shipping import reference, digest, text
from . import orders, cancellations
from .models import (OrderPlacement, OrderSellerEntitlement, SellerOrderWork,
    OrderCancellationRequest, OrderCancellationExecution, CancellationConsent,
    OrderComplaint, OrderFunds, SellerObligationConfirmation, OrderGovernanceEvent)


def config():
    return settings.POLICY['order_governance']


def actor(request, permission=None, lock=False):
    """Read fresh identity, even for retries; role alone never grants staff access."""
    user=orders.actor(request,lock=lock)
    if permission and (user.role!='ADMIN' or not user.has_perm('commerce.'+permission)):
        raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    if not config()['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
    return user


def transfer_gate():
    if not config()['enabled'] or not config()['held_transfer_enabled']:
        raise DomainError(ErrorCode.FEATURE_DISABLED)


def amount_value(value,field='amount',allow_zero=False):
    try:
        amount=Decimal(str(value))
        if not amount.is_finite() or amount<0 or (not allow_zero and amount==0) or amount>=Decimal('1e18') or amount.as_tuple().exponent < -6:
            raise ValueError('Invalid amount')
        return Decimal(format(amount.normalize(),'f')) if amount else Decimal('0')
    except (ValueError,TypeError,InvalidOperation):raise DomainError(ErrorCode.VALIDATION_INVALID,field) from None


def party_ids(order):
    """Every historic seller is affected by a whole-order cancellation, including multi-store orders."""
    return {order.user_id} | set(order.seller_entitlements.values_list('seller_id',flat=True))


def participant(user,order,entitlement=None):
    if user.pk==order.user_id:return True
    rows=order.seller_entitlements.filter(seller=user,store__owner=user)
    if entitlement is not None:rows=rows.filter(pk=entitlement.pk)
    return user.role in ('SELLER','ADMIN') and rows.exists()


def scoped_order(user,order_id,lock=False,staff=False):
    row=(OrderPlacement.objects.select_for_update() if lock else OrderPlacement.objects).filter(pk=identifier(order_id,'orderId'),state__in=orders.CREATED).first()
    if row is None or (not staff and not participant(user,row)):raise DomainError(ErrorCode.NOT_FOUND,'orderId')
    return row


def check_revision(actual,expected):
    if type(expected) is not int or expected<1:raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedRevision')
    if actual!=expected:raise DomainError(ErrorCode.CONFLICT,'expectedRevision')


def active_cases(order,entitlement_id=None):
    rows=OrderComplaint.objects.filter(entitlement__placement=order,status='OPEN')
    return rows.filter(entitlement_id=entitlement_id).exists() if entitlement_id else rows.exists()


def preparation_holds(order,entitlement_id):
    """Persisted safety holds do not disappear when write APIs are disabled."""
    holds=[]
    from .multi_shop import validate_allocations,validate_obligations
    try:
        allocations=validate_allocations(order)
        validate_obligations(order,allocations)
    except DomainError:
        holds.append('PAYMENT_ALLOCATION_REVIEW_REQUIRED')
    if active_cases(order,entitlement_id):holds.append('ORDER_COMPLAINT_OPEN')
    funds=OrderFunds.objects.filter(placement=order,status='HELD')
    entitlement=OrderSellerEntitlement.objects.filter(pk=entitlement_id,placement=order).first()
    if entitlement and order.shop_allocations.exists():funds=funds.filter(allocation__store_id=entitlement.store_id)
    zero=bool(entitlement and order.shop_allocations.filter(store_id=entitlement.store_id,amount=0).exists())
    if order.payment_method=='HELD_TRANSFER' and not zero and not funds.exists():
        holds.append('PAYMENT_HOLD_REQUIRED')
    if order.payment_method=='FUZCAKE_WALLET':
        from .models import WalletOrderPayment
        payments=WalletOrderPayment.objects.filter(placement=order,status__in=['HELD','RELEASED'])
        if entitlement:payments=payments.filter(store_id=entitlement.store_id)
        if not zero and not payments.exists():holds.append('PAYMENT_HOLD_REQUIRED')
    return holds


def cancellation_summary(row,user):
    order=row.placement;required=party_ids(order)
    # The explicit request is the requester's consent. Other parties decide independently.
    accepted={row.requester_id} | set(row.consents.filter(accepted=True).values_list('actor_id',flat=True))
    decision=row.consents.filter(actor=user).first()
    return dict(id=row.pk,order_id=order.pk,status=row.status,revision=row.revision,
        requester_kind=row.requester_kind,reason=row.reason,message=row.message if user.pk==row.requester_id else row.context.get('counterparty_message',''),
        required_count=len(required),accepted_count=len(accepted & required),
        all_accepted=len(required)>=2 and bool(order.seller_entitlements.exists()) and required<=accepted and not row.consents.filter(accepted=False).exists(),
        my_decision='ACCEPTED' if user.pk==row.requester_id else ('ACCEPTED' if decision.accepted else 'REJECTED') if decision else 'PENDING')


def require_cancellation_consents(row):
    """Called under the same order lock immediately before reserving native cancellation."""
    if not cancellation_summary(row,row.requester)['all_accepted']:
        raise DomainError(ErrorCode.ORDER_CONSENT_REQUIRED)
    if active_cases(row.placement):raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)


def cancellation_inbox(request,order_id,before_id=None):
    user=actor(request);order=scoped_order(user,order_id)
    rows=cancellations.retained().filter(placement=order)
    if before_id is not None:rows=rows.filter(pk__lt=identifier(before_id,'beforeId'))
    return [cancellation_summary(row,user) for row in rows.order_by('-id')[:config()['page_size']]]


def decide_cancellation(request,id,client_reference,expected_revision,accepted):
    """A rejection closes the inquiry; agreement never sends a native cancellation."""
    ref=reference(client_reference)
    if type(accepted) is not bool:raise DomainError(ErrorCode.VALIDATION_INVALID,'accepted')
    hashed=digest([str(id),expected_revision,accepted])
    with transaction.atomic():
        user=actor(request,lock=True)
        preview=cancellations.retained().filter(pk=identifier(id)).first()
        if preview is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
        order=scoped_order(user,preview.placement_id,lock=True)
        row=OrderCancellationRequest.objects.select_for_update().get(pk=preview.pk)
        previous=CancellationConsent.objects.filter(actor=user,client_reference=ref).first()
        if previous:
            if previous.request_id!=row.pk or previous.digest!=hashed:raise DomainError(ErrorCode.CONFLICT,'clientReference')
            return cancellation_summary(row,user),False
        check_revision(row.revision,expected_revision)
        if user.pk==row.requester_id or row.status not in cancellations.ACTIVE:raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
        if OrderCancellationExecution.objects.filter(placement=order).exists():raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
        if CancellationConsent.objects.filter(request=row,actor=user).exists():raise DomainError(ErrorCode.CONFLICT)
        cancellations.prior(user,ref,hashed)
        CancellationConsent.objects.create(request=row,actor=user,client_reference=ref,digest=hashed,accepted=accepted)
        row.revision+=1
        if not accepted:row.status='REJECTED';row.closed_at=timezone.now()
        row.save(update_fields=['revision','status','closed_at','updated_at'])
        cancellations.append(row,user,ref,hashed,'PARTICIPANT_ACCEPTED' if accepted else 'PARTICIPANT_REJECTED')
        return cancellation_summary(row,user),True


def append(order,user,ref,hashed,kind,message='',complaint=None,evidence=None,funds=None):
    """Reserve extra capacity for finishing cases and monetary dispositions."""
    count=order.governance_events.count()
    if kind in ('COMPLAINT_OPENED','COMPLAINT_MESSAGE') and count>=config()['max_events_per_order']-2*config()['max_cases_per_order']-10:
        raise DomainError(ErrorCode.ORDER_GOVERNANCE_LIMIT)
    return OrderGovernanceEvent.objects.create(placement=order,actor=user,client_reference=ref,digest=hashed,
        kind=kind,message=message,complaint=complaint,evidence_reference=evidence,funds=funds)


def previous(user,ref,hashed,order):
    event=OrderGovernanceEvent.objects.filter(actor=user,client_reference=ref).first()
    if event and (event.digest!=hashed or event.placement_id!=order.pk):raise DomainError(ErrorCode.CONFLICT,'clientReference')
    return event


def complaint_projection(row):
    return dict(id=row.pk,order_id=row.entitlement.placement_id,entitlement_id=row.entitlement_id,
        status=row.status,revision=row.revision,category=row.category,details=row.details,resolution=row.resolution,
        created_at=row.created_at,closed_at=row.closed_at)


def complaints(request,order_id,staff=False,before_id=None):
    user=actor(request,'manage_order_complaints' if staff else None)
    order=scoped_order(user,order_id,staff=staff)
    rows=OrderComplaint.objects.filter(entitlement__placement=order).select_related('entitlement')
    if not staff and user.pk!=order.user_id:rows=rows.filter(entitlement__seller=user,entitlement__store__owner=user)
    if before_id is not None:rows=rows.filter(pk__lt=identifier(before_id,'beforeId'))
    return [complaint_projection(row) for row in rows.order_by('-id')[:config()['page_size']]]


def open_complaint(request,entitlement_id,client_reference,category,details,share_with_counterparty):
    """Explicit consent shares only the supplied text with this slice's counterparty and support."""
    ref=reference(client_reference)
    if share_with_counterparty is not True:raise DomainError(ErrorCode.OPERATION_ACK_REQUIRED,'shareWithCounterparty')
    if category not in ('NOT_RECEIVED','DAMAGED','WRONG_ITEM','PAYMENT','SELLER_OBLIGATION','BUYER_OBLIGATION','OTHER'):
        raise DomainError(ErrorCode.VALIDATION_INVALID,'category')
    details=text(details,'details',config()['message_max_length'],True)
    hashed=digest(['open',str(entitlement_id),category,details])
    with transaction.atomic():
        user=actor(request,lock=True)
        entitlement=OrderSellerEntitlement.objects.filter(pk=identifier(entitlement_id)).select_related('placement','store').first()
        if entitlement is None:raise DomainError(ErrorCode.NOT_FOUND,'entitlementId')
        order=scoped_order(user,entitlement.placement_id,lock=True)
        if not participant(user,order,entitlement):raise DomainError(ErrorCode.NOT_FOUND,'entitlementId')
        old=previous(user,ref,hashed,order)
        if old:return complaint_projection(old.complaint),False
        if OrderComplaint.objects.filter(entitlement__placement=order).count()>=config()['max_cases_per_order']:raise DomainError(ErrorCode.ORDER_GOVERNANCE_LIMIT)
        if OrderComplaint.objects.filter(entitlement=entitlement,opened_by=user,status='OPEN').exists():raise DomainError(ErrorCode.CONFLICT)
        # A completed payout cannot be undone locally; support remains available afterwards.
        row=OrderComplaint.objects.create(entitlement=entitlement,opened_by=user,category=category,details=details)
        fund_rows=OrderFunds.objects.select_for_update(of=('self',)).filter(placement=order,status='RELEASE_READY')
        fund_rows=fund_rows.filter(Q(allocation__isnull=True)|Q(allocation__store_id=entitlement.store_id))
        for funds in fund_rows.order_by('pk'):
            funds.status='HELD';funds.revision+=1;funds.save(update_fields=['status','revision'])
            append(order,user,uuid.uuid4(),digest(['complaint_hold',row.pk,funds.revision]),'RELEASE_HELD_BY_COMPLAINT',funds=funds)
        if order.payment_method=='FUZCAKE_WALLET':
            from .wallet_payments import pause_for_complaint
            pause_for_complaint(order,user,row)
        append(order,user,ref,hashed,'COMPLAINT_OPENED',complaint=row)
        return complaint_projection(row),True


def close_complaint(request,id,client_reference,expected_revision,message,withdraw=False):
    ref=reference(client_reference);message=text(message,'message',config()['message_max_length'],True)
    hashed=digest(['close',str(id),expected_revision,message,withdraw])
    with transaction.atomic():
        user=actor(request,None if withdraw else 'manage_order_complaints',lock=True)
        preview=OrderComplaint.objects.select_related('entitlement').filter(pk=identifier(id)).first()
        if preview is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
        order=scoped_order(user,preview.entitlement.placement_id,lock=True,staff=not withdraw)
        row=OrderComplaint.objects.select_for_update().get(pk=preview.pk)
        wallet_operator=order.payment_method=='FUZCAKE_WALLET' and settings.FUZCAKE_ENABLED and user.has_perm('commerce.manage_wallet_payments')
        if (withdraw and row.opened_by_id!=user.pk) or (not withdraw and user.pk in party_ids(order) and not wallet_operator):
            raise DomainError(ErrorCode.AUTH_FORBIDDEN)
        old=previous(user,ref,hashed,order)
        if old:return complaint_projection(old.complaint),False
        check_revision(row.revision,expected_revision)
        if row.status!='OPEN':raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
        row.status='WITHDRAWN' if withdraw else 'RESOLVED';row.resolution=message;row.closed_at=timezone.now();row.revision+=1
        row.save(update_fields=['status','resolution','closed_at','revision'])
        append(order,user,ref,hashed,'COMPLAINT_'+row.status,message,complaint=row)
        return complaint_projection(row),True



def select_funds(order,user,allocation_id=None,lock=False):
    rows=OrderFunds.objects.select_for_update(of=('self',)) if lock else OrderFunds.objects
    rows=rows.filter(placement=order).select_related('allocation')
    if allocation_id is not None:rows=rows.filter(allocation_id=identifier(allocation_id,'allocationId'))
    staff=user.role=='ADMIN' and user.has_perm('commerce.manage_held_order_funds')
    if user.pk!=order.user_id and not staff:
        rows=rows.filter(Q(allocation__isnull=True)|Q(allocation__seller=user,allocation__store__owner=user))
    batch=list(rows.order_by('pk')[:2])
    if len(batch)>1:raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_REQUIRED,'allocationId')
    if not batch and allocation_id is not None:raise DomainError(ErrorCode.NOT_FOUND,'allocationId')
    return batch[0] if batch else None


def funds_allocations(request,order_id,staff=False):
    user=actor(request,'manage_held_order_funds' if staff else None);order=scoped_order(user,order_id,staff=staff)
    rows=OrderFunds.objects.filter(placement=order).select_related('allocation').order_by('pk')
    if user.pk!=order.user_id and not staff:rows=rows.filter(Q(allocation__isnull=True)|Q(allocation__seller=user,allocation__store__owner=user))
    if rows.count()>100:raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
    return [funds_projection(row,user) for row in rows]


def funds_projection(row,user):
    """Seller never sees another store's amount or the shared order total."""
    from .shop_receipts import receipt_for
    order=row.placement;buyer=user.pk==order.user_id
    staff=user.role=='ADMIN' and user.has_perm('commerce.manage_held_order_funds')
    return dict(id=row.pk,allocation_id=row.allocation_id,store_id=row.allocation.store_id if row.allocation_id else None,order_id=order.pk,status=row.status,revision=row.revision,
        amount=row.amount if buyer or staff or row.allocation_id and row.allocation.seller_id==user.pk else None,currency=row.currency,
        buyer_completed=row.buyer_completed or bool(row.allocation_id and receipt_for(order,row.allocation.store_id,order.user_id)),sellers_completed=row.seller_confirmations.count(),
        sellers_required=1 if row.allocation_id else order.seller_entitlements.count(),source='MANUAL_PLATFORM_CUSTODY',
        bank_transfer_performed=False,psp_hold_verified=False,
        instructions=config()['transfer_instructions'] if buyer else '')


def funds(request,order_id,staff=False,allocation_id=None):
    user=actor(request,'manage_held_order_funds' if staff else None);order=scoped_order(user,order_id,staff=staff)
    row=select_funds(order,user,allocation_id)
    return funds_projection(row,user) if row else None


def funds_action(request,order_id,client_reference,expected_revision,action,operations_confirmed,
                 amount=None,currency=None,evidence_reference=None,allocation_id=None):
    """Record actual custody/disposition or explicit party completion; no external side effect.

    Staff statements require private evidence and a second operator for payout/refund.
    RELEASE_READY/REFUND_READY authorize a subsequent separately recorded disposition.
    """
    staff=action in ('RECORD_HELD','AUTHORIZE_RELEASE','AUTHORIZE_REFUND','RECORD_PAYOUT','RECORD_REFUND')
    if action not in ('BUYER_COMPLETE','SELLER_COMPLETE','RECORD_HELD','AUTHORIZE_RELEASE','AUTHORIZE_REFUND','RECORD_PAYOUT','RECORD_REFUND'):
        raise DomainError(ErrorCode.VALIDATION_INVALID,'action')
    if operations_confirmed is not True:raise DomainError(ErrorCode.OPERATION_ACK_REQUIRED)
    ref=reference(client_reference);proof=reference(evidence_reference) if staff else None
    if not staff and any(v is not None for v in (amount,currency,evidence_reference)):raise DomainError(ErrorCode.VALIDATION_INVALID)
    numeric=amount_value(amount) if staff else None
    values=[str(order_id),expected_revision,action,str(numeric),currency,str(proof)]
    if allocation_id is not None:values.append(str(identifier(allocation_id,'allocationId')))
    hashed=digest(values)
    # Read only native order facts outside local locks, then prove freshness again at commit.
    observer=actor(request,'manage_held_order_funds' if staff else None)
    transfer_gate();preview=scoped_order(observer,order_id,staff=staff)
    if staff and observer.pk in party_ids(preview):raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    if previous(observer,ref,hashed,preview):
        replay=select_funds(preview,observer,allocation_id)
        if replay is None:raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
        return funds_projection(replay,observer),False
    if preview.shop_allocations.exists():
        from . import order_client
        from .cancellation_execution import PREFLIGHT
        result=order_client.query(PREFLIGHT,{'id':preview.native_order_id})
        if not isinstance(result,dict) or result.get('order') is None:raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
        native=result['order']
    else:native,_=cancellations.read_native(preview)
    with transaction.atomic():
        user=actor(request,'manage_held_order_funds' if staff else None,lock=True)
        transfer_gate();order=scoped_order(user,order_id,lock=True,staff=staff)
        if staff and user.pk in party_ids(order):raise DomainError(ErrorCode.AUTH_FORBIDDEN)
        row=select_funds(order,user,allocation_id,lock=True)
        if row is None or order.payment_method!='HELD_TRANSFER':raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
        from .multi_shop import validate_allocations
        allocations=validate_allocations(order)
        if allocations:
            from .multi_shop import verify_unpaid
            verify_unpaid(order,native)
        from .multi_shop import validate_obligations
        validate_obligations(order,allocations)
        if allocations:
            allocation=next((a for a in allocations if a.pk==row.allocation_id),None)
            if allocation is None or (allocation.amount,allocation.currency)!=(row.amount,row.currency):raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
            selected=order.seller_entitlements.filter(store_id=allocation.store_id,seller_id=allocation.seller_id)
        else:
            if row.allocation_id is not None or row.amount!=order.expected_total:raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
            selected=order.seller_entitlements.all()
        store_id=row.allocation.store_id if row.allocation_id else None
        from .wallet_payments import blocked
        unresolved=blocked(order,store_id)
        old=previous(user,ref,hashed,order)
        if old:return funds_projection(row,user),False
        check_revision(row.revision,expected_revision)
        cancellations.cache_native(order,native)
        if action not in ('AUTHORIZE_REFUND','RECORD_REFUND'):
            verify_full_binding(order,native)
            from .multi_shop import validate_native_shares
            validate_native_shares(order,native)
        if order.state!='CREATED':raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
        if staff and (numeric!=row.amount or currency!=row.currency):raise DomainError(ErrorCode.CONFLICT,'amount')
        # The affected store's frozen escrow has its own complaint/cancellation holds.
        if action=='RECORD_HELD':
            if row.status!='AWAITING_PAYMENT' or unresolved or order.state!='CREATED' or order.snapshot['status'] not in ('UNCONFIRMED','UNFULFILLED') or order.snapshot['is_paid']:
                raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
            if Decimal(order.snapshot['total']['gross']['amount'])!=order.expected_total:raise DomainError(ErrorCode.CONFLICT,'amount')
            row.status='HELD';row.recorded_by=user
        elif action in ('BUYER_COMPLETE','SELLER_COMPLETE'):
            if row.status!='HELD' or unresolved:raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
            if action=='BUYER_COMPLETE':
                if user.pk!=order.user_id:raise DomainError(ErrorCode.AUTH_FORBIDDEN)
                if row.buyer_completed:raise DomainError(ErrorCode.CONFLICT)
                entitlements=list(selected)
                if not entitlements or any(not SellerOrderWork.objects.filter(entitlement=e,mode='MANUAL',status='HANDED_OVER',shipment__status='DELIVERED').exists() for e in entitlements):
                    raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
                if row.allocation_id:
                    from .shop_receipts import shipment_for,record_locked
                    entitlement=entitlements[0];shipment=shipment_for(entitlement)
                    record_locked(user,entitlement,ref,shipment.pk,shipment.revision)
                row.buyer_completed=True
            else:
                entitlement=selected.filter(seller=user,store__owner=user,store__is_suspended=False).first()
                if user.role not in ('SELLER','ADMIN') or entitlement is None:raise DomainError(ErrorCode.AUTH_FORBIDDEN)
                if not SellerOrderWork.objects.filter(entitlement=entitlement,mode='MANUAL',status='HANDED_OVER').exists():raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
                if row.seller_confirmations.filter(entitlement=entitlement).exists():raise DomainError(ErrorCode.CONFLICT)
                SellerObligationConfirmation.objects.create(funds=row,entitlement=entitlement,actor=user)
        elif action=='AUTHORIZE_RELEASE':
            if order.snapshot['is_paid'] or Decimal(order.snapshot['total_charged']['amount'])!=0 or Decimal(order.snapshot['total']['gross']['amount'])!=order.expected_total:
                raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
            ids=set(selected.values_list('pk',flat=True))
            confirmed=set(row.seller_confirmations.values_list('entitlement_id',flat=True))
            from .shop_receipts import receipt_for
            buyer_done=row.buyer_completed or bool(row.allocation_id and receipt_for(order,store_id,order.user_id))
            if row.status!='HELD' or unresolved or not buyer_done or not ids or ids!=confirmed or order.snapshot['status']=='CANCELED':raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
            # A whole-order amount cannot be paid to multiple stores without allocation accounting.
            if len(ids)!=1:raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_REQUIRED)
            row.status='RELEASE_READY'
        elif action=='AUTHORIZE_REFUND':
            if row.status!='HELD' or active_cases(order) or order.snapshot['status']!='CANCELED':raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
            requests=list(OrderCancellationRequest.objects.filter(placement=order,status='COMPLETED'))
            if not any(cancellation_summary(req,user)['all_accepted'] for req in requests):raise DomainError(ErrorCode.ORDER_CONSENT_REQUIRED)
            row.status='REFUND_READY'
        else:
            expected='RELEASE_READY' if action=='RECORD_PAYOUT' else 'REFUND_READY'
            if row.status!=expected or unresolved:raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
            if action=='RECORD_PAYOUT' and (order.snapshot['status']=='CANCELED' or order.snapshot['is_paid'] or Decimal(order.snapshot['total_charged']['amount'])!=0 or Decimal(order.snapshot['total']['gross']['amount'])!=order.expected_total):
                raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
            if action=='RECORD_REFUND' and order.snapshot['status']!='CANCELED':raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
            if row.recorded_by_id==user.pk:raise DomainError(ErrorCode.AUTH_FORBIDDEN)
            row.status='PAID_OUT' if action=='RECORD_PAYOUT' else 'REFUNDED'
        row.revision+=1;row.save(update_fields=['status','revision','recorded_by','buyer_completed'])
        append(order,user,ref,hashed,action,evidence=proof,funds=row)
        return funds_projection(row,user),True


def event_projection(event,user,staff=False):
    """Do not expose account IDs or another store's private case through audit data."""
    return dict(id=event.pk,kind=event.kind,message=event.message,created_at=event.created_at,
        actor_kind='CUSTOMER' if event.actor_id==event.placement.user_id else 'SELLER' if event.placement.seller_entitlements.filter(seller_id=event.actor_id).exists() else 'SUPPORT',
        evidence_reference=event.evidence_reference if staff else None)


def event_page(rows,user,staff=False,before_id=None):
    if before_id is not None:rows=rows.filter(pk__lt=identifier(before_id,'beforeId'))
    return [event_projection(row,user,staff) for row in rows.select_related('placement').order_by('-id')[:config()['page_size']]]


def funds_history(request,order_id,staff=False,before_id=None,allocation_id=None):
    user=actor(request,'manage_held_order_funds' if staff else None)
    order=scoped_order(user,order_id,staff=staff)
    funds=select_funds(order,user,allocation_id)
    rows=order.governance_events.filter(complaint__isnull=True)
    if order.shop_allocations.exists():rows=rows.filter(funds=funds)
    return event_page(rows,user,staff,before_id)


def complaint_messages(request,id,before_id=None):
    current=actor(request)
    staff=current.role=='ADMIN' and current.has_perm('commerce.manage_order_complaints')
    row=OrderComplaint.objects.select_related('entitlement__placement').filter(pk=identifier(id)).first()
    if row is None or not (staff or participant(current,row.entitlement.placement,row.entitlement)):
        raise DomainError(ErrorCode.NOT_FOUND,'id')
    return event_page(OrderGovernanceEvent.objects.filter(complaint=row),current,False,before_id)


def message_complaint(request,id,client_reference,expected_revision,message,share_with_counterparty):
    """Append a shared plain-text reply without resolving the case or modifying money."""
    ref=reference(client_reference);message=text(message,'message',config()['message_max_length'],True)
    if share_with_counterparty is not True:raise DomainError(ErrorCode.OPERATION_ACK_REQUIRED)
    hashed=digest(['reply',str(id),expected_revision,message])
    with transaction.atomic():
        user=actor(request,lock=True)
        staff=user.role=='ADMIN' and user.has_perm('commerce.manage_order_complaints')
        preview=OrderComplaint.objects.select_related('entitlement').filter(pk=identifier(id)).first()
        if preview is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
        order=scoped_order(user,preview.entitlement.placement_id,lock=True,staff=staff)
        row=OrderComplaint.objects.select_for_update().get(pk=preview.pk)
        if not (staff or participant(user,order,row.entitlement)):raise DomainError(ErrorCode.NOT_FOUND,'id')
        old=previous(user,ref,hashed,order)
        if old:return complaint_projection(row),False
        check_revision(row.revision,expected_revision)
        if row.status!='OPEN':raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE)
        append(order,user,ref,hashed,'COMPLAINT_MESSAGE',message,complaint=row)
        row.revision+=1;row.save(update_fields=['revision'])
        return complaint_projection(row),True


def verify_full_binding(order,native):
    """Protect custody/payout from a same-price replacement of the frozen order contents."""
    try:
        expected=Counter();actual=Counter();stores={}
        for line in order.seller_snapshot:
            key=(line['product_id'],line['variant_id']);expected[key]+=line['quantity']
            store=(line['store_id'],line['seller_id']);stores[store]=stores.get(store,0)+line['quantity']
        for line in native['lines']:
            actual[(line['variant']['product']['id'],line['variant']['id'])]+=line['quantity']
        entitlements={(e.store_id,e.seller_id):e.quantity for e in order.seller_entitlements.all()}
        if not expected or actual!=expected or stores!=entitlements:raise ValueError('Incomplete historical binding')
    except (KeyError,TypeError,ValueError):raise DomainError(ErrorCode.SELLER_ORDER_MAPPING_CHANGED) from None


def participants(request,order_id):
    """Expose only public store identity and local entitlement handles needed to raise a scoped case."""
    user=actor(request);order=scoped_order(user,order_id)
    rows=order.seller_entitlements.select_related('store')
    if user.pk!=order.user_id:rows=rows.filter(seller=user,store__owner=user)
    return [dict(id=e.pk,order_id=order.pk,store_id=e.store_id,store_name=e.store.name) for e in rows.order_by('pk')]
