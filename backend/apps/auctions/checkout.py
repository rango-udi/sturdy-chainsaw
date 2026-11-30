# SPDX-License-Identifier: AGPL-3.0-only
"""Prepare a separately owner-bound native checkout for an accepted auction offer."""
from decimal import Decimal, InvalidOperation
from types import SimpleNamespace
from uuid import uuid4

from django.db import transaction
from django.utils import timezone
from apps.accounts.models import User
from apps.core.errors import DomainError, ErrorCode
from . import stock
from .credit_holds import set_hold
from .models import (MarketplaceAuction as Auction, MarketplaceOffer as Offer,
    MarketplaceCheckoutPreparation as Preparation, MarketplaceOrderBinding as Binding,
    MarketplaceAuctionEvent as Event, AuctionCreditHold)

PRICE = '''mutation($id:ID!,$lines:[CheckoutLineUpdateInput!]!){checkoutLinesUpdate(id:$id,lines:$lines){errors{code field} checkout{id}}}'''


def owned(user, offer_id):
    """Resolve an offer only for its current authenticated buyer."""
    offer = Offer.objects.select_related('auction').filter(pk=offer_id, buyer=user).first()
    if offer is None:
        raise DomainError(ErrorCode.NOT_FOUND, 'auctionOfferId')
    return offer


def payable(offer):
    """Reject expired, disputed or already-bound payment obligations before a new intent."""
    if (offer.status != 'PAYMENT_DUE' or offer.auction.status != 'AWAITING_PAYMENT'
            or offer.review_required_at is not None or offer.payment_disputed_at is not None
            or timezone.now() >= offer.expires_at or Binding.objects.filter(offer=offer, active=True).exists()):
        raise DomainError(ErrorCode.WALLET_PAYMENT_REVIEW_REQUIRED)


def link_for(user, offer_id, for_write=False):
    """Resolve a local buyer-owned offer, never a browser-supplied native capability."""
    offer = owned(user, offer_id)
    if offer.status!='PAYMENT_DUE':
        raise DomainError(ErrorCode.NOT_FOUND, 'auctionOfferId')
    from .marketplace import credit_terms_digest
    prepared = Preparation.objects.filter(offer=offer, state='READY',terms_digest=credit_terms_digest(offer.auction,offer)).exists()
    if not prepared:
        raise DomainError(ErrorCode.CHECKOUT_REQUIRED)
    if for_write:
        payable(offer)
        lease = stock.require_held(offer.auction)
    else:
        lease = stock.Lease.objects.get(auction=offer.auction)
    return SimpleNamespace(checkout_id=lease.checkout_id, channel_slug=lease.channel_slug,
                           auction_reference=lease.reference, auction_offer_id=offer.pk)


def verify_price(offer, row):
    """Native quantity, identity and gross price must match the frozen obligation."""
    try:
        lines = row['lines']
        expected = offer.amount + offer.fee
        if (len(lines) != 1 or lines[0]['quantity'] != 1
                or lines[0]['variant']['id'] != offer.auction.product.variant_id
                or Decimal(str(row['subtotalPrice']['gross']['amount'])) != expected
                or row['subtotalPrice']['gross']['currency'] != offer.auction.currency):
            raise ValueError()
    except (KeyError, TypeError, ValueError, InvalidOperation):
        raise DomainError(ErrorCode.CONFLICT, 'auctionPrice') from None


def prepare(request, offer_id, expected_revision, client_reference, terms_digest, accepted_terms):
    """Commit consent before the absolute native price update; unknown is read-recoverable."""
    from .marketplace import actor, fingerprint, credit_terms_digest, view
    from apps.commerce import checkout
    with transaction.atomic(durable=True):
        user = User.objects.select_for_update(no_key=True).get(pk=actor(request).pk)
        actor(request)
        preview = owned(user, offer_id)
        auction = Auction.objects.select_for_update().get(pk=preview.auction_id)
        offer = Offer.objects.select_for_update().get(pk=preview.pk)
        offer.auction = auction
        hashed = fingerprint('PREPARE_CHECKOUT', [offer_id, expected_revision, terms_digest, accepted_terms])
        previous = Event.objects.filter(actor=user, client_reference=client_reference).first()
        if previous:
            if previous.digest != hashed:
                raise DomainError(ErrorCode.CONFLICT, 'clientReference')
            return view(auction, user)
        if accepted_terms is not True:
            raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'acceptedTerms')
        if terms_digest != credit_terms_digest(auction, offer) or auction.revision != expected_revision:
            raise DomainError(ErrorCode.CONFLICT, 'termsDigest')
        payable(offer)
        lease = stock.require_held(auction)
        link = SimpleNamespace(checkout_id=lease.checkout_id, channel_slug=lease.channel_slug,
                               auction_reference=lease.reference, auction_offer_id=offer.pk)
        row = checkout.read(link)
        if row is None or len(row['lines']) != 1 or row['lines'][0]['variant']['id'] != lease.variant_id:
            raise DomainError(ErrorCode.CHECKOUT_REQUIRED)
        preparation, _ = Preparation.objects.get_or_create(offer=offer)
        preparation.terms_digest = terms_digest
        preparation.state = 'SUBMITTING'
        preparation.failure_code = ''
        preparation.save()
        Event.objects.create(auction=auction, actor=user, client_reference=client_reference,
                             digest=hashed, action='PREPARE_CHECKOUT')
    try:
        response=stock.stock_provider.call('PREPARE',lease.reference,document=PRICE,
            offerReference=str(offer.pk),variables={'id':link.checkout_id,'lines':[
                {'lineId':row['lines'][0]['id'],'price':str(offer.amount+offer.fee)}]})
        payload=response.get('native',{}).get('checkoutLinesUpdate') if isinstance(response.get('native'),dict) else None
        if not isinstance(payload,dict) or not isinstance(payload.get('errors'),list):
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
        if payload['errors']:
            raise DomainError(ErrorCode.CHECKOUT_REJECTED)
        if not isinstance(payload.get('checkout'),dict) or payload['checkout'].get('id')!=lease.checkout_id:
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
        verify_price(offer, checkout.read(link))
        Preparation.objects.filter(pk=preparation.pk).update(state='READY', failure_code='')
    except DomainError as error:
        Preparation.objects.filter(pk=preparation.pk).update(state='UNKNOWN', failure_code=error.code.value)
    # Re-read the current identity before projecting a response after network I/O.
    return view(Auction.objects.get(pk=auction.pk), actor(request))


def reconcile(request, offer_id):
    """Recover a consented price preparation by reading its exact native offer context."""
    from .marketplace import actor, view
    from apps.commerce import checkout
    user = actor(request)
    offer = owned(user, offer_id)
    preparation = Preparation.objects.filter(offer=offer).first()
    if preparation is None:
        raise DomainError(ErrorCode.NOT_FOUND)
    from .marketplace import credit_terms_digest
    if preparation.terms_digest!=credit_terms_digest(offer.auction,offer):
        raise DomainError(ErrorCode.CONFLICT,'termsDigest')
    lease = stock.require_held(offer.auction)
    proof=stock.stock_provider.call('READ',lease.reference)
    if proof.get('buyerContext')!=str(offer.pk):
        raise DomainError(ErrorCode.CONFLICT, 'auctionPrice')
    link = SimpleNamespace(checkout_id=lease.checkout_id, channel_slug=lease.channel_slug)
    row = checkout.read(link)
    verify_price(offer, row)
    with transaction.atomic():
        User.objects.select_for_update(no_key=True).get(pk=user.pk)
        actor(request)
        auction = Auction.objects.select_for_update().get(pk=offer.auction_id)
        offer.refresh_from_db()
        offer.auction = auction
        payable(offer)
        Preparation.objects.filter(pk=preparation.pk).update(state='READY', failure_code='')
    return view(auction, user)


def bind(placement, offer_id, row):
    """Transfer collateral into the order intent without making excess credit spendable."""
    preview = owned(placement.user, offer_id)
    auction = Auction.objects.select_for_update().get(pk=preview.auction_id)
    offer = Offer.objects.select_for_update().get(pk=preview.pk)
    offer.auction = auction
    payable(offer)
    stock.require_held(auction)
    verify_price(offer, row)
    hold = AuctionCreditHold.objects.filter(auction=auction, wallet__user_id=placement.user_id).first()
    previous = hold.amount if hold else Decimal(0)
    binding = Binding.objects.create(offer=offer, placement=placement, previous_hold=previous)
    set_hold(auction.pk, offer.buyer_id, max(0, previous - placement.expected_total), uuid4())
    from .marketplace import credit_terms_digest
    placement.terms_snapshot['auction'] = dict(offer_id=str(offer.pk), auction_id=str(auction.pk),
        amount=str(offer.amount), fee=str(offer.fee), terms_digest=credit_terms_digest(auction, offer))
    placement.save(update_fields=['terms_snapshot'])
    return binding


def finish(placement):
    """A proved native order and order-bound credit replace the auction obligation once."""
    binding = Binding.objects.filter(placement=placement, active=True).select_related('offer').first()
    if binding is None:
        return
    auction = Auction.objects.select_for_update().get(pk=binding.offer.auction_id)
    offer = Offer.objects.select_for_update().get(pk=binding.offer_id)
    from apps.commerce.models import WalletOrderPayment
    payment = WalletOrderPayment.objects.get(placement=placement)
    if payment.status != 'HELD' or offer.status == 'ORDERED':
        return
    # Seller entitlement proof was checked by the existing wallet native_created path.
    set_hold(auction.pk, offer.buyer_id, 0, uuid4())
    offer.status = 'ORDERED'
    offer.save(update_fields=['status'])
    auction.status = 'ORDERED'
    auction.revision += 1
    auction.save(update_fields=['status', 'revision'])
    stock.Lease.objects.filter(auction=auction).update(state='CONVERTED')
    Preparation.objects.filter(offer=offer).update(state='CONSUMED')
    from apps.notifications.auction_events import offer_changed
    offer_changed(offer, 'ORDERED')


def rejected(placement):
    """Explicit native rejection restores the original collateral in the same transaction."""
    binding = Binding.objects.filter(placement=placement, active=True).select_related('offer').first()
    if binding is None:
        return
    set_hold(binding.offer.auction_id, binding.offer.buyer_id, binding.previous_hold, uuid4())
    binding.active = False
    binding.save(update_fields=['active'])


def cancellable_review(placement):
    """Allow consented cancellation of an unpaid auction order with a price/status mismatch."""
    return (placement.payment_method=='FUZCAKE_WALLET' and placement.state=='CREATED_REVIEW_REQUIRED'
        and bool(placement.attention_reasons)
        and set(placement.attention_reasons)<={'TOTAL_CHANGED','ORDER_NOT_UNCONFIRMED'}
        and Binding.objects.filter(placement=placement,active=True,placement__wallet_payments__status='RESERVED').exists())


def refundable_reservation(placement,payment):
    """A confirmed canceled native order may discharge the original reserved credit."""
    return (payment.status=='RESERVED' and Binding.objects.filter(placement=placement,active=True).exists()
        and (placement.state=='CREATED' and not placement.attention_reasons or cancellable_review(placement)))


def refunded(placement):
    """Finish a canceled order which never activated the auction payment mapping."""
    binding=Binding.objects.select_related('offer').filter(placement=placement,active=True).first()
    if binding is None or binding.offer.status=='ORDERED':return
    auction=Auction.objects.select_for_update().get(pk=binding.offer.auction_id)
    offer=Offer.objects.select_for_update().get(pk=binding.offer_id)
    set_hold(auction.pk,offer.buyer_id,0,uuid4())
    offer.status='FAILED';offer.failure_reason='The unpaid native auction order was canceled and its credit was refunded.'
    offer.save(update_fields=['status','failure_reason'])
    auction.status='UNSOLD';auction.revision+=1;auction.save(update_fields=['status','revision'])
    stock.Lease.objects.filter(auction=auction).update(state='CONVERTED')
    Preparation.objects.filter(offer=offer).update(state='CONSUMED')
    from apps.notifications.auction_events import offer_changed
    offer_changed(offer,'ORDER_REFUNDED')
