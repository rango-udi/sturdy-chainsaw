# SPDX-License-Identifier: AGPL-3.0-only
"""Unpaid COD intent, native Saleor order creation, private history and read-only reconciliation."""
import base64
import binascii
import hashlib
import json
import logging
import re
import uuid
from datetime import timezone as dt_timezone
from decimal import Decimal, InvalidOperation
from django.conf import settings
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from apps.accounts.models import User
from apps.accounts.services import require_user
from apps.accounts.backends import LocalAwareBackend
from apps.accounts.administration import identifier
from apps.core.errors import DomainError, ErrorCode
from . import checkout, order_client
from .guards import ensure_cart_mutable
from .models import CartLink, OrderPlacement

logger=logging.getLogger(__name__)
PENDING=('SUBMITTING','UNKNOWN')
CREATED=('CREATED','CREATED_REVIEW_REQUIRED')
STATUSES=('DRAFT','UNCONFIRMED','UNFULFILLED','PARTIALLY_FULFILLED','PARTIALLY_RETURNED','RETURNED','FULFILLED','CANCELED','EXPIRED')
MONEY='net{amount currency} gross{amount currency}'
FIELDS='''id checkoutId number status created updatedAt channel{slug} isPaid chargeStatus totalCharged{amount currency}
    userEmail isShippingRequired shippingMethodName shippingAddress{'''+checkout.ADDRESS_FIELDS+'''} billingAddress{'''+checkout.ADDRESS_FIELDS+'''}
    subtotal{'''+MONEY+'''} shippingPrice{'''+MONEY+'''} total{'''+MONEY+'''}
    lines{productName variantName productSku quantity unitPrice{'''+MONEY+'''} totalPrice{'''+MONEY+'''}}'''
CREATE='mutation($id:ID!){orderCreateFromCheckout(id:$id,removeCheckout:true,metadata:[{key:"cxtra.payment_method",value:"COD"}]){errors{code} order{'+FIELDS+'}}}'
FIND='query($token:UUID!,$channel:String!){orders(first:2,channel:$channel,filter:{checkoutTokens:[$token]}){edges{node{'+FIELDS+'}}}}'
READ='query($id:ID!){order(id:$id){'+FIELDS+'}}'
# Optional reputation/participant proof must not break core order creation/readback.
PROOF_FIELDS=FIELDS.replace('lines{productName','lines{variant{id product{id}} productName')
PROOF_READ='query($id:ID!){order(id:$id){'+PROOF_FIELDS+'}}'
CHANNEL='query($slug:String!){app{id isActive permissions{code}} channel(slug:$slug){slug isActive currencyCode orderSettings{automaticallyConfirmAllNewOrders automaticallyFulfillNonShippableGiftCard expireOrdersAfter}}}'
PAYMENT='query($id:ID!){checkout(id:$id){id authorizeStatus chargeStatus totalBalance{amount currency} giftCards{id}}}'
REJECTIONS={'INSUFFICIENT_STOCK':ErrorCode.STOCK_INSUFFICIENT,'CHANNEL_INACTIVE':ErrorCode.CART_CHANNEL_UNAVAILABLE,
    'SHIPPING_METHOD_NOT_SET':ErrorCode.CHECKOUT_DELIVERY_UNAVAILABLE,'INVALID_SHIPPING_METHOD':ErrorCode.CHECKOUT_DELIVERY_UNAVAILABLE,
    'SHIPPING_ADDRESS_NOT_SET':ErrorCode.CHECKOUT_ADDRESS_INVALID,'BILLING_ADDRESS_NOT_SET':ErrorCode.CHECKOUT_ADDRESS_INVALID,
    'NO_LINES':ErrorCode.CHECKOUT_REQUIRED,'EMAIL_NOT_SET':ErrorCode.CHECKOUT_REQUIRED,
    'TAX_ERROR':ErrorCode.CHECKOUT_REJECTED,
    'VOUCHER_NOT_APPLICABLE':ErrorCode.CHECKOUT_REJECTED,'GIFT_CARD_NOT_APPLICABLE':ErrorCode.CHECKOUT_REJECTED,
    'UNAVAILABLE_VARIANT_IN_CHANNEL':ErrorCode.CART_PRODUCT_UNAVAILABLE}


def config():return settings.POLICY['orders']


def actor(request,lock=False):
    """Resolve current account; native order IDs and owner IDs are never public input."""
    user=require_user(request)
    rows=User.objects.select_for_update() if lock else User.objects
    user=rows.filter(pk=user.pk).first()
    if user is None or not LocalAwareBackend().user_can_authenticate(user) or user.password != request.user.password or user.session_version != request.user.session_version:
        raise DomainError(ErrorCode.AUTH_REQUIRED)
    return user


def history_gate():
    if not config()['history_enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)


def invalid_provider():raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)


def expected_amount(value):
    if not isinstance(value,(str,Decimal)) or not re.fullmatch(r'[0-9]{1,14}(\.[0-9]{1,6})?',str(value)):
        raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedTotal')
    return Decimal(value)


def timestamp(value):
    if not hasattr(value,'tzinfo') or timezone.is_naive(value):raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedUpdatedAt')
    return value.astimezone(dt_timezone.utc)


def checkout_token(id):
    """Decode only the server-bound Checkout global ID; never accept a token supplied by the client."""
    try:
        raw=base64.b64decode(id,validate=True).decode()
        kind,token=raw.split(':',1)
        if kind!='Checkout':raise ValueError('Wrong node type')
        return uuid.UUID(token)
    except (ValueError,TypeError,UnicodeError,binascii.Error):invalid_provider()


def money(value,currency,allow_negative=False):
    try:
        if not isinstance(value,dict) or value['currency']!=currency or isinstance(value['amount'],bool):raise ValueError('Wrong currency')
        number=Decimal(str(value['amount']))
        if not number.is_finite() or (number<0 and not allow_negative):raise ValueError('Invalid amount')
        return dict(amount=format(number,'f'),currency=currency)
    except (KeyError,TypeError,ValueError,InvalidOperation):invalid_provider()


def taxed(value,currency):
    try:return {k:money(value[k],currency) for k in ('net','gross')}
    except (KeyError,TypeError):invalid_provider()


def native_order(value,placement):
    """Validate identity/channel before projecting any contact data or native price."""
    try:
        if not isinstance(value,dict) or value['checkoutId']!=placement.checkout_id or value['channel']['slug']!=placement.channel_slug:
            raise ValueError('Wrong order binding')
        if not isinstance(value['id'],str) or not 1<=len(value['id'])<=255 or value['status'] not in STATUSES:raise ValueError('Invalid identity')
        if type(value['isPaid']) is not bool or type(value['isShippingRequired']) is not bool:raise ValueError('Invalid order flags')
        for key in ('number','chargeStatus'):
            if not isinstance(value[key],str) or not 1<=len(value[key])<=100:raise ValueError('Invalid order field')
        for key in ('created','updatedAt'):
            date=parse_datetime(value[key])
            if date is None or timezone.is_naive(date):raise ValueError('Invalid order date')
        for key in ('userEmail','shippingMethodName'):
            if value[key] is not None and (not isinstance(value[key],str) or len(value[key])>1000):raise ValueError('Invalid contact field')
        for key in ('shippingAddress','billingAddress'):
            address=value[key]
            if address is not None:
                if not isinstance(address['country']['code'],str):raise ValueError('Invalid address')
                for field in checkout.ADDRESS_MAP.values():
                    if field=='phone' and address[field] is None:continue
                    if not isinstance(address[field],str) or len(address[field])>1000:raise ValueError('Invalid address')
        lines=value['lines']
        if not isinstance(lines,list) or not 1<=len(lines)<=config()['max_order_lines']:raise ValueError('Invalid order lines')
        projected=[]
        for line in lines:
            if type(line['quantity']) is not int or line['quantity']<1:raise ValueError('Invalid quantity')
            for key in ('productName','variantName'):
                if not isinstance(line[key],str) or len(line[key])>1000:raise ValueError('Invalid line')
            if line['productSku'] is not None and (not isinstance(line['productSku'],str) or len(line['productSku'])>1000):raise ValueError('Invalid SKU')
            projected.append(dict(product_name=line['productName'],variant_name=line['variantName'],sku=line['productSku'],quantity=line['quantity'],
                unit_price=taxed(line['unitPrice'],placement.currency),total_price=taxed(line['totalPrice'],placement.currency)))
        snapshot=dict(number=value['number'],status=value['status'],created=value['created'],updated_at=value['updatedAt'],is_paid=value['isPaid'],
            charge_status=value['chargeStatus'],total_charged=money(value['totalCharged'],placement.currency),email=value['userEmail'],
            shipping_required=value['isShippingRequired'],shipping_method=value['shippingMethodName'],
            shipping_address=checkout.address_projection(value['shippingAddress']),billing_address=checkout.address_projection(value['billingAddress']),
            subtotal=taxed(value['subtotal'],placement.currency),shipping_price=taxed(value['shippingPrice'],placement.currency),
            total=taxed(value['total'],placement.currency),lines=projected)
        return value['id'],snapshot
    except (KeyError,TypeError,ValueError,InvalidOperation):invalid_provider()


def project(row):
    """Local IDs identify only the caller's records; checkout/native order capabilities are excluded."""
    terms=row.terms_snapshot
    if terms.get('multi_shop') is not None:
        from .multi_shop import public_terms
        terms={**terms,'multi_shop':public_terms(terms['multi_shop'])}
    return dict(id=row.pk,client_reference=row.client_reference,status=row.state,payment_method=row.payment_method,failure_code=row.failure_code or None,
        order={**row.snapshot,'created':parse_datetime(row.snapshot['created']),'updated_at':parse_datetime(row.snapshot['updated_at']),
               'id':row.pk,'payment_method':row.payment_method,'observed_at':row.observed_at,'attention_reasons':row.attention_reasons} if row.snapshot else None,
        terms_snapshot=terms,created_at=row.created_at,updated_at=row.updated_at)


def find_order(row):
    data=order_client.query(FIND,{'token':str(row.checkout_token),'channel':row.channel_slug})
    try:
        edges=data['orders']['edges']
        if not isinstance(edges,list) or len(edges)>1:raise ValueError('Ambiguous order binding')
        if not edges:return None
        native_order(edges[0]['node'],row)
        return edges[0]['node']
    except (KeyError,TypeError,ValueError):invalid_provider()


def managed_catalog_gate(row):
    """Respect known local product/store visibility without making the registry a price authority.

    Native Saleor products without a local marketplace owner remain native
    merchant products. This read is not a distributed publication/stock lock.
    """
    from . import availability
    ids=[line['variant']['product']['id'] for line in row['lines']]
    for product in availability.products(ids):
        if not availability.allowed(product):
            raise DomainError(ErrorCode.CART_PRODUCT_UNAVAILABLE,'cart')


def preflight(link,row):
    """Read-only gates before durable intent: channel confirmation, unpaid balance and order-query permission."""
    from apps.auctions.stock import ensure_reservation_settings
    ensure_reservation_settings()
    try:
        data=order_client.query(CHANNEL,{'slug':link.channel_slug})
        app=data['app']
        if not app or app['isActive'] is not True or not {'HANDLE_CHECKOUTS','MANAGE_ORDERS','MANAGE_CHANNELS'}<={p['code'] for p in app['permissions']}:
            raise DomainError(ErrorCode.ORDER_INTEGRATION_UNREADY)
        channel=data['channel']
        if channel['slug']!=link.channel_slug or channel['isActive'] is not True or channel['currencyCode']!=row['totalPrice']['gross']['currency']:
            raise DomainError(ErrorCode.CART_CHANNEL_UNAVAILABLE)
        options=channel['orderSettings']
        if options['automaticallyConfirmAllNewOrders'] is not False or options['automaticallyFulfillNonShippableGiftCard'] is not False:
            raise DomainError(ErrorCode.ORDER_CHANNEL_UNSAFE)
        if getattr(link,'auction_offer_id',None) is not None and options.get('expireOrdersAfter','UNAVAILABLE') is not None:
            raise DomainError(ErrorCode.ORDER_CHANNEL_UNSAFE)
        payment=order_client.query(PAYMENT,{'id':link.checkout_id})['checkout']
        if payment['id']!=link.checkout_id:invalid_provider()
        if payment['authorizeStatus']!='NONE' or payment['chargeStatus']!='NONE' or payment['giftCards']!=[]:
            raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED)
        # Saleor 3.23.44: totalBalance = total charged - checkout total.
        # An unpaid checkout therefore has the negative gross total.
        balance=money(payment['totalBalance'],channel['currencyCode'],allow_negative=True)
        if Decimal(balance['amount'])!=-Decimal(str(row['totalPrice']['gross']['amount'])):raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED)
    except (KeyError,TypeError,ValueError):invalid_provider()


def prepare(request,client_reference,expected_updated_at,expected_total,currency,terms_version,accepted_terms,payment_method='COD',wallet_scope=None,wallet_terms_digest=None,auction_offer_id=None,multi_shop_digest=None,multi_shop_accepted=None):
    """A durable outer transaction must commit the intent before any native create call.

    Django rejects use inside a non-test outer transaction. Thus enabling global
    ATOMIC_REQUESTS/ATOMIC_MUTATIONS cannot silently erase an already-sent intent.
    """
    try:reference=uuid.UUID(str(client_reference))
    except (ValueError,TypeError,AttributeError):raise DomainError(ErrorCode.VALIDATION_INVALID,'clientReference')
    total=expected_amount(expected_total);updated=timestamp(expected_updated_at)
    if not isinstance(currency,str) or not re.fullmatch(r'[A-Z]{3}',currency):raise DomainError(ErrorCode.VALIDATION_INVALID,'currency')
    if accepted_terms is not True:raise DomainError(ErrorCode.ORDER_TERMS_REQUIRED,'acceptedTerms')
    if not isinstance(terms_version,str) or len(terms_version)>64:raise DomainError(ErrorCode.VALIDATION_INVALID,'termsVersion')
    if payment_method not in ('COD','HELD_TRANSFER','FUZCAKE_WALLET'):raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'paymentMethod')
    if payment_method!='FUZCAKE_WALLET' and wallet_scope is not None:raise DomainError(ErrorCode.VALIDATION_INVALID,'walletScope')
    if payment_method!='FUZCAKE_WALLET' and wallet_terms_digest is not None:raise DomainError(ErrorCode.VALIDATION_INVALID,'walletTermsDigest')
    terms=[updated.isoformat(),format(total.normalize(),'f'),currency,terms_version]
    if payment_method!='COD':terms.append(payment_method)
    if payment_method=='FUZCAKE_WALLET':
        if not isinstance(wallet_scope,str) or len(wallet_scope)!=64:raise DomainError(ErrorCode.VALIDATION_INVALID,'walletScope')
        if not isinstance(wallet_terms_digest,str) or len(wallet_terms_digest)!=64:raise DomainError(ErrorCode.VALIDATION_INVALID,'walletTermsDigest')
        terms.extend([wallet_scope,wallet_terms_digest])
    if auction_offer_id is not None:
        if payment_method!='FUZCAKE_WALLET':raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED)
        terms.append(str(auction_offer_id))
    if multi_shop_digest is not None or multi_shop_accepted is not None:
        if not isinstance(multi_shop_digest,str) or len(multi_shop_digest)>1024 or multi_shop_accepted is not True:
            raise DomainError(ErrorCode.ORDER_SHOP_QUOTE_REQUIRED,'multiShopDigest')
        terms.extend(['MULTI_SHOP',multi_shop_digest,multi_shop_accepted])
    digest=hashlib.sha256(json.dumps(terms,separators=(',',':')).encode()).hexdigest()
    with transaction.atomic(durable=True):
        user=actor(request,lock=True)
        existing=OrderPlacement.objects.filter(user=user,client_reference=reference).first()
        if existing:
            history_gate()
            if existing.digest!=digest:raise DomainError(ErrorCode.CONFLICT,'clientReference')
            return existing,False
        p=config()
        if not settings.POLICY['checkout']['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
        if payment_method=='COD' and not p['cod_enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
        if payment_method=='HELD_TRANSFER':
            from .order_governance import transfer_gate
            transfer_gate()
        if payment_method=='FUZCAKE_WALLET':
            from .wallet_payments import new_gate
            new_gate(request,total,currency,wallet_terms_digest)
        required_version=settings.POLICY['wallet_payments']['terms_version'] if payment_method=='FUZCAKE_WALLET' else p['terms_version']
        if terms_version!=required_version:raise DomainError(ErrorCode.ORDER_TERMS_REQUIRED,'termsVersion')
        ensure_cart_mutable(user)
        link,row=checkout.current(user,updated,auction_offer_id,for_write=True)
        managed_catalog_gate(row)
        if not row['isShippingRequired'] or not checkout.project(user,link,row)['details_complete']:
            raise DomainError(ErrorCode.ORDER_CHECKOUT_INCOMPLETE)
        if Decimal(str(row['totalPrice']['gross']['amount']))!=total or row['totalPrice']['gross']['currency']!=currency:
            raise DomainError(ErrorCode.CONFLICT,'expectedTotal')
        from .seller_entitlements import capture
        seller_snapshot=capture(row)
        from .seller_delivery import accepted
        seller_delivery=accepted(user,link,row)
        multi_shop=None
        shop_count=len({line['store_id'] for line in seller_snapshot})
        if shop_count>1 and (payment_method!='COD' or multi_shop_digest is not None):
            if auction_offer_id is not None:raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED)
            from .multi_shop import accept,config as multi_config
            if not multi_config()['enabled'] and multi_shop_digest is None:raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'paymentMethod')
            multi_shop=accept(user,row,seller_snapshot,seller_delivery,payment_method,multi_shop_digest,multi_shop_accepted)
        elif multi_shop_digest is not None:raise DomainError(ErrorCode.ORDER_SHOP_QUOTE_CHANGED,'multiShopDigest')
        if payment_method in ('HELD_TRANSFER','FUZCAKE_WALLET'):
            from collections import Counter
            expected=Counter((line['variant']['product']['id'],line['variant']['id']) for line in row['lines'] for _ in range(line['quantity']))
            captured=Counter((line['product_id'],line['variant_id']) for line in seller_snapshot for _ in range(line['quantity']))
            if captured!=expected or shop_count!=1 and multi_shop is None:
                raise DomainError(ErrorCode.ORDER_PAYMENT_UNSUPPORTED,'paymentMethod')
        preflight(link,row)
        token=checkout_token(link.checkout_id)
        probe=OrderPlacement(checkout_id=link.checkout_id,checkout_token=token,channel_slug=link.channel_slug,currency=currency)
        if find_order(probe) is not None:raise DomainError(ErrorCode.CONFLICT,'cart')
        placement=OrderPlacement.objects.create(user=user,client_reference=reference,digest=digest,checkout_id=link.checkout_id,
            checkout_token=token,channel_slug=link.channel_slug,expected_total=total,currency=currency,
            seller_snapshot=seller_snapshot,payment_method=payment_method,
            terms_snapshot=dict(seller_delivery=seller_delivery,version=required_version,instructions=p['cod_instructions'] if payment_method=='COD' else settings.POLICY['wallet_payments']['instructions'] if payment_method=='FUZCAKE_WALLET' else settings.POLICY['order_governance']['transfer_instructions'],accepted_at=timezone.now().isoformat()))
        if multi_shop is not None:
            from .multi_shop import freeze
            placement.terms_snapshot['multi_shop']=multi_shop
            placement.save(update_fields=['terms_snapshot'])
            freeze(placement,multi_shop)
        if payment_method=='FUZCAKE_WALLET':
            from .wallet_payments import reserve
            from .wallet_payments import frozen_terms
            placement.terms_snapshot['wallet']=frozen_terms()
            placement.save(update_fields=['terms_snapshot'])
            if auction_offer_id is not None:
                from apps.auctions.checkout import bind
                bind(placement,auction_offer_id,row)
            reserve(request,placement,wallet_scope,wallet_terms_digest)
        if payment_method=='HELD_TRANSFER':
            from .models import OrderFunds
            if multi_shop is None:OrderFunds.objects.create(placement=placement,amount=total,currency=currency)
            else:
                for allocation in placement.shop_allocations.order_by('store_id'):
                    if allocation.amount>0:OrderFunds.objects.create(placement=placement,allocation=allocation,amount=allocation.amount,currency=currency)
    return placement,True


@transaction.atomic
def finish(id,value,initial=True):
    """Commit a proven native order mapping and release only the matching checkout link."""
    preview=OrderPlacement.objects.get(pk=id)
    User.objects.select_for_update().get(pk=preview.user_id)
    row=OrderPlacement.objects.select_for_update().get(pk=id)
    native_id,snapshot=native_order(value,row)
    if row.native_order_id and row.native_order_id!=native_id:invalid_provider()
    if row.snapshot and parse_datetime(snapshot['updated_at'])<parse_datetime(row.snapshot['updated_at']):return row
    if initial and row.state not in CREATED:
        reasons=[]
        if Decimal(snapshot['total']['gross']['amount'])!=row.expected_total:reasons.append('TOTAL_CHANGED')
        if snapshot['is_paid'] or Decimal(snapshot['total_charged']['amount'])!=0:reasons.append('UNEXPECTED_PAYMENT')
        if snapshot['status']!='UNCONFIRMED':reasons.append('ORDER_NOT_UNCONFIRMED')
        row.attention_reasons=reasons
        row.state='CREATED_REVIEW_REQUIRED' if reasons else 'CREATED'
    from .order_history import search_text
    row.native_order_id=native_id;row.snapshot=snapshot;row.failure_code='';row.observed_at=timezone.now()
    row.search_text=search_text(snapshot)
    row.save(update_fields=['native_order_id','snapshot','search_text','state','attention_reasons','failure_code','observed_at','updated_at'])
    from .seller_entitlements import prove
    try:
        with transaction.atomic():
            prove(row,value)
    except Exception as error:
        logger.warning('Order optional seller proof could not persist placement=%s error=%s', row.pk, type(error).__name__)
    if row.payment_method=='FUZCAKE_WALLET':
        from .wallet_payments import native_created
        native_created(row)
        from apps.auctions.checkout import finish as finish_auction
        finish_auction(row)
    CartLink.objects.filter(user_id=row.user_id,checkout_id=row.checkout_id).update(checkout_id='',channel_slug='')
    return row


@transaction.atomic
def mark(id,state,failure_code=''):
    """Never downgrade a mapping already proven by a concurrent read-only reconciliation."""
    preview=OrderPlacement.objects.get(pk=id)
    User.objects.select_for_update().get(pk=preview.user_id)
    row=OrderPlacement.objects.select_for_update().get(pk=id)
    if row.state in PENDING:
        row.state=state;row.failure_code=failure_code
        row.save(update_fields=['state','failure_code','updated_at'])
        if state=='REJECTED' and row.payment_method=='FUZCAKE_WALLET':
            from .wallet_payments import native_rejected
            native_rejected(row)
            from apps.auctions.checkout import rejected
            rejected(row)
    return row


def enrich_seller_proof(row, value):
    """Optional catalog resolvers cannot roll back a proven native order mapping."""
    if not row.seller_snapshot or all('variant' in line for line in value.get('lines', [])):
        return
    try:
        detail=order_client.query(PROOF_READ, {'id':row.native_order_id}).get('order')
        if not detail or detail.get('id') != row.native_order_id:
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
        native_order(detail,row)
        from .seller_entitlements import prove
        if row.payment_method=='FUZCAKE_WALLET':
            finish(row.pk,detail,initial=False)
        else:
            with transaction.atomic():
                prove(row,detail)
    except Exception as error:
        logger.warning('Order optional seller proof unavailable placement=%s error=%s', row.pk, type(error).__name__)


def place(request,**values):
    """Send at most once per committed intent. Replays only read the durable record."""
    row,send=prepare(request,**values)
    if not send:return project(row)
    try:
        data=order_client.query(CREATE if row.payment_method=='COD' else CREATE.replace('value:"COD"','value:"'+row.payment_method+'"'),{'id':row.checkout_id})
        result=data['orderCreateFromCheckout']
        if not isinstance(result,dict) or not isinstance(result['errors'],list):invalid_provider()
        if result.get('order') is not None:
            if result['errors']:invalid_provider()
            row=finish(row.pk,result['order'])
            enrich_seller_proof(row,result['order'])
        elif result['errors']:
            code=result['errors'][0].get('code')
            logger.warning('Order create rejected placement=%s native_code=%s', row.pk, code if code in REJECTIONS else 'UNCLASSIFIED')
            if any(not isinstance(issue,dict) or issue.get('code') not in REJECTIONS for issue in result['errors']):invalid_provider()
            row=mark(row.pk,'REJECTED',REJECTIONS[code].value)
        else:invalid_provider()
    except Exception as error:
        logger.warning('Order placement requires reconciliation placement=%s error=%s code=%s', row.pk, type(error).__name__, error.code.value if isinstance(error,DomainError) else 'LOCAL_FINALIZATION')
        # A timeout, malformed response or local finalization failure can follow native commit.
        # Keep the original durable intent even if the database is temporarily unavailable.
        try:row=mark(row.pk,'UNKNOWN',error.code.value if isinstance(error,DomainError) else ErrorCode.ORDER_OUTCOME_UNKNOWN.value)
        except Exception:raise DomainError(ErrorCode.ORDER_OUTCOME_UNKNOWN) from None
    # A native create may already have committed. Keep its durable mapping even
    # when the session was revoked while awaiting the provider; deny projection.
    actor(request)
    return project(row)


def owned(request,id=None,client_reference=None):
    user=actor(request);history_gate()
    rows=OrderPlacement.objects.filter(user=user)
    if id is not None:rows=rows.filter(pk=identifier(id))
    else:rows=rows.filter(client_reference=client_reference)
    row=rows.first()
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
    return row


def get_placement(request,client_reference):return project(owned(request,client_reference=client_reference))


def pending(request):
    """Recover the caller's unresolved reference after a browser reload; never expose a native capability."""
    user=actor(request);history_gate()
    row=OrderPlacement.objects.filter(user=user,state__in=PENDING).order_by('-pk').first()
    return project(row) if row else None


def reconcile(request,client_reference):
    """Read only: zero matches stays unknown, never retries the native mutation or unlocks the cart."""
    # Serialize a missing-reference decision with prepare's durable-intent commit.
    # A browser nonce alone is not evidence that the server submitted an order.
    with transaction.atomic():
        user=actor(request,lock=True);history_gate()
        row=OrderPlacement.objects.select_for_update().filter(user=user,client_reference=client_reference).first()
        if row is None:
            if OrderPlacement.objects.filter(user=user,state__in=PENDING).exists():
                raise DomainError(ErrorCode.ORDER_OUTCOME_UNKNOWN)
            raise DomainError(ErrorCode.ORDER_REQUEST_NOT_SUBMITTED)
    if row.state not in PENDING:return project(row)
    value=find_order(row)
    if value is not None:
        row=finish(row.pk,value)
        enrich_seller_proof(row,value)
    actor(request)
    return project(row)


def get_order(request,id):
    row=owned(request,id=id)
    if row.state not in CREATED:raise DomainError(ErrorCode.NOT_FOUND,'id')
    return project(row)['order']


def refresh(request,id):
    """Explicit native read refreshes the owned order snapshot; no order/payment mutation is called."""
    row=owned(request,id=id)
    if row.state not in CREATED:raise DomainError(ErrorCode.NOT_FOUND,'id')
    data=order_client.query(READ,{'id':row.native_order_id})
    if not isinstance(data,dict) or data.get('order') is None:raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
    if data['order'].get('id')!=row.native_order_id:invalid_provider()
    with transaction.atomic():
        actor(request,lock=True)
        row=finish(row.pk,data['order'],initial=False)
    enrich_seller_proof(row,data['order'])
    actor(request)
    return project(row)['order']


def listing(request,first=None,before_id=None,after=None,filter=None,order='NEWEST'):
    from .order_history import page
    return page(request,first=first,before_id=before_id,after=after,filter=filter,order=order)
