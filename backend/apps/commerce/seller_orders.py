# SPDX-License-Identifier: AGPL-3.0-only
"""Native-bound actual/demo store preparation and handover records; no native fulfillment writes."""
import uuid
from collections import Counter
from django.conf import settings
from django.db import transaction
from django.db.models import Q, Count
from django.utils import timezone
from apps.accounts.administration import identifier
from apps.core.errors import DomainError, ErrorCode
from . import orders, cancellations
from .seller_delivery import external_fee,tracking_url,accepted_arrangement,normalize_carrier,HISTORICAL_CARRIERS as CARRIERS
from apps.core import provenance as pr
from .demo_shipping import reference, digest, text
from .models import OrderPlacement, OrderSellerEntitlement, OrderCancellationRequest, OrderCancellationExecution, OrderReceiptConfirmation, SellerOrderWork, SellerOrderWorkEvent, DemoShipment, DemoShipmentEvent, OrderCarrierChange

NEXT={'NEW':'ACCEPTED','ACCEPTED':'PACKING','PACKING':'READY_FOR_HANDOVER','READY_FOR_HANDOVER':'HANDED_OVER'}
STATUSES=tuple(NEXT)+('HANDED_OVER',)


def config():return settings.POLICY['seller_orders']


def actor(request,lock=False):
    user=orders.actor(request,lock=lock)
    if user.role not in ('SELLER','ADMIN'):raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    if not config()['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
    return user


def scoped(user):
    return OrderSellerEntitlement.objects.filter(seller=user,store__owner=user,placement__state__in=orders.CREATED)


def bound(request,id,lock=False):
    user=actor(request,lock)
    entitlement=scoped(user).select_related('store','placement').filter(pk=identifier(id)).first()
    if entitlement is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
    return user,entitlement


def cancellation_hold(placement_id,entitlement_id):
    """A buyer hold applies to the order; a seller hold applies only to the corresponding store slice."""
    # An irreversible whole-order attempt also holds legacy shipments without a store slice.
    if OrderCancellationExecution.objects.filter(placement_id=placement_id,state__in=['SUBMITTING','UNKNOWN']).exists():return True
    return OrderCancellationRequest.objects.filter(placement_id=placement_id,status__in=cancellations.ACTIVE).filter(
        Q(requester_kind='CUSTOMER')|Q(requester_kind='SELLER',entitlement_id=entitlement_id)).exists()


def holds(entitlement,work):
    result=[];order=entitlement.placement
    from .order_governance import preparation_holds
    result.extend(preparation_holds(order,entitlement.pk))
    if entitlement.store.is_suspended:result.append('STORE_SUSPENDED')
    if cancellation_hold(order.pk,entitlement.pk):result.append('CANCELLATION_REVIEW_REQUIRED')
    if order.state=='CREATED_REVIEW_REQUIRED':result.append('ORDER_REQUIRES_REVIEW')
    if order.snapshot['status'] not in ('UNCONFIRMED','UNFULFILLED'):result.append('NATIVE_STATE_REQUIRES_REVIEW')
    if OrderReceiptConfirmation.objects.filter(placement=order).exists():result.append('BUYER_RECEIPT_ALREADY_CONFIRMED')
    if work is None:result.append('REFRESH_REQUIRED')
    elif work.snapshot['native_updated_at']!=order.snapshot['updated_at']:result.append('REFRESH_REQUIRED')
    if work and work.status=='READY_FOR_HANDOVER' and OrderCarrierChange.objects.filter(entitlement=entitlement,status='PENDING').exists():
        result.append('CARRIER_CHANGE_PENDING')
    return result


def project(entitlement,work=None):
    if work is None:work=SellerOrderWork.objects.filter(entitlement=entitlement).first()
    blockers=holds(entitlement,work)
    arrangement=accepted_arrangement(entitlement)
    selected_code=arrangement.get('carrier_code') or ''
    selected_name=(arrangement.get('carrier') or {}).get('name') or CARRIERS.get(selected_code,{}).get('name',selected_code)
    return dict(selected_carrier_code=selected_code,selected_carrier_name=selected_name,delivery_revision=entitlement.delivery_revision,
        delivery_option_name=arrangement.get('name',''),delivery_instructions=arrangement.get('instructions',''),
        delivery_fee_notice=arrangement.get('fee_notice',''),delivery_fee_payer=arrangement.get('fee_payer',''),
        handover_reference=work.shipment.handover_reference if work and work.shipment_id else '',
        carrier_fee_external=external_fee(entitlement),id=entitlement.pk,order_id=entitlement.placement_id,store_id=entitlement.store_id,number=entitlement.placement.snapshot['number'],
        status=work.status if work else 'NEW',revision=work.revision if work else 0,snapshot_revision=work.snapshot_revision if work else 0,
        created_at=entitlement.placement.created_at,item_count=entitlement.quantity,
        has_snapshot=work is not None,lines=work.snapshot['lines'] if work else (entitlement.line_snapshot or []),native_status=entitlement.placement.snapshot['status'],
        observed_at=work.observed_at if work else None,source=('SELLER_ORDER_PREPARATION' if work.mode=='MANUAL' else 'SELLER_DEMO_WORKFLOW') if work else 'UNRECORDED',line_source='SALEOR_ORDER_LINES',is_demo=work.mode=='DEMO' if work else False,
        native_write_performed=False,hold_reasons=blockers,can_advance=not blockers and work.status in NEXT,
        shipment_id=work.shipment_id if work else None,
        display_status={'NEW':'AWAITING_SELLER_CONFIRMATION','ACCEPTED':'CONFIRMED_PREPARING','PACKING':'CONFIRMED_PREPARING','READY_FOR_HANDOVER':'READY_FOR_HANDOVER','HANDED_OVER':'HANDED_TO_CARRIER'}[work.status if work else 'NEW'],
        shipping_fee=work.shipping_fee if work else None,shipping_currency=work.shipping_currency if work else '',
        carrier=work.shipment.carrier if work and work.shipment_id else '',
        tracking_number=work.shipment.tracking_number if work and work.shipment_id else '')


def detail(request,id):
    _,entitlement=bound(request,id)
    return project(entitlement)


def listing(request,first=None,before_id=None,status=None,search=None):
    user=actor(request);size=config()['page_size'] if first is None else first
    if type(size) is not int or not 1<=size<=config()['page_size']:raise DomainError(ErrorCode.VALIDATION_INVALID,'first')
    rows=scoped(user).select_related('store','placement')
    if search is not None:
        search=search.strip()
        if len(search)>120:raise DomainError(ErrorCode.VALIDATION_INVALID,'search')
        if search:
            rows=rows.filter(Q(placement__snapshot__number__icontains=search.lstrip('#')) |
                Q(line_snapshot__icontains=search) | Q(seller_work__snapshot__lines__icontains=search))
    if before_id is not None:rows=rows.filter(pk__lt=identifier(before_id,'beforeId'))
    if status is not None:
        if status not in STATUSES+('PREPARING',):raise DomainError(ErrorCode.VALIDATION_INVALID,'status')
        if status=='NEW':rows=rows.filter(Q(seller_work__status='NEW')|Q(seller_work__isnull=True))
        elif status=='PREPARING':rows=rows.filter(seller_work__status__in=['ACCEPTED','PACKING'])
        else:rows=rows.filter(seller_work__status=status)
    batch=list(rows.order_by('-id')[:size+1]);items=batch[:size]
    return dict(items=[project(item) for item in items],has_next_page=len(batch)>size,end_id=items[-1].pk if items else None)


def summary(request):
    """Whole authorized inbox counts; independent of page cursor and without native requests."""
    user=actor(request)
    return scoped(user).aggregate(total=Count('pk'),
        new=Count('pk',filter=Q(seller_work__isnull=True)|Q(seller_work__status='NEW')),
        preparing=Count('pk',filter=Q(seller_work__status__in=['ACCEPTED','PACKING'])),
        ready=Count('pk',filter=Q(seller_work__status='READY_FOR_HANDOVER')),
        handed_over=Count('pk',filter=Q(seller_work__status='HANDED_OVER')),
        review_required=Count('pk',filter=Q(placement__state='CREATED_REVIEW_REQUIRED')))


def slice_snapshot(native,order,entitlement):
    """Verify exact frozen product/variant quantities before exposing this store's own names, SKUs or prices."""
    _,snapshot=orders.native_order(native,order)
    try:
        expected=Counter()
        for line in order.seller_snapshot:
            if line['store_id']==entitlement.store_id and line['seller_id']==entitlement.seller_id:
                expected[(line['product_id'],line['variant_id'])]+=line['quantity']
        if not expected or sum(expected.values())!=entitlement.quantity:raise ValueError('Missing historical slice')
        actual=Counter();lines=[]
        for value,projection in zip(native['lines'],snapshot['lines'],strict=True):
            variant=value['variant']
            if variant is None:raise ValueError('Deleted native variant')
            key=(variant['product']['id'],variant['id'])
            if key in expected:
                actual[key]+=value['quantity'];lines.append(projection)
        if actual!=expected or len(lines)>config()['max_lines']:raise ValueError('Changed order slice')
        return dict(native_status=snapshot['status'],native_updated_at=snapshot['updated_at'],lines=lines)
    except (KeyError,TypeError,ValueError):raise DomainError(ErrorCode.SELLER_ORDER_MAPPING_CHANGED) from None


def refresh(request,id,mode='DEMO'):
    """Explicit native query; network runs outside locks, and identity/store/line binding is checked again before cache persistence."""
    _,preview=bound(request,id);pr.gate(mode)
    native,_=cancellations.read_native(preview.placement)
    with transaction.atomic():
        actor(request,lock=True)
        order=OrderPlacement.objects.select_for_update().get(pk=preview.placement_id)
        _,entitlement=bound(request,id)
        entitlement.placement=order
        from .multi_shop import validate_native_shares
        validate_native_shares(order,native)
        snapshot=slice_snapshot(native,order,entitlement)
        cancellations.cache_native(order,native)
        work=SellerOrderWork.objects.select_for_update().filter(entitlement=entitlement).first()
        hashed=digest(snapshot)
        if work is None:work=SellerOrderWork.objects.create(entitlement=entitlement,snapshot=snapshot,snapshot_digest=hashed,observed_at=timezone.now(),mode=mode)
        else:
            pr.require(work,mode)
            if work.snapshot_digest!=hashed:work.snapshot_revision+=1;work.snapshot=snapshot;work.snapshot_digest=hashed
            work.observed_at=timezone.now();work.save(update_fields=['snapshot','snapshot_digest','snapshot_revision','observed_at','updated_at'])
        return project(entitlement,work)


def history(request,id):
    _,entitlement=bound(request,id)
    work=SellerOrderWork.objects.filter(entitlement=entitlement).first()
    if work is None:return []
    return [dict(id=e.pk,status=e.status,revision=e.revision,snapshot_revision=e.snapshot_revision,snapshot=e.snapshot,message=e.message,
        internal_note=e.internal_note,created_at=e.created_at) for e in work.events.order_by('revision')]


def buyer_progress(request,order_id):
    order=orders.owned(request,id=order_id)
    if order.state not in orders.CREATED:raise DomainError(ErrorCode.NOT_FOUND,'orderId')
    if not config()['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
    result=[]
    for work in SellerOrderWork.objects.select_related('entitlement__store').filter(entitlement__placement=order).order_by('entitlement_id'):
        result.append(dict(carrier_fee_external=external_fee(work.entitlement),tracking_url=tracking_url(work.shipment.carrier) if work.shipment_id else None,store_id=work.entitlement.store_id,store_name=work.entitlement.store.name,status=work.status,is_demo=work.mode=='DEMO',
            source='SELLER_ORDER_PREPARATION' if work.mode=='MANUAL' else 'SELLER_DEMO_WORKFLOW',shipment_id=work.shipment_id,
            display_status={'NEW':'AWAITING_SELLER_CONFIRMATION','ACCEPTED':'CONFIRMED_PREPARING','PACKING':'CONFIRMED_PREPARING','READY_FOR_HANDOVER':'READY_FOR_HANDOVER','HANDED_OVER':'HANDED_TO_CARRIER'}[work.status],
            shipping_fee=work.shipping_fee,shipping_currency=work.shipping_currency,
            carrier=work.shipment.carrier if work.shipment_id else '',tracking_number=work.shipment.tracking_number if work.shipment_id else '',
            events=[dict(status=e.status,message=e.message,created_at=e.created_at) for e in work.events.order_by('revision')]))
    return result


def prior(user,ref,hashed,entitlement):
    event=SellerOrderWorkEvent.objects.filter(actor=user,client_reference=ref).select_related('work').first()
    if event:
        if event.digest!=hashed or event.work.entitlement_id!=entitlement.pk:raise DomainError(ErrorCode.CONFLICT,'clientReference')
        return project(entitlement,event.work)


def advance(request,id,client_reference,expected_revision,expected_snapshot_revision,status,demo_accepted,message='',internal_note='',carrier='',tracking_number='',mode='DEMO',evidence_reference=None,shipping_fee=None,shipping_currency='',handover_reference=''):
    """Advance one store slice; handover atomically creates a same-provenance parcel ledger, never native fulfillment."""
    user,entitlement=bound(request,id)
    pr.gate(mode)
    if mode=='MANUAL':pr.ack(demo_accepted)
    elif demo_accepted is not True:raise DomainError(ErrorCode.SELLER_ORDER_DEMO_ACK_REQUIRED,'demoAccepted')
    handover_reference=text(handover_reference,'handoverReference',255)
    evidence=pr.evidence(evidence_reference,mode) if status=='HANDED_OVER' and (mode=='DEMO' or evidence_reference is not None) else None
    if status!='HANDED_OVER' and evidence_reference is not None:raise DomainError(ErrorCode.VALIDATION_INVALID,'evidenceReference')
    if status!='HANDED_OVER' and handover_reference:raise DomainError(ErrorCode.VALIDATION_INVALID,'handoverReference')
    if mode=='DEMO' and handover_reference:raise DomainError(ErrorCode.VALIDATION_INVALID,'handoverReference')
    if mode=='MANUAL' and status=='HANDED_OVER' and evidence is None and not handover_reference:
        raise DomainError(ErrorCode.VALIDATION_REQUIRED,'handoverReference')
    if status not in STATUSES or status=='NEW':raise DomainError(ErrorCode.VALIDATION_INVALID,'status')
    if type(expected_revision) is not int or expected_revision<1 or type(expected_snapshot_revision) is not int or expected_snapshot_revision<1:
        raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedRevision')
    message=text(message,'message',config()['message_max_length']);note=text(internal_note,'internalNote',config()['message_max_length'])
    if mode=='MANUAL' and status=='HANDED_OVER':
        selected=accepted_arrangement(entitlement).get('carrier_code')
        if selected:
            if carrier and normalize_carrier(carrier)!=selected:raise DomainError(ErrorCode.VALIDATION_INVALID,'carrier')
            # Preserve an explicitly matching legacy name for stable retry digests.
            if not carrier:carrier=selected
    carrier=text(carrier,'carrier',100,required=status=='HANDED_OVER');tracking=text(tracking_number,'trackingNumber',255)
    if status!='HANDED_OVER' and (carrier or tracking):raise DomainError(ErrorCode.VALIDATION_INVALID,'carrier')
    fee=None
    if mode=='MANUAL' and status=='HANDED_OVER':
        from .order_governance import amount_value
        if external_fee(entitlement) and shipping_fee is None:
            if shipping_currency:raise DomainError(ErrorCode.VALIDATION_INVALID,'shippingCurrency')
        else:fee=amount_value(shipping_fee,'shippingFee',allow_zero=True)
        if not tracking:raise DomainError(ErrorCode.VALIDATION_REQUIRED,'trackingNumber')
        if fee is not None and shipping_currency!=entitlement.placement.currency:raise DomainError(ErrorCode.VALIDATION_INVALID,'shippingCurrency')
    elif shipping_fee is not None or shipping_currency:raise DomainError(ErrorCode.VALIDATION_INVALID,'shippingFee')
    binding=[entitlement.pk,status,expected_snapshot_revision,message,note,carrier,tracking]
    if handover_reference:binding.extend(['handover_reference',handover_reference])
    if fee is not None:binding.extend([format(fee,'f'),shipping_currency])
    ref=reference(client_reference);hashed=digest(pr.bind(binding,mode,evidence))
    old=prior(user,ref,hashed,entitlement)
    if old:return old,False
    if mode=='MANUAL' and status=='HANDED_OVER' and accepted_arrangement(entitlement).get('carrier_code')=='FUZCAKE_DELIVERY':
        raise DomainError(ErrorCode.SELLER_ORDER_STATE,'carrier','Request a fuzcake Delivery pickup. The courier supplies the tracking number and delivery fee.')
    if not SellerOrderWork.objects.filter(entitlement=entitlement,revision=expected_revision,snapshot_revision=expected_snapshot_revision).exists():
        raise DomainError(ErrorCode.CONFLICT,'expectedRevision')
    fresh=refresh(request,id) if mode=='DEMO' else refresh(request,id,mode=mode)
    if fresh['snapshot_revision']!=expected_snapshot_revision:raise DomainError(ErrorCode.CONFLICT,'expectedSnapshotRevision')
    with transaction.atomic():
        user=actor(request,lock=True)
        order=OrderPlacement.objects.select_for_update().get(pk=entitlement.placement_id)
        _,entitlement=bound(request,id);entitlement.placement=order
        old=prior(user,ref,hashed,entitlement)
        if old:return old,False
        work=SellerOrderWork.objects.select_for_update().get(entitlement=entitlement)
        pr.require(work,mode)
        if work.revision!=expected_revision or work.snapshot_revision!=expected_snapshot_revision:raise DomainError(ErrorCode.CONFLICT,'expectedRevision')
        if holds(entitlement,work):raise DomainError(ErrorCode.SELLER_ORDER_HOLD)
        if NEXT.get(work.status)!=status:raise DomainError(ErrorCode.SELLER_ORDER_STATE)
        if status=='HANDED_OVER':
            if mode=='MANUAL':
                # Approval may have changed while the native proof was read.
                selected=accepted_arrangement(entitlement).get('carrier_code')
                if selected=='FUZCAKE_DELIVERY':
                    raise DomainError(ErrorCode.SELLER_ORDER_STATE,'carrier','Request a fuzcake Delivery pickup. The courier supplies the tracking number and delivery fee.')
                if selected and normalize_carrier(carrier)!=selected:
                    raise DomainError(ErrorCode.CONFLICT,'carrier','The buyer approved a different delivery service. Refresh this order.')
                if not external_fee(entitlement) and fee is None:
                    raise DomainError(ErrorCode.VALIDATION_REQUIRED,'shippingFee')
            p=settings.POLICY['demo_shipping']
            if not p['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
            carrier=text(carrier,'carrier',p['carrier_max_length'],True);tracking=text(tracking,'trackingNumber',p['tracking_max_length'])
            if DemoShipment.objects.filter(placement=order).count()>=p['max_shipments']:raise DomainError(ErrorCode.DEMO_SHIPMENT_LIMIT)
            shipment=DemoShipment.objects.create(placement=order,entitlement=entitlement,created_by=user,client_reference=uuid.uuid4(),
                digest=hashed,carrier=carrier,tracking_number=tracking,status='PICKED_UP',mode=mode,evidence_reference=evidence,handover_reference=handover_reference)
            DemoShipmentEvent.objects.create(shipment=shipment,actor=user,client_reference=ref,digest=hashed,revision=1,status='PICKED_UP',
                occurred_at=timezone.now(),message=message,evidence_reference=evidence)
            work.shipment=shipment
            work.shipping_fee=fee;work.shipping_currency=shipping_currency
        work.status=status;work.revision+=1;work.save(update_fields=['status','revision','shipment','shipping_fee','shipping_currency','updated_at'])
        SellerOrderWorkEvent.objects.create(work=work,actor=user,client_reference=ref,digest=hashed,revision=work.revision,
            snapshot_revision=work.snapshot_revision,snapshot=work.snapshot,status=status,message=message,internal_note=note)
        return project(entitlement,work),True
