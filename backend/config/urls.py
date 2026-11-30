# SPDX-License-Identifier: AGPL-3.0-only
from apps.conversations.direct_views import upload as message_upload, media as message_media
from django.conf import settings
from django.urls import path
from django.contrib.auth.views import LogoutView
from apps.activity.views import dashboard
from apps.activity.api import endpoint as activity_api
from apps.accounts.views import RateLimitedLoginView
from apps.accounts.social_auth import callback as social_auth_callback, start as social_auth_start
from apps.accounts.identity_images import serve as identity_evidence_image
from apps.grading.batch_proofs import serve as grading_batch_proof
from apps.grading.receipt_images import serve as grading_intake_image
from apps.stores.logos import serve as store_logo
from apps.commerce.sandbox_views import ipn as sandbox_ipn, returned as sandbox_return
from apps.core.schema import SafeGraphQLView
from apps.core.views import live, ready, csrf, activity_placeholder, platform_configuration
from apps.legal.views import policies, my_acceptance
from apps.fuzcake.views import wallet as fuzcake_wallet, wallet_sources, wallet_topups, wallet_statement
from apps.fuzcake.brands import catalog as fuzcake_brands
from apps.fuzcake.community import posts as community_posts, comment_actions
from apps.fuzcake.reviews import reviews as product_reviews, eligible as review_eligibility
from apps.catalog import product_asset_views
urlpatterns = [
    path("api/products/uploads/", product_asset_views.upload),
    path("api/products/media/actions/", product_asset_views.command),
    path("api/products/media/<uuid:id>/", product_asset_views.media),
    path("api/stores/<int:store_id>/closure/", product_asset_views.closure),
    path("api/messages/uploads/", message_upload),
    path("api/messages/media/<uuid:id>/", message_media),
    path("api/legal/policies/", policies),
    path("api/legal/policies/<slug:slug>/", policies),
    path("api/legal/policies/<slug:slug>/versions/<str:version>/", policies),
    path("api/legal/acceptance/", my_acceptance),
    path("api/product-reviews/", product_reviews),
    path("api/purchases/<int:order_id>/review-eligibility/", review_eligibility),
    path("api/community/<int:post_id>/comments/<int:comment_id>/", comment_actions),
    path("api/community/<int:post_id>/comments/<int:comment_id>/history/", comment_actions, {"history":True}),
    path("api/community/", community_posts),
    path("api/community/<int:post_id>/", community_posts),
    path("api/community/<int:post_id>/<str:section>/", community_posts),
    path("api/fuzcake/wallet/", fuzcake_wallet),
    path("api/fuzcake/wallet/transactions/", wallet_statement, {'section': 'transactions'}),
    path("api/fuzcake/wallet/transactions/<int:identifier>/", wallet_statement, {'section': 'transactions'}),
    path("api/fuzcake/wallet/obligations/", wallet_statement, {'section': 'obligations'}),
    path("api/fuzcake/wallet/obligations/<str:kind>/<int:identifier>/", wallet_statement, {'section': 'obligations'}),
    path("api/fuzcake/wallet/reconciliation/", wallet_statement, {'section': 'reconciliation'}),
    path("api/fuzcake/wallet/sources/", wallet_sources),
    path("api/fuzcake/wallet/topups/", wallet_topups),
    path("api/fuzcake/wallet/topups/<uuid:reference>/", wallet_topups),
    path("api/fuzcake/brands/", fuzcake_brands),
    path("api/fuzcake/brands/<slug:brand_id>/", fuzcake_brands),
    path("api/platform/", platform_configuration),
    path('api/accounts/identity-images/<int:image_id>/', identity_evidence_image, name='identity-evidence-image'),
    path('api/payments/vnpay-sandbox/ipn/', sandbox_ipn),
    path('api/payments/vnpay-sandbox/return/', sandbox_return),
    path('api/grading/batch-proofs/<int:proof_id>/', grading_batch_proof, name='grading-batch-proof'),
    path('api/grading/intake-images/<int:image_id>/', grading_intake_image, name='grading-intake-image'),
    path('api/activity/config/', activity_api, {'resource': 'config'}),
    path('api/activity/preferences/me/', activity_api, {'resource': 'preferences'}),
    path('api/activity/events/', activity_api, {'resource': 'events'}),
    path('api/activity/history/me/', activity_api, {'resource': 'history'}),
    path('api/activity/statistics/me/', activity_api, {'resource': 'statistics'}),
    path('api/stores/<int:store_id>/logo/<int:logo_revision>/', store_logo, name='store-logo'),
    path('activity/', dashboard, name='activity-dashboard'),
    path('activity/login/', RateLimitedLoginView.as_view(template_name='activity/login.html', next_page='/activity/'), name='activity-login'),
    path('activity/logout/', LogoutView.as_view(next_page='/activity/login/'), name='activity-logout'),
    path('auth/social/<str:provider>/start/', social_auth_start, name='social-auth-start'),
    path('auth/social/<str:provider>/callback/', social_auth_callback, name='social-auth-callback'),
    path("api/activity/", activity_placeholder),
    path("health/live/", live), path("health/ready/", ready),
    path("auth/csrf/", csrf),
    path("graphql/", SafeGraphQLView.as_view(graphiql=settings.DEBUG)),
]
