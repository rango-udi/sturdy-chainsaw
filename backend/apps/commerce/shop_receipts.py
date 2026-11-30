# SPDX-License-Identifier: AGPL-3.0-only
"""Explicit buyer receipt for one proven historical shop and its actual parcel."""
from decimal import Decimal
from django.conf import settings
from django.db import transaction

from apps.accounts.models import User
from apps.accounts.administration import identifier
from apps.core.errors import DomainError, ErrorCode
from . import orders, order_client, order_governance as governance
from .demo_shipping import reference, digest
from .models import (OrderPlacement,OrderSellerEntitlement,OrderShopReceipt,OrderReceiptConfirmation,
                     SellerOrderWork,WalletOrderPayment)


def receipt_for(order,store_id,buyer_id):
    legacy=OrderReceiptConfirmation.objects.filter(placement=order,confirmed_by_id=buyer_id).first()
    return legacy or OrderShopReceipt.objects.filter(entitlement__placement=order,entitlement__store_id=store_id,confirmed_by_id=buyer_id).first()


def shipment_for(entitlement):
    work=SellerOrderWork.objects.select_related('shipment').filter(entitlement=entitlement,mode='MANUAL',status='HANDED_OVER').first()
    if (work is None or work.shipment_id is None or work.shipment.mode!='MANUAL'
            or work.shipment.entitlement_id!=entitlement.pk or work.shipment.status!='DELIVERED'):
        raise DomainError(ErrorCode.ORDER_RECEIPT_NOT_READY)
    latest=work.shipment.events.order_by('-revision').first()
    if latest is None or latest.revision!=work.shipment.revision or latest.status!='DELIVERED':
        raise DomainError(ErrorCode.ORDER_RECEIPT_NOT_READY)
    return work.shipment


def record_locked(user,entitlement,client_reference,shipment_id,shipment_revision):
    """Caller holds buyer/order locks and fresh native proof; never sign another shop."""
    if entitlement.placement.user_id!=user.pk:raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    shipment=shipment_for(entitlement)
    if (shipment.pk,shipment.revision)!=(shipment_id,shipment_revision):raise DomainError(ErrorCode.CONFLICT,'expectedShipmentRevision')
    nonce=reference(client_reference);hashed=digest(['SHOP_RECEIPT',entitlement.pk,shipment_id,shipment_revision])
    old=OrderShopReceipt.objects.filter(confirmed_by=user,client_reference=nonce).first()
    if old:
        if old.entitlement_id!=entitlement.pk or old.digest!=hashed:raise DomainError(ErrorCode.CONFLICT,'clientReference')
        return old
    if OrderShopReceipt.objects.filter(entitlement=entitlement).exists():raise DomainError(ErrorCode.CONFLICT,'received')
    receipt=OrderShopReceipt.objects.create(entitlement=entitlement,confirmed_by=user,client_reference=nonce,digest=hashed,
        shipment=shipment,shipment_revision=shipment_revision)
    from apps.notifications.services import emit
    emit('shop-receipt:'+str(receipt.pk),'ORDERS','SHOP_RECEIPT_CONFIRMED','Shop delivery received',
        'The buyer confirmed receipt of this shop delivery. This is not bank or carrier verification.',
        '/seller/orders',dict(users=[entitlement.seller_id],exclude=[user.pk]))
    return receipt


def project(receipt,entitlement):
    return dict(order_id=entitlement.placement_id,entitlement_id=entitlement.pk,store_id=entitlement.store_id,
        confirmed=receipt is not None,confirmed_at=receipt.confirmed_at if receipt else None,
        shipment_revision=getattr(receipt,'shipment_revision',None) if receipt else None,
        review_window_days=receipt.review_window_days if receipt else None,source='BUYER_EXPLICIT_RECEIPT')


def bound(request,entitlement_id):
    user=orders.actor(request);orders.history_gate()
    row=OrderSellerEntitlement.objects.select_related('placement').filter(pk=identifier(entitlement_id,'entitlementId'),placement__user=user).first()
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'entitlementId')
    return user,row


def detail(request,entitlement_id):
    user,row=bound(request,entitlement_id)
    return project(receipt_for(row.placement,row.store_id,user.pk),row)


def confirm(request,entitlement_id,client_reference,expected_shipment_revision,received):
    if received is not True:raise DomainError(ErrorCode.ORDER_RECEIPT_ACK_REQUIRED,'received')
    if type(expected_shipment_revision) is not int or not 1<=expected_shipment_revision<=2147483647:
        raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedShipmentRevision')
    nonce=reference(client_reference);user,preview=bound(request,entitlement_id)
    existing=OrderShopReceipt.objects.filter(entitlement=preview).first()
    if existing:
        if existing.client_reference!=nonce or existing.shipment_revision!=expected_shipment_revision:raise DomainError(ErrorCode.CONFLICT,'clientReference')
        return project(existing,preview),False
    payment=WalletOrderPayment.objects.filter(placement=preview.placement,store_id=preview.store_id).first()
    if payment:
        from .wallet_payments import execute
        _,changed=execute(request,payment.pk,payment.revision,nonce,'COMPLETE',True,expected_shipment_revision=expected_shipment_revision)
        return project(receipt_for(preview.placement,preview.store_id,user.pk),preview),changed
    from .cancellation_execution import PREFLIGHT
    data=order_client.query(PREFLIGHT,{'id':preview.placement.native_order_id})
    if not isinstance(data,dict) or data.get('order') is None:raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
    with transaction.atomic():
        User.objects.select_for_update().get(pk=user.pk)
        user=orders.actor(request)
        order=OrderPlacement.objects.select_for_update().get(pk=preview.placement_id)
        entitlement=OrderSellerEntitlement.objects.select_for_update().get(pk=preview.pk)
        if order.user_id!=user.pk or order.state!='CREATED' or order.attention_reasons:raise DomainError(ErrorCode.ORDER_RECEIPT_NOT_READY)
        _,snapshot=orders.native_order(data['order'],order)
        from django.utils.dateparse import parse_datetime
        if (snapshot['status']=='CANCELED' or Decimal(snapshot['total']['gross']['amount'])!=order.expected_total
                or snapshot['total']['gross']['currency']!=order.currency
                or parse_datetime(snapshot['updated_at'])<parse_datetime(order.snapshot['updated_at'])):
            raise DomainError(ErrorCode.ORDER_RECEIPT_NOT_READY)
        governance.verify_full_binding(order,data['order'])
        from .multi_shop import validate_native_shares
        validate_native_shares(order,data['order'])
        from .seller_orders import cancellation_hold
        if cancellation_hold(order.pk,entitlement.pk) or governance.active_cases(order,entitlement.pk):raise DomainError(ErrorCode.SELLER_ORDER_HOLD)
        shipment=shipment_for(entitlement)
        old=OrderShopReceipt.objects.filter(entitlement=entitlement).first()
        if old:
            if old.client_reference!=nonce or old.shipment_revision!=expected_shipment_revision:raise DomainError(ErrorCode.CONFLICT,'clientReference')
            return project(old,entitlement),False
        receipt=record_locked(user,entitlement,nonce,shipment.pk,expected_shipment_revision)
        return project(receipt,entitlement),True
