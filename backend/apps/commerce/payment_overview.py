# SPDX-License-Identifier: AGPL-3.0-only
"""Owner-only payment source observations; never merge cash, native charges and sandbox money."""
import re
from decimal import Decimal
from django.conf import settings
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from apps.accounts.administration import identifier
from apps.core.errors import DomainError, ErrorCode
from . import orders, order_client, cancellations, sandbox_payments, cod_native_posting
from .models import OrderPlacement, CodCollection, SandboxPayment, CodNativePosting


def config():return settings.POLICY['payment_overview']


def bound(request,order_id,lock=False):
    user=orders.actor(request,lock=lock);orders.history_gate()
    if not config()['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)
    rows=OrderPlacement.objects.select_for_update() if lock else OrderPlacement.objects
    row=rows.filter(pk=identifier(order_id,'orderId'),user=user,state__in=orders.CREATED).first()
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'orderId')
    return row


def money(value,currency):
    # Cached projections are strings. Bound input before Decimal formatting, including exponents.
    if not isinstance(value,dict) or value.get('currency')!=currency:raise ValueError('Currency mismatch')
    amount=value.get('amount')
    if not isinstance(amount,str) or not re.fullmatch(r'[0-9]{1,24}(?:\.[0-9]{1,6})?',amount):raise ValueError('Invalid exact amount')
    return dict(amount=format(Decimal(amount),'f'),currency=currency)


def aware(value):
    return value is not None and hasattr(value,'tzinfo') and not timezone.is_naive(value)


def native(order,now):
    base=dict(source='SALEOR_CACHED_ORDER',is_demo=False,availability='INVALID_DATA')
    try:
        data=order.snapshot
        if not isinstance(data,dict) or type(data['is_paid']) is not bool:raise ValueError('Invalid native flags')
        if data['charge_status'] not in ('NONE','PARTIAL','FULL','OVERCHARGED') or data['status'] not in orders.STATUSES:raise ValueError('Unknown native state')
        raw=data['updated_at']
        if not isinstance(raw,str) or len(raw)>100:raise ValueError('Invalid native timestamp')
        updated=parse_datetime(raw);observed=order.observed_at
        if not aware(updated) or not aware(observed) or observed>now:raise ValueError('Invalid observation timestamp')
        total=money(data['total']['gross'],order.currency);charged=money(data['total_charged'],order.currency)
        stale=(now-observed).total_seconds()>config()['max_snapshot_age_seconds']
        return dict(base,availability='STALE' if stale else 'AVAILABLE',is_paid=data['is_paid'],charge_status=data['charge_status'],
            order_status=data['status'],total=total,total_charged=charged,observed_at=observed,native_updated_at=updated)
    except (KeyError,TypeError,ValueError,OverflowError):return base


def cash(order):
    base=dict(source='ADMIN_COD_CASH_RECORD',is_demo=False,availability='DISABLED')
    if not settings.POLICY['cod_collections']['enabled']:return base
    row=CodCollection.objects.select_for_update().filter(placement=order).first()
    if row is None:return dict(base,availability='AVAILABLE',status='NOT_RECORDED',posting_state='NOT_REQUESTED',posting_matches_observation=False)
    try:
        amount=money(dict(amount=format(row.amount,'f'),currency=row.currency),order.currency)
        if Decimal(amount['amount'])<=0 or row.status not in ('RECORDED','VOIDED') or row.revision<1:raise ValueError('Invalid cash record')
        if (row.status=='VOIDED')!=(row.voided_at is not None) or not aware(row.collected_at) or not aware(row.updated_at):raise ValueError('Invalid cash timestamps')
        posting=CodNativePosting.objects.select_for_update().filter(placement=order,collection=row).first()
        try:updated=parse_datetime(order.snapshot.get('updated_at',''))
        except (TypeError,ValueError,AttributeError):updated=None
        matched=bool(posting and posting.state=='CONFIRMED' and posting.collection_revision==row.revision and updated is not None
            and posting.verified_native_updated_at==updated and posting.verified_observed_at is not None and posting.verified_observed_at==order.observed_at)
        return dict(base,availability='AVAILABLE',id=row.pk,status=row.status,revision=row.revision,amount=amount,
            collected_at=row.collected_at,updated_at=row.updated_at,voided_at=row.voided_at,
            posting_state=posting.state if posting else 'NOT_REQUESTED',posting_confirmed_at=posting.confirmed_at if posting else None,
            posting_matches_observation=matched)
    except (TypeError,ValueError,OverflowError):return dict(base,availability='INVALID_DATA')


def sandbox(order,now):
    base=dict(source='VNPAY_SANDBOX',is_demo=True,availability='DISABLED')
    try:sandbox_payments.gate()
    except DomainError as error:
        return dict(base,availability='DISABLED' if error.code==ErrorCode.FEATURE_DISABLED else 'UNCONFIGURED')
    limit=config()['max_sandbox_attempts']
    rows=list(SandboxPayment.objects.select_for_update().filter(placement=order,user_id=order.user_id).order_by('-id')[:limit+1])
    if len(rows)>limit:return dict(base,availability='SCAN_LIMIT')
    counts=dict(pending_count=0,expired_pending_count=0,succeeded_count=0,failed_count=0,review_required_count=0)
    keys=dict(PENDING='pending_count',SUCCEEDED='succeeded_count',FAILED='failed_count',REVIEW_REQUIRED='review_required_count')
    try:
        for row in rows:
            if row.status not in keys or not aware(row.created_at) or not aware(row.expires_at) or row.expires_at<row.created_at:raise ValueError('Invalid sandbox state')
            if row.callback_at is not None and not aware(row.callback_at):raise ValueError('Invalid callback timestamp')
            if row.amount<=0 or row.amount!=row.amount.to_integral_value():raise ValueError('Invalid sandbox amount')
            counts[keys[row.status]]+=1
            counts['expired_pending_count']+=int(row.status=='PENDING' and row.expires_at<=now)
        latest=rows[0] if rows else None
        result=dict(base,availability='AVAILABLE',attempt_count=len(rows),**counts)
        if latest:result.update(latest_id=latest.pk,latest_status=latest.status,latest_expired=latest.expires_at<=now,
            latest_amount=money(dict(amount=format(latest.amount,'f'),currency='VND'),'VND'),
            observed_at=latest.callback_at or latest.created_at)
        return result
    except (TypeError,ValueError,OverflowError):return dict(base,availability='INVALID_DATA')


def project(order):
    now=timezone.now();native_view=native(order,now);cash_view=cash(order);sandbox_view=sandbox(order,now)
    review=[];attention=[]
    if order.state=='CREATED_REVIEW_REQUIRED':review.append('ORDER_PLACEMENT_REQUIRES_REVIEW')
    if native_view['availability'] in ('AVAILABLE','STALE'):
        if Decimal(native_view['total']['amount'])!=order.expected_total:review.append('ORDER_TOTAL_CHANGED')
        if cash_view.get('status')=='RECORDED':
            if native_view['is_paid'] or native_view['charge_status']!='NONE' or Decimal(native_view['total_charged']['amount'])>0:
                if not cash_view.get('posting_matches_observation'):review.append('CASH_AND_NATIVE_PAYMENT_OBSERVED')
            if native_view['order_status'] in ('CANCELED','EXPIRED','RETURNED','PARTIALLY_RETURNED'):
                review.append('CASH_RECORD_FOR_CLOSED_OR_RETURNED_ORDER')
    if cash_view.get('status')=='RECORDED' and Decimal(cash_view['amount']['amount'])!=order.expected_total:review.append('CASH_AMOUNT_REQUIRES_REVIEW')
    posting_state=cash_view.get('posting_state')
    if posting_state in ('SUBMITTING','UNKNOWN'):review.append('COD_NATIVE_POSTING_UNRESOLVED')
    if posting_state=='CONFIRMED' and not cash_view.get('posting_matches_observation'):review.append('COD_NATIVE_POSTING_REQUIRES_RECHECK')
    if native_view['availability']=='STALE':attention.append('NATIVE_SNAPSHOT_STALE')
    if native_view['availability']=='INVALID_DATA':attention.append('NATIVE_DATA_UNAVAILABLE')
    if cash_view['availability']=='INVALID_DATA':attention.append('CASH_DATA_UNAVAILABLE')
    if sandbox_view['availability'] in ('UNCONFIGURED','SCAN_LIMIT','INVALID_DATA'):attention.append('SANDBOX_DATA_UNAVAILABLE')
    from .models import WalletOrderPayment
    from .wallet_payments import project as wallet_project
    wallets=list(WalletOrderPayment.objects.filter(placement=order).order_by('pk'))
    wallet=wallets[0] if len(wallets)==1 else None
    return dict(wallet_allocations=[wallet_project(row) for row in wallets],wallet_credit=wallet_project(wallet) if wallet else None,order_id=order.pk,placement_state=order.state,original_total=dict(amount=format(order.expected_total,'f'),currency=order.currency),
        source='OWNER_PAYMENT_OVERVIEW',as_of=now,native=native_view,cod_cash=cash_view,vnpay_sandbox=sandbox_view,
        requires_review=bool(review),review_reasons=review,attention_reasons=attention,
        refresh_recommended=native_view['availability']!='AVAILABLE' or posting_state in ('SUBMITTING','UNKNOWN') or (posting_state=='CONFIRMED' and not cash_view.get('posting_matches_observation')))


@transaction.atomic
def get(request,order_id):
    # Cash writers and order refreshes also lock this order; sandbox IPN takes only its own row.
    return project(bound(request,order_id,lock=True))


def refresh(request,order_id):
    """Only an explicit mutation reads Saleor. A provider failure leaves the old observation intact."""
    preview=bound(request,order_id)
    document=cod_native_posting.READ if CodNativePosting.objects.filter(placement=preview).exists() else orders.READ
    data=order_client.query(document,{'id':preview.native_order_id})
    if not isinstance(data,dict) or not isinstance(data.get('order'),dict):orders.invalid_provider()
    with transaction.atomic():
        order=bound(request,order_id,lock=True)
        cancellations.cache_native(order,data['order'])
        if CodNativePosting.objects.filter(placement=order).exists():cod_native_posting.observe_locked(order,data['order'],request.user)
        return project(order)
