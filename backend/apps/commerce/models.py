# SPDX-License-Identifier: AGPL-3.0-only
"""Account-scoped links to Saleor checkouts; no copied price or stock authority."""
from django.conf import settings
from django.db import models
from django.db.models import Q


class CartLink(models.Model):
    """One private active checkout capability per local account.

    checkout_id is confidential and never returned through the platform API.
    An empty ID means no checkout has been created. Channel is recorded to
    prevent silently moving an existing cart after a deployment channel change.
    """

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                               related_name='cart_link')
    checkout_id = models.CharField(max_length=255, blank=True)
    channel_slug = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class OrderPlacement(models.Model):
    """Durable owner-bound intent before a single irreversible Saleor create request.

    Native identifiers are private capabilities. A pending/unknown intent locks
    cart writes until read-only reconciliation proves that its order exists.
    """
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='order_placements')
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    checkout_id = models.CharField(max_length=255)
    checkout_token = models.UUIDField()
    channel_slug = models.CharField(max_length=255)
    state = models.CharField(max_length=32, default='SUBMITTING')
    payment_method = models.CharField(max_length=24, default='COD')
    expected_total = models.DecimalField(max_digits=24, decimal_places=6)
    currency = models.CharField(max_length=3)
    terms_snapshot = models.JSONField()
    seller_snapshot = models.JSONField(default=list)
    native_order_id = models.CharField(max_length=255, unique=True, null=True, blank=True)
    snapshot = models.JSONField(null=True, blank=True)
    search_text = models.TextField(default='', blank=True, editable=False)
    attention_reasons = models.JSONField(default=list)
    failure_code = models.CharField(max_length=64, blank=True)
    observed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        permissions = [('view_order_reports', 'View platform cached order and native payment observation reports'),
                       ('manage_platform_orders', 'View and reconcile platform orders with customer contact details')]
        constraints = [
            models.CheckConstraint(condition=Q(payment_method__in=['COD','HELD_TRANSFER','FUZCAKE_WALLET']),name='placement_payment_method'),
            models.UniqueConstraint(fields=['user','client_reference'], name='order_placement_owner_reference'),
            models.UniqueConstraint(fields=['checkout_id'], condition=models.Q(state__in=['SUBMITTING','UNKNOWN','CREATED','CREATED_REVIEW_REQUIRED']), name='order_one_active_checkout'),
            models.CheckConstraint(condition=models.Q(state__in=['SUBMITTING','UNKNOWN','REJECTED','CREATED','CREATED_REVIEW_REQUIRED']), name='order_placement_valid_state'),
            models.CheckConstraint(condition=models.Q(expected_total__gte=0), name='order_expected_total_nonnegative'),
        ]
        indexes = [models.Index(fields=['user','-id'],name='order_owner_history_page'),models.Index(fields=['created_at','id'],name='order_created_report_range')]


class OrderDeliverySnapshot(models.Model):
    """Latest validated native fulfillment view; observation time is not carrier delivery time."""
    placement = models.OneToOneField(OrderPlacement, on_delete=models.PROTECT, related_name='delivery_snapshot')
    revision = models.PositiveIntegerField(default=1)
    digest = models.CharField(max_length=64)
    payload = models.JSONField()
    native_updated_at = models.DateTimeField()
    observed_at = models.DateTimeField()


def default_review_window_days():
    """Freeze the operator review window when receipt is confirmed."""
    return settings.EXPERIENCE['PRODUCT_REVIEW_WINDOW_DAYS']


class OrderReceiptConfirmation(models.Model):
    """Immutable owner statement about physical receipt, independent of payment and native fulfillment."""
    placement = models.OneToOneField(OrderPlacement, on_delete=models.PROTECT, related_name='receipt_confirmation')
    confirmed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    delivery_revision = models.PositiveIntegerField()
    delivery_digest = models.CharField(max_length=64)
    snapshot = models.JSONField()
    confirmed_at = models.DateTimeField(auto_now_add=True)
    review_window_days = models.PositiveIntegerField(default=default_review_window_days)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['confirmed_by','client_reference'],name='order_receipt_owner_reference')]


class DemoShipment(models.Model):
    handover_reference = models.CharField(max_length=255, blank=True, default='')
    evidence_reference = models.UUIDField(null=True, blank=True)
    mode = models.CharField(max_length=8, default='DEMO', choices=[('DEMO','Demo'),('MANUAL','Manual')])
    entitlement = models.ForeignKey('OrderSellerEntitlement', on_delete=models.PROTECT, null=True, blank=True)
    """Provenance-bound operator or store shipment ledger, separate from native fulfillment and buyer receipt."""
    placement = models.ForeignKey(OrderPlacement, on_delete=models.PROTECT, related_name='demo_shipments')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    carrier = models.CharField(max_length=100)
    tracking_number = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=32, default='CREATED')
    revision = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        permissions = [('view_demo_shipments', 'View simulated shipment administration'),
                       ('manage_demo_shipments', 'Create and update simulated shipments'),
                       ('view_manual_shipments', 'View actual operator shipment records'),
                       ('manage_manual_shipments', 'Create and update actual operator shipment records')]
        constraints = [models.CheckConstraint(condition=Q(mode__in=['DEMO','MANUAL']),name='demoshipment_valid_mode'),models.CheckConstraint(condition=(Q(mode='DEMO',evidence_reference__isnull=True,handover_reference='')|(Q(mode='MANUAL') & (Q(evidence_reference__isnull=False)|~Q(handover_reference='')))),name='shipment_mode_evidence'),models.UniqueConstraint(fields=['created_by','client_reference'], name='demo_shipment_create_reference')]


class DemoShipmentEvent(models.Model):
    evidence_reference = models.UUIDField(null=True, blank=True)
    """Append-only operator or demo timeline, committed with shipment revision."""
    shipment = models.ForeignKey(DemoShipment, on_delete=models.PROTECT, related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    revision = models.PositiveIntegerField()
    status = models.CharField(max_length=32)
    location = models.CharField(max_length=200, blank=True)
    message = models.CharField(max_length=1000, blank=True)
    occurred_at = models.DateTimeField()
    recorded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['shipment','client_reference'],name='demo_shipment_event_reference'),
                       models.UniqueConstraint(fields=['shipment','revision'],name='demo_shipment_event_revision')]


class SandboxPayment(models.Model):
    """VNPAY sandbox attempt; never a Saleor transaction or evidence of real settlement."""
    placement = models.ForeignKey(OrderPlacement, on_delete=models.PROTECT, related_name='sandbox_payments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    reference = models.CharField(max_length=32, unique=True)
    merchant_code = models.CharField(max_length=8)
    amount = models.DecimalField(max_digits=12, decimal_places=0)
    payment_url = models.TextField()
    status = models.CharField(max_length=24, default='PENDING')
    response_code = models.CharField(max_length=2, blank=True)
    transaction_status = models.CharField(max_length=2, blank=True)
    transaction_number = models.CharField(max_length=15, blank=True)
    bank_code = models.CharField(max_length=20, blank=True)
    callback_digest = models.CharField(max_length=64, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    callback_at = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['user','client_reference'],name='sandbox_payment_owner_reference'),
                       models.CheckConstraint(condition=models.Q(amount__gt=0),name='sandbox_payment_positive_amount'),
                       models.CheckConstraint(condition=models.Q(status__in=['PENDING','SUCCEEDED','FAILED','REVIEW_REQUIRED']),name='sandbox_payment_valid_status')]


class OrderSellerEntitlement(models.Model):
    delivery_revision = models.PositiveIntegerField(default=0)
    delivery_override = models.JSONField(null=True, blank=True)
    line_snapshot = models.JSONField(null=True, blank=True)
    line_snapshot_updated_at = models.DateTimeField(null=True, blank=True)
    """Immutable checkout-time store mapping proven against the native created order lines."""
    placement = models.ForeignKey(OrderPlacement, on_delete=models.PROTECT, related_name='seller_entitlements')
    store = models.ForeignKey('stores.Store', on_delete=models.PROTECT)
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['placement','store'],name='order_seller_entitlement_unique'),
            models.CheckConstraint(condition=Q(delivery_revision=0,delivery_override__isnull=True)
                | Q(delivery_revision__gt=0,delivery_override__isnull=False), name='order_delivery_revision_valid')]


class OrderCancellationRequest(models.Model):
    """Private cancellation inquiry; completion requires observing native CANCELED, never local approval alone."""
    placement = models.ForeignKey(OrderPlacement, on_delete=models.PROTECT, related_name='cancellation_requests')
    requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    entitlement = models.ForeignKey(OrderSellerEntitlement, on_delete=models.PROTECT, null=True, blank=True)
    requester_kind = models.CharField(max_length=8)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    reason = models.CharField(max_length=32)
    message = models.TextField(blank=True)
    context = models.JSONField()
    status = models.CharField(max_length=32, default='OPEN')
    revision = models.PositiveIntegerField(default=1)
    admin_updates = models.PositiveIntegerField(default=0)
    native_status = models.CharField(max_length=32)
    native_updated_at = models.DateTimeField()
    observed_at = models.DateTimeField()
    attention_reasons = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    closed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        permissions = [('manage_order_cancellations', 'Review private buyer and seller cancellation inquiries')]
        constraints = [models.UniqueConstraint(fields=['requester','client_reference'],name='cancel_requester_reference'),
            models.UniqueConstraint(fields=['placement'],condition=models.Q(requester_kind='CUSTOMER',status__in=['OPEN','IN_REVIEW','AWAITING_NATIVE_CANCELLATION']),name='cancel_one_active_buyer'),
            models.UniqueConstraint(fields=['entitlement'],condition=models.Q(requester_kind='SELLER',status__in=['OPEN','IN_REVIEW','AWAITING_NATIVE_CANCELLATION']),name='cancel_one_active_seller'),
            models.CheckConstraint(condition=(models.Q(requester_kind='CUSTOMER',entitlement__isnull=True)|models.Q(requester_kind='SELLER',entitlement__isnull=False)),name='cancel_request_kind_scope'),
            models.CheckConstraint(condition=(models.Q(status__in=['OPEN','IN_REVIEW','AWAITING_NATIVE_CANCELLATION'],closed_at__isnull=True)|models.Q(status__in=['COMPLETED','REJECTED','WITHDRAWN'],closed_at__isnull=False)),name='cancel_request_status_closed')]
        indexes = [models.Index(fields=['requester','-id'],name='cancel_requester_page'),models.Index(fields=['status','-id'],name='cancel_review_page')]


class OrderCancellationEvent(models.Model):
    """Transactional inquiry audit; private staff notes never enter requester projections."""
    request = models.ForeignKey(OrderCancellationRequest, on_delete=models.PROTECT, related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    status = models.CharField(max_length=32)
    reason = models.CharField(max_length=64)
    source = models.CharField(max_length=16, default='CXTRA_LOCAL')
    message = models.TextField(blank=True)
    internal_note = models.TextField(blank=True)
    revision = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['actor','client_reference'],name='cancel_event_actor_reference'),
                       models.UniqueConstraint(fields=['request','revision'],name='cancel_event_revision')]


class OrderCancellationExecution(models.Model):
    """Permanent per-order write latch; inquiry cleanup must never permit a second native attempt."""
    placement = models.OneToOneField(OrderPlacement, on_delete=models.PROTECT, related_name='cancellation_execution')
    request = models.ForeignKey(OrderCancellationRequest, on_delete=models.SET_NULL, null=True, related_name='executions')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    state = models.CharField(max_length=16, default='SUBMITTING')
    confirmation_source = models.CharField(max_length=16, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        permissions = [('execute_order_cancellations', 'Execute one native cancellation of an eligible unpaid buyer order'),
                       ('execute_held_transfer_cancellations', 'Execute a mutually agreed unpaid native held-transfer order cancellation'),
                       ('execute_seller_order_cancellations', 'Execute an approved seller cancellation of a fully owned unpaid COD order')]
        constraints = [models.UniqueConstraint(fields=['actor','client_reference'],name='cancel_execution_reference'),
            models.CheckConstraint(condition=models.Q(state__in=['SUBMITTING','UNKNOWN','CONFIRMED','REJECTED']),name='cancel_execution_state'),
            models.CheckConstraint(condition=(models.Q(state='CONFIRMED',confirmation_source__in=['SALEOR_RESPONSE','SALEOR_READ'])|
                models.Q(state__in=['SUBMITTING','UNKNOWN','REJECTED'],confirmation_source='')),name='cancel_execution_confirmation')]


class CodCollection(models.Model):
    """Actual admin cash record, distinct from native payment settlement; retained with its order."""
    placement = models.OneToOneField(OrderPlacement, on_delete=models.PROTECT, related_name='cod_collection')
    receipt = models.ForeignKey(OrderReceiptConfirmation, on_delete=models.PROTECT)
    status = models.CharField(max_length=16, default='RECORDED')
    revision = models.PositiveIntegerField(default=1)
    amount = models.DecimalField(max_digits=24, decimal_places=6)
    currency = models.CharField(max_length=3)
    collected_at = models.DateTimeField()
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    evidence_reference = models.UUIDField()
    native_updated_at = models.DateTimeField()
    message = models.TextField()
    voided_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        permissions = [('view_cod_collections', 'View actual COD cash collection records'),
                       ('record_cod_collections', 'Record actual full-order COD cash collection'),
                       ('void_cod_collections', 'Correct an incorrect COD cash entry recorded by another administrator')]
        constraints = [models.CheckConstraint(condition=models.Q(amount__gt=0,revision__gt=0),name='cod_collection_positive'),
            models.CheckConstraint(condition=(models.Q(status='RECORDED',voided_at__isnull=True)|models.Q(status='VOIDED',voided_at__isnull=False)),name='cod_collection_state')]


class CodCollectionEvent(models.Model):
    """Append-only versioned cash record/correction audit; no bank or PSP transaction."""
    collection = models.ForeignKey(CodCollection, on_delete=models.PROTECT, related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    revision = models.PositiveIntegerField()
    status = models.CharField(max_length=16)
    amount = models.DecimalField(max_digits=24, decimal_places=6)
    currency = models.CharField(max_length=3)
    collected_at = models.DateTimeField()
    evidence_reference = models.UUIDField()
    message = models.TextField()
    internal_note = models.TextField(blank=True)
    native_updated_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['actor','client_reference'],name='cod_event_actor_reference'),
            models.UniqueConstraint(fields=['collection','revision'],name='cod_event_revision'),
            models.CheckConstraint(condition=models.Q(status__in=['RECORDED','VOIDED'],amount__gt=0,revision__gt=0),name='cod_event_valid')]


class CodNativePosting(models.Model):
    """Permanent one-attempt latch for posting already-collected COD cash to Saleor."""
    placement = models.OneToOneField(OrderPlacement, on_delete=models.PROTECT, related_name='cod_native_posting')
    collection = models.OneToOneField(CodCollection, on_delete=models.PROTECT, related_name='native_posting')
    collection_revision = models.PositiveIntegerField()
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    correlation_reference = models.UUIDField(unique=True)
    evidence_reference = models.UUIDField()
    internal_note = models.TextField(blank=True)
    state = models.CharField(max_length=16, default='SUBMITTING')
    revision = models.PositiveIntegerField(default=1)
    confirmation_source = models.CharField(max_length=16, blank=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)
    verified_native_updated_at = models.DateTimeField(null=True, blank=True)
    verified_observed_at = models.DateTimeField(null=True, blank=True)
    last_observed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        permissions = [('post_cod_collections_to_saleor', 'Review another administrator cash record and post one native manual payment')]
        constraints = [models.UniqueConstraint(fields=['actor','client_reference'],name='cod_posting_actor_reference'),
            models.CheckConstraint(condition=models.Q(revision__gt=0,collection_revision__gt=0),name='cod_posting_positive_revision'),
            models.CheckConstraint(condition=(models.Q(state__in=['SUBMITTING','UNKNOWN'],confirmation_source='',confirmed_at__isnull=True)|
                models.Q(state='CONFIRMED',confirmation_source__in=['SALEOR_RESPONSE','SALEOR_READ'],confirmed_at__isnull=False)),name='cod_posting_confirmation'),
            models.CheckConstraint(condition=(models.Q(verified_native_updated_at__isnull=True,verified_observed_at__isnull=True)|
                models.Q(state='CONFIRMED',verified_native_updated_at__isnull=False,verified_observed_at__isnull=False)),name='cod_posting_proof_pair')]


class CodNativePostingEvent(models.Model):
    """State transitions only; source proof and transaction capabilities never enter owner metadata."""
    posting = models.ForeignKey(CodNativePosting, on_delete=models.PROTECT, related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    revision = models.PositiveIntegerField()
    state = models.CharField(max_length=16)
    source = models.CharField(max_length=16)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['posting','revision'],name='cod_posting_event_revision'),
            models.CheckConstraint(condition=models.Q(revision__gt=0,state__in=['SUBMITTING','UNKNOWN','CONFIRMED'],source__in=['CXTRA_LOCAL','SALEOR_RESPONSE','SALEOR_READ']),name='cod_posting_event_valid')]


class SellerOrderWork(models.Model):
    shipping_fee = models.DecimalField(max_digits=24, decimal_places=6, null=True, blank=True)
    shipping_currency = models.CharField(max_length=3, blank=True)
    mode = models.CharField(max_length=8, default='DEMO', choices=[('DEMO','Demo'),('MANUAL','Manual')])
    """Provenance-bound store preparation, independent of native fulfillment and financial state."""
    entitlement = models.OneToOneField(OrderSellerEntitlement, on_delete=models.PROTECT, related_name='seller_work')
    status = models.CharField(max_length=24, default='NEW')
    revision = models.PositiveIntegerField(default=1)
    snapshot_revision = models.PositiveIntegerField(default=1)
    snapshot_digest = models.CharField(max_length=64)
    snapshot = models.JSONField()
    observed_at = models.DateTimeField()
    shipment = models.OneToOneField(DemoShipment, on_delete=models.PROTECT, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=Q(mode__in=['DEMO','MANUAL']),name='sellerorderwork_valid_mode'),models.CheckConstraint(condition=models.Q(status__in=['NEW','ACCEPTED','PACKING','READY_FOR_HANDOVER','HANDED_OVER']),name='seller_work_status')]


class SellerOrderWorkEvent(models.Model):
    """Append-only seller audit; buyer projection omits actor, internal notes and private slice snapshots."""
    work = models.ForeignKey(SellerOrderWork, on_delete=models.PROTECT, related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    revision = models.PositiveIntegerField()
    snapshot_revision = models.PositiveIntegerField()
    snapshot = models.JSONField()
    status = models.CharField(max_length=24)
    message = models.TextField(blank=True)
    internal_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['actor','client_reference'],name='seller_work_event_reference'),
                       models.UniqueConstraint(fields=['work','revision'],name='seller_work_event_revision')]


class CancellationConsent(models.Model):
    """One immutable participant decision on a particular cancellation inquiry."""
    request = models.ForeignKey(OrderCancellationRequest, on_delete=models.CASCADE, related_name='consents')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    accepted = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['request', 'actor'], name='cancel_consent_party'),
                       models.UniqueConstraint(fields=['actor', 'client_reference'], name='cancel_consent_nonce')]


class OrderComplaint(models.Model):
    """Private case between the buyer, one historically bound seller and authorized support."""
    entitlement = models.ForeignKey(OrderSellerEntitlement, on_delete=models.PROTECT, related_name='complaints')
    opened_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    status = models.CharField(max_length=16, default='OPEN')
    revision = models.PositiveIntegerField(default=1)
    category = models.CharField(max_length=24)
    details = models.TextField()
    resolution = models.TextField(blank=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        permissions = [('manage_order_complaints', 'Read and resolve private order complaints')]
        constraints = [models.UniqueConstraint(fields=['entitlement', 'opened_by'], condition=Q(status='OPEN'), name='complaint_one_open_party'),
                       models.CheckConstraint(condition=Q(status='OPEN',closed_at__isnull=True)|Q(status__in=['RESOLVED','WITHDRAWN'],closed_at__isnull=False), name='complaint_status_closed')]


class OrderFunds(models.Model):
    """Manual custody ledger. No PSP authorization, bank transfer or native paid mutation."""
    placement = models.ForeignKey(OrderPlacement, on_delete=models.PROTECT, related_name='held_fund_allocations')
    allocation = models.OneToOneField('OrderShopAllocation',on_delete=models.PROTECT,null=True,related_name='held_funds')
    status = models.CharField(max_length=24, default='AWAITING_PAYMENT')
    revision = models.PositiveIntegerField(default=1)
    amount = models.DecimalField(max_digits=24, decimal_places=6)
    currency = models.CharField(max_length=3)
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True)
    buyer_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        permissions = [('manage_held_order_funds', 'Record verified platform-held transfers and authorized dispositions')]
        constraints = [models.UniqueConstraint(fields=['placement'],condition=Q(allocation__isnull=True),name='order_funds_legacy_unique'),
            models.CheckConstraint(condition=Q(status__in=['AWAITING_PAYMENT','HELD','RELEASE_READY','REFUND_READY','PAID_OUT','REFUNDED'],amount__gt=0,revision__gt=0),name='order_funds_valid')]


class SellerObligationConfirmation(models.Model):
    """Immutable seller assertion of completed obligations; not carrier verification."""
    funds = models.ForeignKey(OrderFunds, on_delete=models.PROTECT, related_name='seller_confirmations')
    entitlement = models.OneToOneField(OrderSellerEntitlement, on_delete=models.PROTECT)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)


class OrderGovernanceEvent(models.Model):
    """Atomic, ordered audit and retry keys; evidence is available only to authorized staff."""
    placement = models.ForeignKey(OrderPlacement, on_delete=models.PROTECT, related_name='governance_events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    complaint = models.ForeignKey(OrderComplaint, on_delete=models.PROTECT, null=True)
    funds = models.ForeignKey(OrderFunds,on_delete=models.PROTECT,null=True,related_name='audit_events')
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    kind = models.CharField(max_length=40)
    evidence_reference = models.UUIDField(null=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['actor', 'client_reference'],name='governance_event_nonce')]


class StoreDeliveryOption(models.Model):
    """Seller-published arrangements; external carrier fees are never native checkout charges."""
    store=models.ForeignKey('stores.Store',on_delete=models.CASCADE,related_name='delivery_options')
    code=models.SlugField(max_length=64)
    name=models.CharField(max_length=150)
    carrier_code=models.CharField(max_length=30)
    fee_payer=models.CharField(max_length=20,default='RECIPIENT')
    instructions=models.CharField(max_length=2000)
    active=models.BooleanField(default=True)
    revision=models.PositiveIntegerField(default=1)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        constraints=[models.UniqueConstraint(fields=['store','code'],name='store_delivery_code'),
                     models.CheckConstraint(condition=Q(fee_payer__in=['RECIPIENT','SELLER']),name='store_delivery_payer')]


class CheckoutSellerDelivery(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    store=models.ForeignKey('stores.Store',on_delete=models.CASCADE)
    option=models.ForeignKey(StoreDeliveryOption,on_delete=models.PROTECT)
    checkout_id=models.CharField(max_length=255)
    cart_digest=models.CharField(max_length=64)
    option_revision=models.PositiveIntegerField()
    snapshot=models.JSONField()

    class Meta:
        constraints=[models.UniqueConstraint(fields=['user','store','checkout_id'],name='checkout_seller_delivery_unique')]


class OrderCarrierChange(models.Model):
    """One immutable proposal and one final decision; original checkout terms stay intact."""
    entitlement = models.ForeignKey(OrderSellerEntitlement, on_delete=models.PROTECT, related_name='carrier_changes')
    proposed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    option = models.ForeignKey(StoreDeliveryOption, on_delete=models.PROTECT)
    option_revision = models.PositiveIntegerField()
    base_revision = models.PositiveIntegerField()
    applied_revision = models.PositiveIntegerField(null=True)
    previous_arrangement = models.JSONField()
    proposed_arrangement = models.JSONField()
    reason = models.TextField()
    status = models.CharField(max_length=12, default='PENDING')
    revision = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    decided_at = models.DateTimeField(null=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['entitlement'], condition=Q(status='PENDING'), name='carrier_change_one_pending'),
            models.CheckConstraint(condition=Q(status='PENDING', revision=1, decided_at__isnull=True, applied_revision__isnull=True)
                | Q(status='ACCEPTED', revision=2, decided_at__isnull=False, applied_revision__isnull=False, applied_revision=models.F('base_revision')+1)
                | Q(status__in=['DECLINED','WITHDRAWN'], revision=2, decided_at__isnull=False, applied_revision__isnull=True), name='carrier_change_result_valid'),
        ]
        indexes = [models.Index(fields=['entitlement','-id'], name='carrier_change_history')]


class OrderCarrierChangeEvent(models.Model):
    """Append-only participant action and retry receipt, without copied customer contacts."""
    change = models.ForeignKey(OrderCarrierChange, on_delete=models.PROTECT, related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    status = models.CharField(max_length=12)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['actor','client_reference'], name='carrier_change_actor_reference'),
            models.UniqueConstraint(fields=['change','status'], name='carrier_change_event_status'),
            models.CheckConstraint(condition=Q(status__in=['PENDING','ACCEPTED','DECLINED','WITHDRAWN']), name='carrier_change_event_valid'),
        ]


class FuzcakeDelivery(models.Model):
    """Fictional platform-courier booking; no external carrier or payment authority."""
    entitlement = models.ForeignKey(OrderSellerEntitlement,on_delete=models.PROTECT,related_name='fuzcake_deliveries')
    requested_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    delivery_revision = models.PositiveIntegerField()
    arrangement = models.JSONField()
    pickup_address = models.JSONField()
    destination = models.JSONField()
    tracking_number = models.CharField(max_length=64,unique=True)
    fee = models.DecimalField(max_digits=18,decimal_places=0)
    currency = models.CharField(max_length=3,default='VND')
    fee_finalized = models.BooleanField(default=False)
    tariff = models.JSONField()
    status = models.CharField(max_length=24,default='REQUESTED')
    revision = models.PositiveIntegerField(default=1)
    shipment = models.OneToOneField(DemoShipment,on_delete=models.PROTECT,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        permissions = [('view_fuzcake_delivery','View fuzcake courier bookings and private delivery contacts'),
                       ('manage_fuzcake_delivery','Manage fuzcake courier fees and shipment observations')]
        constraints = [
            models.CheckConstraint(condition=Q(fee__gte=0,currency='VND',revision__gte=1),name='fuz_delivery_amount_valid'),
            models.CheckConstraint(condition=Q(status__in=['REQUESTED','PICKED_UP','IN_TRANSIT','OUT_FOR_DELIVERY','EXCEPTION','DELIVERED','RETURNED','CANCELED']),name='fuz_delivery_status_valid'),
            models.CheckConstraint(condition=Q(shipment__isnull=True,fee_finalized=False,status__in=['REQUESTED','CANCELED'])
                | Q(shipment__isnull=False,fee_finalized=True)&~Q(status='REQUESTED'),name='fuz_delivery_handover_valid'),
            models.UniqueConstraint(fields=['entitlement'],condition=~Q(status__in=['CANCELED','RETURNED','DELIVERED']),name='fuz_delivery_one_active'),
        ]
        indexes = [models.Index(fields=['status','-id'],name='fuz_delivery_queue')]


class FuzcakeDeliveryEvent(models.Model):
    """Atomic courier audit/retry receipt; contacts are never copied to the timeline."""
    delivery = models.ForeignKey(FuzcakeDelivery,on_delete=models.PROTECT,related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    revision = models.PositiveIntegerField()
    status = models.CharField(max_length=24)
    kind = models.CharField(max_length=24)
    fee = models.DecimalField(max_digits=18,decimal_places=0)
    fee_finalized = models.BooleanField()
    location = models.CharField(max_length=200,blank=True)
    message = models.CharField(max_length=1000,blank=True)
    occurred_at = models.DateTimeField()
    recorded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['actor','client_reference'],name='fuz_delivery_actor_nonce'),
                       models.UniqueConstraint(fields=['delivery','revision'],name='fuz_delivery_event_revision'),
                       models.CheckConstraint(condition=Q(revision__gte=1,fee__gte=0,
                           status__in=['REQUESTED','PICKED_UP','IN_TRANSIT','OUT_FOR_DELIVERY','EXCEPTION','DELIVERED','RETURNED','CANCELED'],
                           kind__in=['REQUESTED','CANCELED','DELIVERY_CHANGED','OBSERVATION','CORRECTION']),name='fuz_delivery_event_valid')]


class WalletOrderPayment(models.Model):
    """Order-bound fuzcake credit reservation, never a bank or native charge."""
    placement = models.ForeignKey(OrderPlacement,on_delete=models.PROTECT,related_name='wallet_payments')
    allocation = models.OneToOneField('OrderShopAllocation',on_delete=models.PROTECT,null=True,related_name='wallet_payment')
    buyer_wallet = models.ForeignKey('fuzcake.Wallet',on_delete=models.PROTECT,related_name='order_payments')
    seller_wallet = models.ForeignKey('fuzcake.Wallet',on_delete=models.PROTECT,related_name='order_receipts')
    store = models.ForeignKey('stores.Store',on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=18,decimal_places=0)
    currency = models.CharField(max_length=3,default='VND')
    terms = models.JSONField()
    release_days = models.PositiveSmallIntegerField()
    status = models.CharField(max_length=12,default='RESERVED')
    release_review_required = models.BooleanField(default=False)
    revision = models.PositiveIntegerField(default=1)
    debit_entry = models.OneToOneField('fuzcake.WalletEntry',null=True,on_delete=models.PROTECT,related_name='order_debit')
    credit_entry = models.OneToOneField('fuzcake.WalletEntry',null=True,on_delete=models.PROTECT,related_name='order_credit')
    completed_at = models.DateTimeField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        permissions = [('view_wallet_payments','View fuzcake credit payment records'),
                       ('manage_wallet_payments','Settle or refund eligible fuzcake credit orders')]
        constraints = [models.UniqueConstraint(fields=['placement','store'],name='wallet_order_store_unique'),
            models.CheckConstraint(condition=models.Q(amount__gt=0,currency='VND',revision__gte=1,release_days__gte=1,release_days__lte=30)&~models.Q(buyer_wallet=models.F('seller_wallet')),name='wallet_order_amount_valid'),
            models.CheckConstraint(condition=(models.Q(status__in=['RESERVED','HELD'],debit_entry__isnull=True,credit_entry__isnull=True,completed_at__isnull=True)
                |models.Q(status__in=['VOIDED','REFUNDED'],debit_entry__isnull=True,credit_entry__isnull=True,completed_at__isnull=False)
                |models.Q(status='RELEASED',debit_entry__isnull=False,credit_entry__isnull=False,completed_at__isnull=False)),name='wallet_order_result_valid')]
        indexes = [models.Index(fields=['status','id'],name='wallet_order_settlement_queue')]


class WalletPaymentEvent(models.Model):
    """Atomic disposition/retry receipt; system actions have no invented actor."""
    payment = models.ForeignKey(WalletOrderPayment,on_delete=models.PROTECT,related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL,null=True,on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    revision = models.PositiveIntegerField()
    status = models.CharField(max_length=12)
    kind = models.CharField(max_length=24)
    buyer_balance = models.DecimalField(max_digits=18,decimal_places=0)
    buyer_held = models.DecimalField(max_digits=18,decimal_places=0)
    seller_balance = models.DecimalField(max_digits=18,decimal_places=0,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['actor','client_reference'],name='wallet_payment_actor_nonce'),
            models.UniqueConstraint(fields=['payment','revision'],name='wallet_payment_event_revision'),
            models.CheckConstraint(condition=models.Q(revision__gte=1,buyer_balance__gte=0,buyer_held__gte=0,buyer_held__lte=models.F('buyer_balance'),
                status__in=['RESERVED','HELD','VOIDED','REFUNDED','RELEASED'],kind__in=['RESERVED','CREATED','VOIDED','BUYER_RELEASE','ADMIN_RELEASE','AUTO_RELEASE','REFUNDED','BUYER_RECEIPT','DISPUTE_OPENED']),name='wallet_payment_event_valid')]


class WalletSettlementCursor(models.Model):
    """Round-robin scan checkpoint; blocked early orders cannot starve later ones."""
    id = models.PositiveSmallIntegerField(primary_key=True,default=1,editable=False)
    last_id = models.PositiveBigIntegerField(default=0)
    end_id = models.PositiveBigIntegerField(default=0)
    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(id=1),name='wallet_settlement_cursor_single')]


class WalletPaymentTermsVersion(models.Model):
    """First-use freeze of an operator-configured wallet policy, never overwritten."""
    version = models.CharField(max_length=64,primary_key=True)
    digest = models.CharField(max_length=64)
    terms = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)


class OrderShopAllocation(models.Model):
    """Immutable accepted native-price share; not an independent native order or charge."""
    placement = models.ForeignKey(OrderPlacement,on_delete=models.PROTECT,related_name='shop_allocations')
    store = models.ForeignKey('stores.Store',on_delete=models.PROTECT)
    seller = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    store_name = models.CharField(max_length=150)
    amount = models.DecimalField(max_digits=24,decimal_places=6)
    currency = models.CharField(max_length=3)
    snapshot = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['placement','store'],name='order_shop_allocation_unique'),
            models.CheckConstraint(condition=Q(amount__gte=0),name='order_shop_amount_nonnegative')]


class OrderShopReceipt(models.Model):
    """An explicit buyer assertion for one historical seller slice, never all shops."""
    entitlement = models.OneToOneField(OrderSellerEntitlement,on_delete=models.PROTECT,related_name='buyer_receipt')
    confirmed_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    shipment = models.ForeignKey(DemoShipment,on_delete=models.PROTECT)
    shipment_revision = models.PositiveIntegerField()
    confirmed_at = models.DateTimeField(auto_now_add=True)
    review_window_days = models.PositiveIntegerField(default=default_review_window_days)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['confirmed_by','client_reference'],name='shop_receipt_actor_nonce'),
            models.CheckConstraint(condition=Q(shipment_revision__gte=1),name='shop_receipt_revision_positive')]


class MultiShopTermsVersion(models.Model):
    """Freeze first-used allocation terms; changing a version in place is forbidden."""
    version = models.CharField(max_length=64,primary_key=True)
    digest = models.CharField(max_length=64)
    terms = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
