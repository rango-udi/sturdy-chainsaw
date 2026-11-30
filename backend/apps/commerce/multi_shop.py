# SPDX-License-Identifier: AGPL-3.0-only
"""Native-price shop allocations and explicit, capability-free purchase quotes.

Saleor owns prices, taxes, checkout and orders. This module freezes the accepted
allocation of those totals, not a second catalog or an external payment system.
The signed token contains keyed bindings and an expiry, never checkout capability,
contact information or private seller identifiers.
"""
from collections import Counter
from decimal import Decimal, ROUND_FLOOR, InvalidOperation

from django.conf import settings
from django.core import signing
from django.db import transaction
from django.utils import timezone
from django.utils.crypto import salted_hmac, constant_time_compare

from apps.core.errors import DomainError, ErrorCode
from apps.stores.models import Store
from . import orders, checkout, seller_entitlements, seller_delivery
from .models import OrderShopAllocation, MultiShopTermsVersion

CURRENCY_SCALES = {'VND':0, 'USD':2, 'EUR':2}
METHODS = ('COD','HELD_TRANSFER','FUZCAKE_WALLET')
ALLOCATION_METHOD = 'NATIVE_GROSS_PROPORTIONAL_V1'
SALT = 'fuzzy-pancake.multi-shop.quote.v1'


def config():
    return settings.POLICY['multi_shop']


def fingerprint(value):
    import json
    return salted_hmac(SALT,json.dumps(value,sort_keys=True,separators=(',',':')),algorithm='sha256').hexdigest()


def terms():
    p=config()
    return dict(version=p['terms_version'],instructions=p['instructions'],allocation_method=ALLOCATION_METHOD)


def money(value,currency):
    """Require an observed native amount in a supported currency's minor units."""
    try:
        scale=CURRENCY_SCALES[currency]
        if not isinstance(value,dict) or value['currency']!=currency or isinstance(value['amount'],bool):raise ValueError
        amount=Decimal(str(value['amount']))
        if not amount.is_finite() or amount<0 or amount>=Decimal('1e18') or amount!=amount.quantize(Decimal(10)**-scale):raise ValueError
        return amount
    except (KeyError,TypeError,ValueError,InvalidOperation):
        raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'currency') from None


def apportion(amount,weights,scale):
    """Largest remainders, tied by immutable store ID; the exact total is conserved."""
    quantum=Decimal(10)**-scale
    units=amount/quantum
    if units!=units.to_integral_value() or amount<0 or not weights or any(v<0 for v in weights.values()):
        raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
    denominator=sum(weights.values())
    if denominator<=0:raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
    exact={key:units*value/denominator for key,value in weights.items()}
    rounded={key:int(value.to_integral_value(rounding=ROUND_FLOOR)) for key,value in exact.items()}
    remaining=int(units)-sum(rounded.values())
    for key in sorted(exact,key=lambda key:(-(exact[key]-rounded[key]),key))[:remaining]:rounded[key]+=1
    return {key:Decimal(value)*quantum for key,value in rounded.items()}


def calculate(user,row,snapshot,delivery,payment_method):
    """Build a complete historical mapping and allocate only native observed totals."""
    if payment_method not in METHODS:raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'paymentMethod')
    currency=row['totalPrice']['gross']['currency']
    if currency not in CURRENCY_SCALES:raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'currency')
    expected=Counter((line['variant']['product']['id'],line['variant']['id'],line['quantity']) for line in row['lines'])
    captured=Counter((line['product_id'],line['variant_id'],line['quantity']) for line in snapshot)
    if not expected or captured!=expected:raise DomainError(ErrorCode.SELLER_ORDER_MAPPING_CHANGED)
    ids={item['store_id'] for item in snapshot}
    if not 2<=len(ids)<=config()['max_shops']:raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'shops')
    stores={store.pk:store for store in Store.objects.select_related('owner').filter(pk__in=ids)}
    mapped={}
    for line in snapshot:
        store=stores.get(line['store_id'])
        if (store is None or not store.is_active or store.is_suspended or store.owner_id!=line['seller_id']
                or not store.owner.is_active or store.owner_id==user.pk):
            raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'shops')
        key=(line['product_id'],line['variant_id'])
        if key in mapped:raise DomainError(ErrorCode.SELLER_ORDER_MAPPING_CHANGED)
        mapped[key]=line
    total=money(row['totalPrice']['gross'],currency)
    shipping=money(row['shippingPrice']['gross'],currency)
    if total<=0 or shipping>total:raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'expectedTotal')
    gross={id:Decimal(0) for id in ids};quantity={id:0 for id in ids};lines={id:[] for id in ids}
    for line in row['lines']:
        variant=line['variant'];key=(variant['product']['id'],variant['id']);binding=mapped[key];id=binding['store_id']
        price=money(line['totalPrice']['gross'],currency)
        gross[id]+=price;quantity[id]+=line['quantity']
        lines[id].append(dict(product_id=key[0],variant_id=key[1],quantity=line['quantity'],gross=str(price)))
    weights=gross if sum(gross.values()) else {key:Decimal(value) for key,value in quantity.items()}
    merchandise=apportion(total-shipping,weights,CURRENCY_SCALES[currency])
    freight=apportion(shipping,weights,CURRENCY_SCALES[currency])
    arrangements={item['store_id']:item for item in delivery}
    if set(arrangements)!=ids:raise DomainError(ErrorCode.ORDER_CHECKOUT_INCOMPLETE)
    groups=[]
    for id in sorted(ids):
        groups.append(dict(store_id=id,seller_id=stores[id].owner_id,store_name=stores[id].name,
            currency=currency,amount=str(merchandise[id]+freight[id]),merchandise=str(merchandise[id]),
            original_gross=str(gross[id]),adjustment=str(merchandise[id]-gross[id]),native_shipping=str(freight[id]),
            quantity=quantity[id],lines=lines[id],delivery=arrangements[id]))
    if sum(Decimal(group['amount']) for group in groups)!=total:raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
    return dict(currency=currency,total=str(total),shipping=str(shipping),groups=groups,terms=terms(),payment_method=payment_method)


def binding(user,row,value):
    return fingerprint([user.pk,row['id'],row['updatedAt'],value])


def projected(group):
    """Buyer-safe quote: no private native capability, seller ID, evidence or contact."""
    currency=group['currency']
    return dict(store_id=group['store_id'],store_name=group['store_name'],quantity=group['quantity'],
        **{key:dict(amount=group[key],currency=currency) for key in ('amount','merchandise','original_gross','adjustment','native_shipping')},
        delivery_name=group['delivery']['name'],fee_payer=group['delivery']['fee_payer'])


def public_terms(value):
    """Owner-visible accepted prices; keep the internal historical manifest private."""
    return dict(payment_method=value['payment_method'],currency=value['currency'],total=value['total'],
        shipping=value['shipping'],terms=value['terms'],quote_expires_at=value.get('quote_expires_at'),
        groups=[projected(group) for group in value['groups']])


def quote(request,payment_method='COD'):
    from datetime import timedelta
    user=orders.actor(request)
    if not config()['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
    link=checkout.bound(user)
    if link is None or not link.checkout_id:raise DomainError(ErrorCode.ORDER_CHECKOUT_INCOMPLETE)
    row=checkout.read(link)
    if row is None:raise DomainError(ErrorCode.ORDER_CHECKOUT_INCOMPLETE)
    if payment_method=='FUZCAKE_WALLET':
        from .wallet_payments import new_gate,terms_digest
        new_gate(request,Decimal(row['totalPrice']['gross']['amount']),row['totalPrice']['gross']['currency'],terms_digest())
    elif payment_method=='HELD_TRANSFER':
        from .order_governance import transfer_gate
        transfer_gate()
    elif payment_method=='COD' and not orders.config()['cod_enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
    snapshot=seller_entitlements.capture(row)
    # accepted() takes row locks. Preview reads and validates the same current agreements
    # in a transaction; it never creates agreement/receipt/audit or native writes.
    with transaction.atomic():
        from apps.accounts.models import User
        User.objects.select_for_update().get(pk=user.pk)
        user=orders.actor(request)
        current=checkout.bound(user)
        if current is None or current.checkout_id!=link.checkout_id:raise DomainError(ErrorCode.CONFLICT,'cart')
        arrangements=seller_delivery.accepted(user,link,row)
        value=calculate(user,row,snapshot,arrangements,payment_method)
    expires_at=(timezone.now()+timedelta(minutes=config()['quote_minutes'])).replace(microsecond=0)
    token=signing.dumps(dict(binding=binding(user,row,value),expires=int(expires_at.timestamp())),salt=SALT)
    from django.utils.dateparse import parse_datetime
    return dict(payment_method=payment_method,expected_updated_at=parse_datetime(row['updatedAt']),currency=value['currency'],
        total=dict(amount=value['total'],currency=value['currency']),terms_version=value['terms']['version'],
        instructions=value['terms']['instructions'],allocation_method=ALLOCATION_METHOD,quote_digest=token,
        expires_at=expires_at,shops=[projected(group) for group in value['groups']])


def accept(user,row,snapshot,delivery,payment_method,quote_digest,accepted):
    if not config()['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
    if accepted is not True or not quote_digest:raise DomainError(ErrorCode.ORDER_SHOP_QUOTE_REQUIRED,'multiShopAccepted')
    if not isinstance(quote_digest,str) or len(quote_digest)>1024:raise DomainError(ErrorCode.ORDER_SHOP_QUOTE_CHANGED,'multiShopDigest')
    value=calculate(user,row,snapshot,delivery,payment_method)
    try:
        payload=signing.loads(quote_digest,salt=SALT,max_age=config()['quote_minutes']*60)
        if (set(payload)!={'binding','expires'} or type(payload['expires']) is not int
                or timezone.now().timestamp()>=payload['expires']
                or not constant_time_compare(payload['binding'],binding(user,row,value))):raise ValueError
    except (signing.BadSignature,ValueError,TypeError,KeyError):
        raise DomainError(ErrorCode.ORDER_SHOP_QUOTE_CHANGED,'multiShopDigest') from None
    from .demo_shipping import digest
    value['quote_expires_at']=payload['expires']
    contract=value['terms'];hashed=digest([contract])
    version,_=MultiShopTermsVersion.objects.get_or_create(version=contract['version'],defaults=dict(digest=hashed,terms=contract))
    if version.digest!=hashed or version.terms!=contract:raise DomainError(ErrorCode.ORDER_SHOP_QUOTE_CHANGED,'termsVersion')
    return value


def freeze(order,value):
    """Called under the durable placement intent, before any native order creation."""
    for group in value['groups']:
        OrderShopAllocation.objects.create(placement=order,store_id=group['store_id'],seller_id=group['seller_id'],
            store_name=group['store_name'],amount=Decimal(group['amount']),currency=value['currency'],snapshot=group)


def validate_allocations(order):
    """Reject corruption/missing slices; never synthesize a price from current catalog."""
    rows=list(order.shop_allocations.order_by('store_id'))
    if not rows:
        if order.terms_snapshot.get('multi_shop'):raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
        return []
    frozen=order.terms_snapshot.get('multi_shop')
    try:expected={(line['store_id'],line['seller_id']) for line in order.seller_snapshot}
    except (KeyError,TypeError):raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID) from None
    if (not isinstance(frozen,dict) or len(rows)!=len(expected) or {(row.store_id,row.seller_id) for row in rows}!=expected
            or sum(row.amount for row in rows)!=order.expected_total or any(row.currency!=order.currency for row in rows)):
        raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
    try:
        groups={group['store_id']:group for group in frozen['groups']}
        if len(groups)!=len(rows):raise ValueError
        for row in rows:
            group=groups[row.store_id]
            if (row.snapshot!=group or Decimal(group['amount'])!=row.amount or group['seller_id']!=row.seller_id
                    or group['currency']!=row.currency or group['store_name']!=row.store_name):raise ValueError
            expected_lines=Counter((line['product_id'],line['variant_id'],line['quantity']) for line in order.seller_snapshot
                if line['store_id']==row.store_id and line['seller_id']==row.seller_id)
            if Counter((line['product_id'],line['variant_id'],line['quantity']) for line in group['lines'])!=expected_lines:raise ValueError
    except (KeyError,TypeError,ValueError,InvalidOperation):raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID) from None
    return rows


def validate_obligations(order,allocations):
    """All paid slices must exist exactly once, including terminal dispositions."""
    if not allocations:return
    from .models import WalletOrderPayment,OrderFunds
    expected={(a.pk,a.amount,a.currency) for a in allocations if a.amount>0}
    if order.payment_method=='FUZCAKE_WALLET':
        rows=list(WalletOrderPayment.objects.filter(placement=order).select_related('seller_wallet'))
        actual={(r.allocation_id,r.amount,r.currency) for r in rows}
        by_id={a.pk:a for a in allocations}
        if any(r.allocation_id not in by_id or (r.store_id,r.seller_wallet.user_id,r.buyer_wallet.user_id)!=(by_id[r.allocation_id].store_id,by_id[r.allocation_id].seller_id,order.user_id) for r in rows):
            raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
    elif order.payment_method=='HELD_TRANSFER':
        rows=list(OrderFunds.objects.filter(placement=order))
        actual={(r.allocation_id,r.amount,r.currency) for r in rows}
    else:return
    if actual!=expected or len(rows)!=len(expected):raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)


def validate_native_shares(order,native):
    """Same grand total cannot conceal a price transfer between historical shops."""
    allocations=validate_allocations(order)
    if not allocations:return
    try:
        actual=Counter((line['variant']['product']['id'],line['variant']['id'],line['quantity'],money(line['totalPrice']['gross'],order.currency))
            for line in native['lines'])
        expected=Counter((line['product_id'],line['variant_id'],line['quantity'],Decimal(line['gross']))
            for allocation in allocations for line in allocation.snapshot['lines'])
        if actual!=expected:raise ValueError
    except (KeyError,TypeError,ValueError,InvalidOperation):raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID) from None


def refundable(order,payment):
    """Only proven whole-order cancellation may release an unchanged frozen reservation."""
    from .models import OrderCancellationExecution
    if payment.allocation_id is None or payment.status not in ('RESERVED','HELD'):return False
    validate_allocations(order)
    return OrderCancellationExecution.objects.filter(placement=order,state='CONFIRMED').exists()


def purchases(request,order_id,staff=False):
    """Read current shop progress and frozen shares; sellers only see their own slice."""
    from apps.accounts.administration import identifier
    from . import order_governance as governance,shop_receipts,wallet_payments
    from .models import OrderPlacement,OrderFunds,WalletOrderPayment,SellerOrderWork
    user=orders.actor(request);orders.history_gate()
    if staff and (user.role!='ADMIN' or not user.has_perm('commerce.manage_platform_orders')):
        raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    order=OrderPlacement.objects.filter(pk=identifier(order_id,'orderId')).first()
    if order is None:raise DomainError(ErrorCode.NOT_FOUND,'orderId')
    buyer=order.user_id==user.pk
    entitlements={e.store_id:e for e in order.seller_entitlements.select_related('store').order_by('store_id')}
    if not buyer and not staff and (user.role not in ('SELLER','ADMIN') or not any(e.seller_id==user.pk and e.store.owner_id==user.pk for e in entitlements.values())):
        raise DomainError(ErrorCode.NOT_FOUND,'orderId')
    allocations=list(order.shop_allocations.select_related('store').order_by('store_id'))
    if len(allocations)>100 or len(entitlements)>100:raise DomainError(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID)
    by_store={a.store_id:a for a in allocations}
    result=[]
    for store_id in sorted(set(entitlements)|set(by_store)):
        entitlement=entitlements.get(store_id);allocation=by_store.get(store_id)
        if not buyer and not staff and (entitlement is None or entitlement.seller_id!=user.pk or entitlement.store.owner_id!=user.pk):continue
        can_wallet=settings.FUZCAKE_ENABLED and (not staff or user.has_perm('commerce.view_wallet_payments') or user.has_perm('commerce.manage_wallet_payments'))
        can_funds=settings.POLICY['order_governance']['enabled'] and (not staff or user.has_perm('commerce.manage_held_order_funds'))
        payment=WalletOrderPayment.objects.filter(placement=order,store_id=store_id).first() if can_wallet else None
        funds=OrderFunds.objects.filter(placement=order,allocation=allocation).first() if can_funds and allocation else None
        if can_funds and not allocations and len(entitlements)==1:funds=OrderFunds.objects.filter(placement=order,allocation__isnull=True).first()
        work=SellerOrderWork.objects.select_related('shipment').filter(entitlement=entitlement,mode='MANUAL').first() if entitlement else None
        shipment=work.shipment if work and work.shipment_id else None
        receipt=shop_receipts.receipt_for(order,store_id,order.user_id) if entitlement else None
        result.append(dict(order_id=order.pk,allocation_id=allocation.pk if allocation else None,entitlement_id=entitlement.pk if entitlement else None,
            store_id=store_id,store_name=allocation.store_name if allocation else entitlement.store.name,currency=order.currency,
            amount=dict(amount=str(allocation.amount),currency=order.currency) if allocation else None,
            allocation_source=ALLOCATION_METHOD if allocation else 'LEGACY_NO_SHOP_ALLOCATION',
            payment_method=order.payment_method,placement_state=order.state,
            preparation_status=work.status if work else None,delivery_status=shipment.status if shipment else None,
            shipment_revision=shipment.revision if shipment else None,
            receipt=shop_receipts.project(receipt,entitlement) if entitlement else None,
            wallet_payment=wallet_payments.project(payment) if payment else None,
            held_funds=governance.funds_projection(funds,user) if funds else None))
    return result


def verify_unpaid(order,native):
    """Separate external financial facts from operator-recorded custody."""
    try:
        if (native['authorizeStatus']!='NONE' or native['chargeStatus']!='NONE' or native['isPaid'] is not False
                or money(native['totalAuthorized'],order.currency)!=0 or money(native['totalCharged'],order.currency)!=0
                or any(native[key]!=[] for key in ('transactions','payments','giftCards'))
                or [item['value'] for item in native['metadata'] if item['key']=='cxtra.payment_method']!=[order.payment_method]):
            raise ValueError
    except (KeyError,TypeError,ValueError):raise DomainError(ErrorCode.ORDER_GOVERNANCE_STATE) from None


def cancellable_review(order):
    """A mismatched unpaid create must retain a consented cancellation exit."""
    if (order.state!='CREATED_REVIEW_REQUIRED' or not order.attention_reasons
            or not set(order.attention_reasons)<={'TOTAL_CHANGED','ORDER_NOT_UNCONFIRMED'}
            or not order.terms_snapshot.get('multi_shop')):return False
    allocations=validate_allocations(order)
    validate_obligations(order,allocations)
    return bool(allocations)
