from apps.conversations.direct_schema import DirectMessagingQuery, DirectMessagingMutation
from apps.commerce.admin_order_schema import AdminOrderQuery, AdminOrderMutation
from apps.commerce.seller_delivery_schema import SellerDeliveryQuery,SellerDeliveryMutation
from apps.notifications.schema import NotificationQuery, NotificationMutation
from apps.auctions.marketplace_schema import MarketplaceAuctionQuery, MarketplaceAuctionMutation
from apps.commerce.governance_schema import GovernanceQuery, GovernanceMutation
# SPDX-License-Identifier: AGPL-3.0-only
import logging
import graphene
from django.conf import settings
from graphene_django.views import GraphQLView
from graphql import GraphQLError
from .errors import ErrorCode, MESSAGES, DomainError
from apps.grading.listing_schema import GradingListingQuery, GradingListingMutation
from apps.warehouse.schema import WarehouseQuery, WarehouseMutation
from .manual_schema import ManualOperationsQuery, ManualOperationsMutation
from apps.auctions.withdrawal_schema import WithdrawalQuery, WithdrawalMutation
from apps.auctions.simulation_schema import AuctionSimulationQuery, AuctionSimulationMutation
from apps.auctions.preview_schema import AuctionPreviewQuery, AuctionPreviewMutation
from apps.auctions.schema import AuctionPlanQuery, AuctionPlanMutation
from apps.accounts.schema import AccountQuery, AccountMutation
from apps.accounts.identity_schema import IdentityQuery, IdentityMutation
from apps.accounts.phone_demo_schema import PhoneDemoQuery, PhoneDemoMutation
from apps.accounts.address_schema import AddressQuery, AddressMutation
from apps.stores.schema import SellerQuery, SellerMutation
from apps.catalog.schema import CatalogQuery, CategoryQuery
from apps.catalog.favorites import FavoriteQuery, FavoriteMutation
from apps.commerce.schema import CartQuery, CartMutation
from apps.grading.return_schema import GradingReturnQuery, GradingReturnMutation
from apps.grading.result_schema import GradingResultQuery, GradingResultMutation
from apps.grading.case_schema import GradingCaseQuery, GradingCaseMutation
from apps.grading.progress_schema import GradingProgressQuery
from apps.grading.journey_schema import GradeSubmitQuery, GradeSubmitMutation
from apps.grading.return_batch_schema import ReturnBatchQuery, ReturnBatchMutation
from apps.grading.batch_schema import BatchQuery, BatchMutation
from apps.grading.receipt_schema import ReceiptQuery, ReceiptMutation
from apps.grading.submission_schema import SubmissionQuery, SubmissionMutation
from apps.grading.schema import GradingGuideQuery, GradingGuideMutation
from apps.reporting.schema import ReportingQuery
from apps.commerce.seller_order_schema import SellerOrderQuery, SellerOrderMutation
from apps.commerce.cancellation_schema import CancellationQuery, CancellationMutation
from apps.commerce.cod_schema import CodQuery, CodMutation
from apps.commerce.cod_posting_schema import CodPostingQuery, CodPostingMutation
from apps.commerce.payment_overview_schema import PaymentOverviewQuery, PaymentOverviewMutation
from apps.commerce.order_schema import OrderQuery, OrderMutation
from apps.commerce.sandbox_schema import SandboxQuery, SandboxMutation
from apps.commerce.demo_shipping_schema import DemoShippingQuery, DemoShippingMutation
from apps.commerce.delivery_schema import DeliveryQuery, DeliveryMutation
from apps.commerce.checkout_schema import CheckoutQuery, CheckoutMutation
from apps.buying_requests.schema import BuyingRequestQuery, BuyingRequestMutation
from apps.activity.schema import ActivityQuery
from apps.conversations.blocking_schema import CommentBlockingQuery, CommentBlockingMutation
from apps.conversations.schema import CommentQuery, CommentMutation
from apps.moderation.schema import ReportQuery, ReportMutation
from apps.accounts.administration import AccountAdministrationQuery, AccountAdministrationMutation
from apps.catalog.highlights import FeaturedQuery
from apps.stores.browsing import StoreQuery, StoreMutation, StoreCatalogQuery
from apps.commerce.wallet_payment_schema import WalletPaymentQuery, WalletPaymentMutation
from apps.catalog.product_review_schema import ProductReviewQuery, ProductReviewMutation
from apps.catalog.review_schema import SellerReviewQuery, SellerReviewMutation
from apps.catalog.management_schema import ManagementQuery, ManagementMutation

logger = logging.getLogger(__name__)
class LengthPolicy(graphene.ObjectType):
    min_length = graphene.Int(required=True)
    max_length = graphene.Int(required=True)
class RegistrationPolicy(graphene.ObjectType):
    email_required = graphene.Boolean(required=True)
    email_enabled = graphene.Boolean(required=True)
    phone_enabled = graphene.Boolean(required=True)
    phone_required = graphene.Boolean(required=True)
    email_verification_required = graphene.Boolean(required=True)
    phone_verification_required = graphene.Boolean(required=True)

    @staticmethod
    def resolve_email_required(root, info):
        return settings.FUZCAKE_ENABLED or settings.POLICY['accounts']['registration']['email_verification_required']


class SocialLoginPolicy(graphene.ObjectType):
    """Provider availability for clients; OAuth credentials remain server-only."""
    google = graphene.Boolean(required=True)
    facebook = graphene.Boolean(required=True)


class CatalogBrowsingPolicy(graphene.ObjectType):
    """Public read bounds only; no channel, credential or permission selectors."""
    default_page_size = graphene.Int(required=True)
    max_page_size = graphene.Int(required=True)
    search_max_length = graphene.Int(required=True)
    price_digits = graphene.Int(required=True)
    price_decimals = graphene.Int(required=True)

    @staticmethod
    def resolve_price_digits(root, info):return settings.CATALOG_SEARCH_PRICE_DIGITS

    @staticmethod
    def resolve_price_decimals(root, info):return settings.CATALOG_SEARCH_PRICE_DECIMALS
class CartPolicy(graphene.ObjectType):
    """Safe client guidance; server still enforces every cart mutation."""

    max_lines = graphene.Int(required=True)
    max_quantity_per_line = graphene.Int(required=True)


class CheckoutPreparationPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    email_max_length = graphene.Int(required=True)
    name_max_length = graphene.Int(required=True)
    max_delivery_options = graphene.Int(required=True)


class ProductManagementPolicy(graphene.ObjectType):
    """Read-only client guidance; permission and ownership are always checked again."""
    name_max_length = graphene.Int(required=True)
    description_max_length = graphene.Int(required=True)
    max_tags = graphene.Int(required=True)
    tag_max_length = graphene.Int(required=True)
    max_images = graphene.Int(required=True)
    image_max_bytes = graphene.Int(required=True)
    default_kind = graphene.String(required=True)
    default_condition = graphene.String(required=True)
    default_language = graphene.String(required=True)
    kinds = graphene.List(graphene.NonNull(graphene.String),required=True)
    conditions = graphene.List(graphene.NonNull(graphene.String),required=True)
    languages = graphene.List(graphene.NonNull(graphene.String),required=True)


class ProductCommentPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    moderation_required = graphene.Boolean(required=True)
    body_max_length = graphene.Int(required=True)
    posts_per_window = graphene.Int(required=True)
    window_seconds = graphene.Int(required=True)


class ReportingPolicy(graphene.ObjectType):
    proposal_reports_enabled=graphene.Boolean(required=True)
    certificate_reports_enabled=graphene.Boolean(required=True)
    enabled = graphene.Boolean(required=True)
    details_max_length = graphene.Int(required=True)
    reports_per_window = graphene.Int(required=True)
    window_seconds = graphene.Int(required=True)
    retention_days = graphene.Int(required=True)


class SellerOnboardingPolicy(graphene.ObjectType):
    retention_days = graphene.Int(required=True)
    reviews_per_window = graphene.Int(required=True)
    window_seconds = graphene.Int(required=True)


class StoreStatusPolicy(graphene.ObjectType):
    updates_enabled = graphene.Boolean(required=True)
    retention_days = graphene.Int(required=True)
    updates_per_window = graphene.Int(required=True)
    window_seconds = graphene.Int(required=True)


class StoreLogoPolicy(graphene.ObjectType):
    uploads_enabled = graphene.Boolean(required=True)
    input_max_bytes = graphene.Int(required=True)
    max_pixels = graphene.Int(required=True)
    max_side = graphene.Int(required=True)
    max_bytes = graphene.Int(required=True)
    alt_max_length = graphene.Int(required=True)


class BuyingRequestPolicy(graphene.ObjectType):
    moderation_enabled = graphene.Boolean(required=True)
    moderation_retention_days = graphene.Int(required=True)
    enabled = graphene.Boolean(required=True)
    title_max_length = graphene.Int(required=True)
    body_max_length = graphene.Int(required=True)
    max_open_posts = graphene.Int(required=True)
    posts_per_window = graphene.Int(required=True)
    window_seconds = graphene.Int(required=True)
    page_size = graphene.Int(required=True)


class GradingGuidePolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    text_max_length = graphene.Int(required=True)
    page_size = graphene.Int(required=True)
    max_compare = graphene.Int(required=True)
    max_cards = graphene.Int(required=True)
    max_validity_days = graphene.Int(required=True)
    currencies = graphene.List(graphene.NonNull(graphene.String), required=True)


class GradingSubmissionPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    terms_version = graphene.String(required=True)
    intake_instructions = graphene.String(required=True)
    responsibility_notice = graphene.String(required=True)
    max_cards = graphene.Int(required=True)
    max_open_submissions = graphene.Int(required=True)
    submissions_per_window = graphene.Int(required=True)
    window_seconds = graphene.Int(required=True)
    page_size = graphene.Int(required=True)
    message_max_length = graphene.Int(required=True)


class GradingReceiptPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    max_cards = graphene.Int(required=True)
    max_images = graphene.Int(required=True)
    max_versions = graphene.Int(required=True)
    text_max_length = graphene.Int(required=True)
    receipt_lookback_days = graphene.Int(required=True)
    image_input_max_bytes = graphene.Int(required=True)
    image_max_pixels = graphene.Int(required=True)
    image_max_side = graphene.Int(required=True)
    image_max_bytes = graphene.Int(required=True)
    submission_max_bytes = graphene.Int(required=True)


class GradingReturnBatchPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    page_size = graphene.Int(required=True)
    max_events = graphene.Int(required=True)
    closed_retention_days = graphene.Int(required=True)
    message_max_length = graphene.Int(required=True)


class GradingBatchPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    minimum_cards=graphene.Int(required=True)
    max_cards=graphene.Int(required=True)
    max_submissions=graphene.Int(required=True)
    page_size=graphene.Int(required=True)
    text_max_length=graphene.Int(required=True)
    lookback_days=graphene.Int(required=True)
    max_proofs=graphene.Int(required=True)
    proof_total_max_bytes=graphene.Int(required=True)
    image_input_max_bytes=graphene.Int(required=True)
    image_max_pixels=graphene.Int(required=True)
    image_max_side=graphene.Int(required=True)
    image_max_bytes=graphene.Int(required=True)


class GradingCasePolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    details_max_length=graphene.Int(required=True)
    message_max_length=graphene.Int(required=True)
    page_size=graphene.Int(required=True)
    max_open_cases=graphene.Int(required=True)
    cases_per_window=graphene.Int(required=True)
    messages_per_window=graphene.Int(required=True)
    max_updates=graphene.Int(required=True)
    window_seconds=graphene.Int(required=True)
    closed_retention_days=graphene.Int(required=True)
    max_followup_days=graphene.Int(required=True)


class OrderPolicy(graphene.ObjectType):
    delivery_enabled=graphene.Boolean(required=True)
    receipt_enabled=graphene.Boolean(required=True)
    max_shipments=graphene.Int(required=True)
    tracking_max_length=graphene.Int(required=True)
    cod_enabled=graphene.Boolean(required=True)
    history_enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    max_order_lines=graphene.Int(required=True)
    terms_version=graphene.String(required=True)
    cod_instructions=graphene.String(required=True)


class DemoShippingPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    max_shipments=graphene.Int(required=True)
    max_events=graphene.Int(required=True)


class SandboxPaymentPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    is_demo=graphene.Boolean(required=True)
    expiry_minutes=graphene.Int(required=True)


class GradingResultPolicy(graphene.ObjectType):
    manual_recording_enabled=graphene.Boolean(required=True)
    supported_sources=graphene.List(graphene.NonNull(graphene.String),required=True)
    enabled=graphene.Boolean(required=True)
    is_demo=graphene.Boolean(required=True,description="Legacy demo API availability; inspect each report source and isDemo for provenance.")
    max_cards=graphene.Int(required=True)
    max_versions=graphene.Int(required=True)


class SellerReviewPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    body_max_length=graphene.Int(required=True)
    page_size=graphene.Int(required=True)
    max_updates=graphene.Int(required=True)


class OrderCancellationPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    message_max_length=graphene.Int(required=True)
    max_open_requests=graphene.Int(required=True)
    closed_retention_days=graphene.Int(required=True)


class SellerOrderPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    max_lines=graphene.Int(required=True)
    message_max_length=graphene.Int(required=True)


class OrderReportingPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    max_days=graphene.Int(required=True)
    max_orders=graphene.Int(required=True)
    max_snapshot_age_hours=graphene.Int(required=True)
    time_zone=graphene.String(required=True)


class AuctionSimulationPolicy(graphene.ObjectType):
    max_withdrawal_requests=graphene.Int(required=True)
    max_withdrawals_per_user=graphene.Int(required=True)
    withdrawal_text_max_length=graphene.Int(required=True)
    enabled=graphene.Boolean(required=True)
    is_demo=graphene.Boolean(required=True)
    real_bidding_enabled=graphene.Boolean(required=True)
    max_participants=graphene.Int(required=True)
    max_bids_per_session=graphene.Int(required=True)
    max_bids_per_participant=graphene.Int(required=True)


class AuctionPreviewPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    scan_limit=graphene.Int(required=True)
    max_follows=graphene.Int(required=True)
    max_retained_follows=graphene.Int(required=True)
    unfollowed_retention_days=graphene.Int(required=True)
    bidding_enabled=graphene.Boolean(required=True)
    is_demo=graphene.Boolean(required=True)


class AuctionPlanPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    max_open=graphene.Int(required=True)
    max_retained=graphene.Int(required=True)
    max_events=graphene.Int(required=True)
    text_max_length=graphene.Int(required=True)
    max_schedule_days=graphene.Int(required=True)
    max_duration_hours=graphene.Int(required=True)
    closed_retention_days=graphene.Int(required=True)
    bidding_enabled=graphene.Boolean(required=True)
    is_demo=graphene.Boolean(required=True)


class CommentBlockingPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    page_size = graphene.Int(required=True)
    max_active = graphene.Int(required=True)
    max_retained = graphene.Int(required=True)
    blocks_per_window = graphene.Int(required=True)
    window_seconds = graphene.Int(required=True)
    withdrawn_retention_days = graphene.Int(required=True)
    existing_blocks_enforced = graphene.Boolean(required=True)


class GradingReturnPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    page_size = graphene.Int(required=True)
    max_requests_per_submission = graphene.Int(required=True)
    max_events = graphene.Int(required=True)
    message_max_length = graphene.Int(required=True)
    closed_retention_days = graphene.Int(required=True)
    is_demo = graphene.Boolean(required=True)


class IdentityImagesPolicy(graphene.ObjectType):
    uploads_enabled = graphene.Boolean(required=True)
    max_images = graphene.Int(required=True)
    submission_max_bytes = graphene.Int(required=True)
    image_input_max_bytes = graphene.Int(required=True)
    image_max_pixels = graphene.Int(required=True)
    image_max_side = graphene.Int(required=True)
    image_max_bytes = graphene.Int(required=True)


class IdentityReviewPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    page_size = graphene.Int(required=True)
    max_submissions_per_user = graphene.Int(required=True)
    max_updates = graphene.Int(required=True)
    retention_days = graphene.Int(required=True)
    message_max_length = graphene.Int(required=True)


class PhoneDemoPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    is_demo=graphene.Boolean(required=True)
    real_sms_enabled=graphene.Boolean(required=True)
    digits=graphene.Int(required=True)
    code_seconds=graphene.Int(required=True)
    proof_seconds=graphene.Int(required=True)
    cooldown_seconds=graphene.Int(required=True)


class ManualOperationsPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)


class WarehousePolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    terms_version=graphene.String(required=True)
    max_extension_days=graphene.Int(required=True)
    page_size=graphene.Int(required=True)


class GradingListingPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    terms_version=graphene.String(required=True)
    page_size=graphene.Int(required=True)
    max_requests_per_card=graphene.Int(required=True)


class CarrierChangesPolicy(graphene.ObjectType):
    enabled = graphene.Boolean(required=True)
    page_size = graphene.Int(required=True)
    max_requests = graphene.Int(required=True)
    reason_max_length = graphene.Int(required=True)


class FuzcakeDeliveryPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    max_requests=graphene.Int(required=True)
    max_events=graphene.Int(required=True)
    base_fee_vnd=graphene.Int(required=True)
    additional_item_fee_vnd=graphene.Int(required=True)
    max_fee_vnd=graphene.Int(required=True)


class ProductReviewsPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    body_max_length=graphene.Int(required=True)
    reply_max_length=graphene.Int(required=True)
    max_events=graphene.Int(required=True)


class WalletPaymentsPolicy(graphene.ObjectType):
    terms_digest=graphene.String(required=True)
    @staticmethod
    def resolve_max_amount_vnd(root,info):
        from decimal import Decimal
        return Decimal(root['max_amount_vnd'])

    enabled=graphene.Boolean(required=True)
    auto_release_enabled=graphene.Boolean(required=True)
    release_days=graphene.Int(required=True)
    max_amount_vnd=graphene.Decimal(required=True)
    page_size=graphene.Int(required=True)
    batch_size=graphene.Int(required=True)
    terms_version=graphene.String(required=True)
    instructions=graphene.String(required=True)


class DirectMessagingPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    uploads_enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    body_max_length=graphene.Int(required=True)
    messages_per_hour=graphene.Int(required=True)
    uploads_per_hour=graphene.Int(required=True)
    max_attachments=graphene.Int(required=True)
    max_live_bytes_mb=graphene.Int(required=True)
    staging_hours=graphene.Int(required=True)
    video_max_seconds=graphene.Int(required=True)
    image_max_pixels=graphene.Int(required=True)
    cleanup_batch_size=graphene.Int(required=True)
    max_conversations=graphene.Int(required=True)


class PublicConfig(graphene.ObjectType):
    social_login = graphene.Field(SocialLoginPolicy, required=True)
    direct_messaging=graphene.Field(DirectMessagingPolicy,required=True)
    wallet_payments=graphene.Field(WalletPaymentsPolicy,required=True)
    product_reviews=graphene.Field(ProductReviewsPolicy,required=True)
    fuzcake_delivery=graphene.Field(FuzcakeDeliveryPolicy,required=True)
    carrier_changes = graphene.Field(CarrierChangesPolicy,required=True)
    account_label = graphene.String(required=True)
    catalog_browsing = graphene.Field(CatalogBrowsingPolicy, required=True)
    seller_delivery = graphene.Field(ManualOperationsPolicy,required=True)
    notifications = graphene.Field(ManualOperationsPolicy, required=True)
    marketplace_auctions = graphene.Field(ManualOperationsPolicy, required=True)
    grading_listings=graphene.Field(GradingListingPolicy,required=True)
    warehouse=graphene.Field(WarehousePolicy,required=True)
    manual_operations=graphene.Field(ManualOperationsPolicy,required=True)
    comment_blocking=graphene.Field(CommentBlockingPolicy,required=True)
    grading_returns=graphene.Field(GradingReturnPolicy,required=True)
    auction_simulation=graphene.Field(AuctionSimulationPolicy,required=True)
    auction_previews=graphene.Field(AuctionPreviewPolicy,required=True)
    auction_plans=graphene.Field(AuctionPlanPolicy,required=True)
    identity_images=graphene.Field(IdentityImagesPolicy,required=True)
    identity_review=graphene.Field(IdentityReviewPolicy,required=True)
    phone_demo=graphene.Field(PhoneDemoPolicy,required=True)
    order_reporting=graphene.Field(OrderReportingPolicy,required=True)
    seller_orders=graphene.Field(SellerOrderPolicy,required=True)
    order_cancellations=graphene.Field(OrderCancellationPolicy,required=True)
    seller_reviews=graphene.Field(SellerReviewPolicy,required=True)
    grading_results=graphene.Field(GradingResultPolicy,required=True)
    demo_shipping=graphene.Field(DemoShippingPolicy,required=True)
    vnpay_sandbox=graphene.Field(SandboxPaymentPolicy,required=True)
    orders=graphene.Field(OrderPolicy,required=True)
    grading_cases=graphene.Field(GradingCasePolicy,required=True)
    grading_return_batches = graphene.Field(GradingReturnBatchPolicy, required=True)
    grading_batches=graphene.Field(GradingBatchPolicy,required=True)
    grading_receipts = graphene.Field(GradingReceiptPolicy, required=True)
    grading_submissions = graphene.Field(GradingSubmissionPolicy, required=True)
    grading_guide = graphene.Field(GradingGuidePolicy, required=True)
    buying_requests = graphene.Field(BuyingRequestPolicy, required=True)
    checkout_preparation = graphene.Field(CheckoutPreparationPolicy, required=True)
    seller_onboarding = graphene.Field(SellerOnboardingPolicy, required=True)
    store_status = graphene.Field(StoreStatusPolicy, required=True)
    store_logos = graphene.Field(StoreLogoPolicy, required=True)
    reporting = graphene.Field(ReportingPolicy, required=True)
    version = graphene.String(required=True)
    featured_products_enabled = graphene.Boolean(required=True)
    product_comments = graphene.Field(ProductCommentPolicy, required=True)
    product_management = graphene.Field(ProductManagementPolicy,required=True)
    display_name = graphene.Field(LengthPolicy, required=True)
    username = graphene.Field(LengthPolicy, required=True)
    password = graphene.Field(LengthPolicy, required=True)
    registration = graphene.Field(RegistrationPolicy, required=True)
    cart = graphene.Field(CartPolicy, required=True)
    username_guidance = graphene.String(required=True)
    username_presets = graphene.List(graphene.NonNull(graphene.String), required=True)

    @staticmethod
    def resolve_social_login(root, info):
        from apps.accounts.social_auth import provider_enabled
        return {'google': provider_enabled('google'), 'facebook': provider_enabled('facebook')}

    @staticmethod
    def resolve_carrier_changes(root,info):
        return settings.POLICY['carrier_changes']

    @staticmethod
    def resolve_wallet_payments(root,info):
        from apps.commerce.wallet_payments import terms_digest
        return {**settings.POLICY['wallet_payments'],'terms_digest':terms_digest(),'enabled':settings.FUZCAKE_ENABLED and settings.POLICY['wallet_payments']['enabled'],'auto_release_enabled':settings.FUZCAKE_ENABLED and settings.POLICY['wallet_payments']['auto_release_enabled']}

    @staticmethod
    def resolve_product_reviews(root,info):
        return settings.POLICY['product_reviews']

    @staticmethod
    def resolve_fuzcake_delivery(root,info):
        return {**settings.POLICY['fuzcake_delivery'],'enabled':settings.FUZCAKE_ENABLED and settings.POLICY['fuzcake_delivery']['enabled']}
class Query(GradeSubmitQuery, DirectMessagingQuery, WalletPaymentQuery, ProductReviewQuery, AdminOrderQuery, SellerDeliveryQuery, NotificationQuery, MarketplaceAuctionQuery, GovernanceQuery, CodPostingQuery, PaymentOverviewQuery, CodQuery, GradingProgressQuery, ReturnBatchQuery, GradingListingQuery, WarehouseQuery, ManualOperationsQuery, WithdrawalQuery, AuctionSimulationQuery, AuctionPreviewQuery, AuctionPlanQuery, CommentBlockingQuery, GradingReturnQuery, IdentityQuery, PhoneDemoQuery, ReportingQuery, SellerOrderQuery, CancellationQuery, SellerReviewQuery, GradingResultQuery, SandboxQuery, DemoShippingQuery, DeliveryQuery, OrderQuery, GradingCaseQuery, BatchQuery, ReceiptQuery, SubmissionQuery, GradingGuideQuery, BuyingRequestQuery, CheckoutQuery, ReportQuery, CommentQuery, AccountAdministrationQuery, FeaturedQuery, AccountQuery, AddressQuery, SellerQuery, CatalogQuery, CategoryQuery, FavoriteQuery, CartQuery, ActivityQuery, StoreQuery, StoreCatalogQuery, ManagementQuery, graphene.ObjectType):
    service_version = graphene.String(required=True)
    public_config = graphene.Field(PublicConfig, required=True)

    def resolve_service_version(root, info):
        return settings.SERVICE_VERSION

    def resolve_public_config(root, info):
        p = settings.POLICY
        from apps.accounts.presets import username_guidance
        from apps.catalog.management import KINDS, CONDITIONS, LANGUAGES
        return {"direct_messaging":{**p["direct_messaging"],"uploads_enabled":p["direct_messaging"]["enabled"] and p["direct_messaging"]["uploads_enabled"]},"account_label":"fuzcake account" if settings.FUZCAKE_ENABLED else "Platform account", "catalog_browsing":{**p["catalog"],"search_max_length":settings.CATALOG_SEARCH_MAX_LENGTH},"username_guidance":username_guidance(p["accounts"]["username"]["presets"]),"seller_delivery":p["seller_delivery"],"notifications":p["notifications"],"marketplace_auctions":p["marketplace_auctions"],"grading_listings":p["grading_listings"],"warehouse":p["warehouse"],"manual_operations":p["manual_operations"],"auction_simulation":{**p["auction_simulation"],"enabled":p["auction_simulation"]["enabled"] and settings.FUZZY_PANCAKE_ENVIRONMENT=="local" and settings.DEBUG,"is_demo":True,"real_bidding_enabled":False}, "auction_previews":{**p["auction_previews"],"bidding_enabled":False,"is_demo":True}, "auction_plans":{**p["auction_plans"],"bidding_enabled":False,"is_demo":True}, "identity_images":p["identity_images"], "comment_blocking":{**p["comment_blocking"],"existing_blocks_enforced":True}, "grading_returns":{**p["grading_returns"],"is_demo":True}, "identity_review":p["identity_review"], "phone_demo":{**p["phone_demo"],"enabled":p["phone_demo"]["enabled"] and settings.FUZZY_PANCAKE_ENVIRONMENT=="local" and settings.DEBUG,"is_demo":True,"real_sms_enabled":False}, "order_reporting":p["reporting"], "seller_orders":p["seller_orders"], "order_cancellations":p["order_cancellations"], "seller_reviews":p["seller_reviews"], "grading_results": {**p["grading_results"],"is_demo":True,"manual_recording_enabled":p["grading_results"]["enabled"] and p["grading_results"]["manual_enabled"],"supported_sources":["OPERATOR_DEMO","OPERATOR_MANUAL"]}, "demo_shipping": p["demo_shipping"], "vnpay_sandbox": {**p["vnpay_sandbox"], "is_demo": True}, "orders": p["orders"], "grading_cases": p["grading_cases"], "grading_return_batches":p["grading_return_batches"], "grading_batches": p["grading_batches"], "grading_receipts": p["grading_receipts"], "grading_submissions": p["grading_submissions"], "grading_guide": {**p["grading_guide"], "currencies": p["grading_guide"]["currencies"].split(",")}, "buying_requests": p["buying_requests"], "checkout_preparation": p['checkout'], "seller_onboarding": {key.removeprefix("onboarding_"): value for key, value in p["stores"].items() if key.startswith("onboarding_")}, "store_status": {key.removeprefix("status_"): value for key, value in p["stores"].items() if key.startswith("status_")}, "store_logos": {key.removeprefix('logo_'): value for key, value in p['stores'].items() if key.startswith('logo_')}, "reporting": {**p["moderation"],"proposal_reports_enabled":p["moderation"]["enabled"] and p["moderation"]["proposal_reports_enabled"] and p["buying_requests"]["enabled"],"certificate_reports_enabled":p["moderation"]["enabled"] and p["moderation"]["certificate_reports_enabled"] and p["grading_results"]["enabled"]}, "product_comments": p["comments"], "featured_products_enabled": p["catalog"]["featured_enabled"], "product_management":{**p["products"],"kinds":KINDS,"conditions":CONDITIONS,"languages":LANGUAGES}, "version": p["version"], "cart": p["cart"], "username_presets": p["accounts"]["username"]["presets"].split(",") if p["accounts"]["username"]["presets"] else [], **{k: p["accounts"][k] for k in
                ("display_name", "username", "password", "registration")}}

class SafeGraphQLView(GraphQLView):
    @staticmethod
    def format_error(error):
        if isinstance(error, GraphQLError) and isinstance(error.original_error, DomainError):
            return {"message": error.original_error.message,
                    "path": error.path, "extensions": error.original_error.as_dict()}
        if isinstance(error, GraphQLError) and error.original_error is None:
            result = error.formatted
            message = error.message
            code = ErrorCode.VALIDATION_INVALID
            if 'Unknown argument' in message or 'is not defined by type' in message:
                code = ErrorCode.PARAMETER_UNKNOWN
            elif 'was not provided' in message or 'was not provided.' in message or 'is required, but it was not provided' in message:
                code = ErrorCode.VALIDATION_REQUIRED
            elif 'cannot represent' in message or 'Expected type' in message or 'must not be null' in message:
                code = ErrorCode.PARAMETER_TYPE
            if message.startswith("Variable "):
                result["message"] = MESSAGES[code]
            result["extensions"] = {"code": code.value, "severity": "ERROR"}
            return result
        logger.error("GraphQL execution failed (%s)", type(error.original_error if isinstance(error, GraphQLError) else error).__name__)
        return {"message": MESSAGES[ErrorCode.INTERNAL_ERROR],
                "extensions": {"code": ErrorCode.INTERNAL_ERROR.value}}

class Mutation(GradeSubmitMutation, DirectMessagingMutation, WalletPaymentMutation, ProductReviewMutation, AdminOrderMutation, SellerDeliveryMutation, NotificationMutation, MarketplaceAuctionMutation, GovernanceMutation, CodPostingMutation, PaymentOverviewMutation, CodMutation, ReturnBatchMutation, GradingListingMutation, WarehouseMutation, ManualOperationsMutation, WithdrawalMutation, AuctionSimulationMutation, AuctionPreviewMutation, AuctionPlanMutation, CommentBlockingMutation, GradingReturnMutation, IdentityMutation, PhoneDemoMutation, SellerOrderMutation, CancellationMutation, SellerReviewMutation, GradingResultMutation, SandboxMutation, DemoShippingMutation, DeliveryMutation, OrderMutation, GradingCaseMutation, BatchMutation, ReceiptMutation, SubmissionMutation, GradingGuideMutation, BuyingRequestMutation, CheckoutMutation, ReportMutation, CommentMutation, AccountAdministrationMutation, AccountMutation, AddressMutation, SellerMutation, FavoriteMutation, CartMutation, StoreMutation, ManagementMutation, graphene.ObjectType):
    """Platform command registry."""

schema = graphene.Schema(query=Query, mutation=Mutation)
