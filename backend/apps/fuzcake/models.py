# SPDX-License-Identifier: AGPL-3.0-only
"""Identifiable fictional accounts and a separate test-credit ledger."""
import uuid
from django.conf import settings
from django.db import models


class Persona(models.Model):
    """Stable seed identity; existence never grants consent or a business permission."""
    index = models.PositiveIntegerField(unique=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)


class Wallet(models.Model):
    """Fuzcake-only VND test credits, never bank funds or production balances."""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    balance = models.DecimalField(max_digits=18, decimal_places=0, default=0)
    held_balance = models.DecimalField(max_digits=18, decimal_places=0, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(balance__gte=0), name='fuzcake_wallet_nonnegative'),
            models.CheckConstraint(condition=models.Q(held_balance__gte=0, held_balance__lte=models.F('balance')), name='fuzcake_wallet_held_bounds'),
        ]


class WalletEntry(models.Model):
    """Immutable test-credit entry; top-ups and order transfers keep separate bindings."""
    wallet = models.ForeignKey(Wallet, on_delete=models.PROTECT, related_name='entries')
    reference = models.CharField(max_length=120)
    amount = models.DecimalField(max_digits=18, decimal_places=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['wallet','reference'], name='fuzcake_wallet_reference')]


class WalletTopup(models.Model):
    """Prepared, owner-bound simulated top-up with an atomic ledger receipt."""
    wallet = models.ForeignKey(Wallet, on_delete=models.PROTECT, related_name='topups')
    client_reference = models.UUIDField()
    amount = models.DecimalField(max_digits=18, decimal_places=0)
    source = models.JSONField()
    state = models.CharField(max_length=12, default='DRAFT')
    entry = models.OneToOneField(WalletEntry, null=True, on_delete=models.PROTECT, related_name='topup')
    balance_after = models.DecimalField(max_digits=18, decimal_places=0, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['wallet', 'client_reference'], name='fuzcake_topup_reference'),
            models.UniqueConstraint(fields=['wallet'], condition=models.Q(state='DRAFT'), name='fuzcake_topup_one_draft'),
            models.CheckConstraint(condition=models.Q(amount__gt=0), name='fuzcake_topup_positive'),
            models.CheckConstraint(condition=(
                models.Q(state='COMPLETED', entry__isnull=False, balance_after__isnull=False, balance_after__gte=0, completed_at__isnull=False)
                | models.Q(state__in=['DRAFT', 'CANCELLED'], entry__isnull=True, balance_after__isnull=True, completed_at__isnull=True)
            ), name='fuzcake_topup_result_state'),
        ]


class CommunityPost(models.Model):
    """Public buying request; private legacy seller proposals are never copied here."""
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    client_reference = models.UUIDField(default=uuid.uuid4)
    title = models.CharField(max_length=180)
    body = models.TextField()
    status = models.CharField(max_length=12, default='OPEN')
    revision = models.PositiveIntegerField(default=1)
    hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(status__in=['OPEN','CLOSED']),name='community_post_status'), models.UniqueConstraint(fields=['author','client_reference'],name='community_post_nonce')]


class PostVersion(models.Model):
    post = models.ForeignKey(CommunityPost,on_delete=models.CASCADE,related_name='versions')
    revision = models.PositiveIntegerField()
    title = models.CharField(max_length=180)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['post','revision'],name='community_post_version')]


class CommunityComment(models.Model):
    post = models.ForeignKey(CommunityPost,on_delete=models.PROTECT,related_name='comments')
    author = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    parent = models.ForeignKey('self',null=True,blank=True,on_delete=models.PROTECT,related_name='replies')
    client_reference = models.UUIDField(default=uuid.uuid4)
    body = models.TextField()
    revision = models.PositiveIntegerField(default=1)
    hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        constraints = [models.UniqueConstraint(fields=['author','client_reference'],name='community_comment_nonce')]


class CommentVersion(models.Model):
    comment = models.ForeignKey(CommunityComment,on_delete=models.CASCADE,related_name='versions')
    revision = models.PositiveIntegerField()
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['comment','revision'],name='community_comment_version')]


class ProductReview(models.Model):
    """Immutable rating of one product in one receipt-confirmed purchase."""
    placement = models.ForeignKey('commerce.OrderPlacement',on_delete=models.PROTECT)
    receipt = models.ForeignKey('commerce.OrderReceiptConfirmation',on_delete=models.PROTECT,null=True)
    shop_receipt = models.ForeignKey('commerce.OrderShopReceipt',on_delete=models.PROTECT,null=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    product_id = models.CharField(max_length=255)
    entitlement = models.ForeignKey('commerce.OrderSellerEntitlement',null=True,on_delete=models.PROTECT)
    revision = models.PositiveIntegerField(default=1)
    updated_at = models.DateTimeField(null=True,auto_now=True)
    client_reference = models.UUIDField()
    stars = models.PositiveSmallIntegerField()
    body = models.TextField(blank=True)
    hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        permissions = [('view_product_reviews','View product review moderation queues and audit'),
                       ('moderate_product_reviews','Hide or restore product reviews and seller responses')]
        constraints = [models.CheckConstraint(condition=(models.Q(receipt__isnull=False,shop_receipt__isnull=True)|models.Q(receipt__isnull=True,shop_receipt__isnull=False)),name='product_review_receipt_source'),
            models.CheckConstraint(condition=models.Q(revision__gte=1),name='product_review_revision_valid'),
            models.UniqueConstraint(fields=['placement','product_id'],name='purchase_product_review_once'),
            models.UniqueConstraint(fields=['author','client_reference'],name='purchase_product_review_nonce'),
            models.CheckConstraint(condition=models.Q(stars__gte=1,stars__lte=5),name='purchase_product_stars')]


class CatalogImport(models.Model):
    """One source record and a journal of its confirmed native import steps."""
    source_id = models.PositiveIntegerField(unique=True)
    product = models.OneToOneField('catalog.ManagedProduct', on_delete=models.PROTECT)
    source_digest = models.CharField(max_length=64)
    inventory_plan = models.JSONField(default=dict)
    attributes = models.JSONField(default=dict)
    completed = models.JSONField(default=list)
    pending_step = models.CharField(max_length=20, blank=True)
    pending_values = models.JSONField(default=dict)
    ready = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class GradingFixture(models.Model):
    """Provenance binding, never a provider endorsement or permission grant."""
    key = models.SlugField(max_length=64, unique=True)
    package = models.OneToOneField('grading.ServicePackage', on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)


class AuctionFixture(models.Model):
    """Five operator-created fictional examples; bids and consent remain separate."""
    slot = models.PositiveSmallIntegerField(unique=True)
    auction = models.OneToOneField('auctions.MarketplaceAuction', on_delete=models.PROTECT, related_name='fuzcake_fixture')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(slot__gte=1, slot__lte=5), name='fuzcake_auction_slot')]


class ProductReviewReply(models.Model):
    """One immutable seller response, moderated independently of the purchase rating."""
    review = models.OneToOneField(ProductReview,on_delete=models.PROTECT,related_name='seller_reply')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    body = models.TextField()
    hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)


class ProductReviewEvent(models.Model):
    """Revision and retry audit without copying buyer content or order contacts."""
    review = models.ForeignKey(ProductReview,on_delete=models.PROTECT,related_name='events')
    actor = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    client_reference = models.UUIDField()
    digest = models.CharField(max_length=64)
    revision = models.PositiveIntegerField()
    kind = models.CharField(max_length=24)
    reason = models.CharField(max_length=24,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['actor','client_reference'],name='product_review_actor_nonce'),
            models.UniqueConstraint(fields=['review','revision'],name='product_review_event_revision'),
            models.CheckConstraint(condition=models.Q(revision__gte=1,kind__in=['CREATED','REPLIED','REVIEW_HIDDEN','REVIEW_RESTORED','REPLY_HIDDEN','REPLY_RESTORED']),name='product_review_event_valid')]
