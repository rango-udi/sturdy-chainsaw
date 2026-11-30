[🧭 Navigation](../NAVIGATION.md)

# Module policy and environment reference

Defaults below come from the template, not the running environment. The server validates types and bounds at startup in apps/core/policy.py. Never expose secrets or app tokens through publicConfig. GraphQL req/opt/default contracts are in the GraphQL references.

## account_admin

| Policy key | Environment variable | Template default |
|---|---|---|
| `account_admin.enabled` | `POLICY_ACCOUNT_ADMIN_ENABLED` | `true` |
| `account_admin.default_page_size` | `POLICY_ACCOUNT_ADMIN_DEFAULT_PAGE_SIZE` | `20` |
| `account_admin.max_page_size` | `POLICY_ACCOUNT_ADMIN_MAX_PAGE_SIZE` | `100` |
| `account_admin.search_max_length` | `POLICY_ACCOUNT_ADMIN_SEARCH_MAX_LENGTH` | `150` |
| `account_admin.audit_retention_days` | `POLICY_ACCOUNT_ADMIN_AUDIT_RETENTION_DAYS` | `365` |

## accounts

| Policy key | Environment variable | Template default |
|---|---|---|
| `accounts.display_name.min_length` | `POLICY_ACCOUNTS_DISPLAY_NAME_MIN_LENGTH` | `2` |
| `accounts.display_name.max_length` | `POLICY_ACCOUNTS_DISPLAY_NAME_MAX_LENGTH` | `100` |
| `accounts.username.presets` | `POLICY_ACCOUNTS_USERNAME_PRESETS` | `` |
| `accounts.username.min_length` | `POLICY_ACCOUNTS_USERNAME_MIN_LENGTH` | `3` |
| `accounts.username.max_length` | `POLICY_ACCOUNTS_USERNAME_MAX_LENGTH` | `30` |
| `accounts.password.min_length` | `POLICY_ACCOUNTS_PASSWORD_MIN_LENGTH` | `12` |
| `accounts.password.max_length` | `POLICY_ACCOUNTS_PASSWORD_MAX_LENGTH` | `128` |
| `accounts.registration.email_enabled` | `POLICY_ACCOUNTS_REGISTRATION_EMAIL_ENABLED` | `true` |
| `accounts.registration.phone_enabled` | `POLICY_ACCOUNTS_REGISTRATION_PHONE_ENABLED` | `true` |
| `accounts.registration.phone_required` | `POLICY_ACCOUNTS_REGISTRATION_PHONE_REQUIRED` | `false` |
| `accounts.registration.email_verification_required` | `POLICY_ACCOUNTS_REGISTRATION_EMAIL_VERIFICATION_REQUIRED` | `false` |
| `accounts.registration.phone_verification_required` | `POLICY_ACCOUNTS_REGISTRATION_PHONE_VERIFICATION_REQUIRED` | `false` |

## activity

| Policy key | Environment variable | Template default |
|---|---|---|
| `activity.statistics_enabled` | `POLICY_ACTIVITY_STATISTICS_ENABLED` | `false` |
| `activity.statistics_allowed_roles` | `POLICY_ACTIVITY_STATISTICS_ALLOWED_ROLES` | `CUSTOMER,SELLER,ADMIN` |
| `activity.collection_enabled` | `POLICY_ACTIVITY_COLLECTION_ENABLED` | `false` |
| `activity.collection_allowed_roles` | `POLICY_ACTIVITY_COLLECTION_ALLOWED_ROLES` | `CUSTOMER,SELLER,ADMIN` |
| `activity.consent_version` | `POLICY_ACTIVITY_CONSENT_VERSION` | `activity-history-v1` |
| `activity.retention_days` | `POLICY_ACTIVITY_RETENTION_DAYS` | `30` |
| `activity.request_max_bytes` | `POLICY_ACTIVITY_REQUEST_MAX_BYTES` | `2048` |
| `activity.events_per_minute` | `POLICY_ACTIVITY_EVENTS_PER_MINUTE` | `120` |
| `activity.duration_max_ms` | `POLICY_ACTIVITY_DURATION_MAX_MS` | `60000` |
| `activity.page_size` | `POLICY_ACTIVITY_PAGE_SIZE` | `20` |
| `activity.types.SEARCH_HISTORY` | `POLICY_ACTIVITY_SEARCH_HISTORY_ENABLED` | `false` |
| `activity.types.PAGE_VIEW_HISTORY` | `POLICY_ACTIVITY_PAGE_VIEW_HISTORY_ENABLED` | `false` |
| `activity.types.PAGE_VIEWING_TIME` | `POLICY_ACTIVITY_PAGE_VIEWING_TIME_ENABLED` | `false` |
| `activity.types.PRODUCT_VIEW_HISTORY` | `POLICY_ACTIVITY_PRODUCT_VIEW_HISTORY_ENABLED` | `false` |
| `activity.types.PRODUCT_VIEWING_TIME` | `POLICY_ACTIVITY_PRODUCT_VIEWING_TIME_ENABLED` | `false` |
| `activity.types.ARTICLE_VIEW_HISTORY` | `POLICY_ACTIVITY_ARTICLE_VIEW_HISTORY_ENABLED` | `false` |
| `activity.types.ARTICLE_VIEWING_TIME` | `POLICY_ACTIVITY_ARTICLE_VIEWING_TIME_ENABLED` | `false` |
| `activity.types.SESSION_USAGE_TIME` | `POLICY_ACTIVITY_SESSION_USAGE_TIME_ENABLED` | `false` |

## auction_plans

| Policy key | Environment variable | Template default |
|---|---|---|
| `auction_plans.enabled` | `POLICY_AUCTION_PLANS_ENABLED` | `false` |
| `auction_plans.page_size` | `POLICY_AUCTION_PLANS_PAGE_SIZE` | `20` |
| `auction_plans.max_open` | `POLICY_AUCTION_PLANS_MAX_OPEN` | `5` |
| `auction_plans.max_retained` | `POLICY_AUCTION_PLANS_MAX_RETAINED` | `20` |
| `auction_plans.max_events` | `POLICY_AUCTION_PLANS_MAX_EVENTS` | `40` |
| `auction_plans.text_max_length` | `POLICY_AUCTION_PLANS_TEXT_MAX_LENGTH` | `2000` |
| `auction_plans.max_schedule_days` | `POLICY_AUCTION_PLANS_MAX_SCHEDULE_DAYS` | `90` |
| `auction_plans.max_duration_hours` | `POLICY_AUCTION_PLANS_MAX_DURATION_HOURS` | `168` |
| `auction_plans.closed_retention_days` | `POLICY_AUCTION_PLANS_CLOSED_RETENTION_DAYS` | `90` |
| `auction_plans.cleanup_batch_size` | `POLICY_AUCTION_PLANS_CLEANUP_BATCH_SIZE` | `100` |

## auction_previews

| Policy key | Environment variable | Template default |
|---|---|---|
| `auction_previews.enabled` | `POLICY_AUCTION_PREVIEWS_ENABLED` | `false` |
| `auction_previews.page_size` | `POLICY_AUCTION_PREVIEWS_PAGE_SIZE` | `20` |
| `auction_previews.scan_limit` | `POLICY_AUCTION_PREVIEWS_SCAN_LIMIT` | `100` |
| `auction_previews.max_follows` | `POLICY_AUCTION_PREVIEWS_MAX_FOLLOWS` | `100` |
| `auction_previews.max_retained_follows` | `POLICY_AUCTION_PREVIEWS_MAX_RETAINED_FOLLOWS` | `200` |
| `auction_previews.follows_per_window` | `POLICY_AUCTION_PREVIEWS_FOLLOWS_PER_WINDOW` | `10` |
| `auction_previews.window_seconds` | `POLICY_AUCTION_PREVIEWS_WINDOW_SECONDS` | `60` |
| `auction_previews.unfollowed_retention_days` | `POLICY_AUCTION_PREVIEWS_UNFOLLOWED_RETENTION_DAYS` | `30` |
| `auction_previews.cleanup_batch_size` | `POLICY_AUCTION_PREVIEWS_CLEANUP_BATCH_SIZE` | `200` |

## auction_simulation

| Policy key | Environment variable | Template default |
|---|---|---|
| `auction_simulation.enabled` | `POLICY_AUCTION_SIMULATION_ENABLED` | `false` |
| `auction_simulation.max_sessions_per_owner` | `POLICY_AUCTION_SIMULATION_MAX_SESSIONS_PER_OWNER` | `10` |
| `auction_simulation.max_participants` | `POLICY_AUCTION_SIMULATION_MAX_PARTICIPANTS` | `50` |
| `auction_simulation.max_bids_per_session` | `POLICY_AUCTION_SIMULATION_MAX_BIDS_PER_SESSION` | `200` |
| `auction_simulation.max_bids_per_participant` | `POLICY_AUCTION_SIMULATION_MAX_BIDS_PER_PARTICIPANT` | `50` |
| `auction_simulation.max_guarantee_updates` | `POLICY_AUCTION_SIMULATION_MAX_GUARANTEE_UPDATES` | `10` |
| `auction_simulation.retention_days` | `POLICY_AUCTION_SIMULATION_RETENTION_DAYS` | `30` |
| `auction_simulation.cleanup_batch_size` | `POLICY_AUCTION_SIMULATION_CLEANUP_BATCH_SIZE` | `50` |
| `auction_simulation.max_withdrawal_requests` | `POLICY_AUCTION_SIMULATION_MAX_WITHDRAWAL_REQUESTS` | `20` |
| `auction_simulation.max_withdrawals_per_user` | `POLICY_AUCTION_SIMULATION_MAX_WITHDRAWALS_PER_USER` | `3` |
| `auction_simulation.withdrawal_text_max_length` | `POLICY_AUCTION_SIMULATION_WITHDRAWAL_TEXT_MAX_LENGTH` | `2000` |

## auth

| Policy key | Environment variable | Template default |
|---|---|---|
| `auth.session_seconds` | `POLICY_AUTH_SESSION_SECONDS` | `86400` |
| `auth.remembered_session_seconds` | `POLICY_AUTH_REMEMBERED_SESSION_SECONDS` | `1209600` |

## buying_requests

| Policy key | Environment variable | Template default |
|---|---|---|
| `buying_requests.enabled` | `POLICY_BUYING_REQUESTS_ENABLED` | `true` |
| `buying_requests.title_max_length` | `POLICY_BUYING_REQUESTS_TITLE_MAX_LENGTH` | `180` |
| `buying_requests.body_max_length` | `POLICY_BUYING_REQUESTS_BODY_MAX_LENGTH` | `3000` |
| `buying_requests.max_open_posts` | `POLICY_BUYING_REQUESTS_MAX_OPEN_POSTS` | `10` |
| `buying_requests.posts_per_window` | `POLICY_BUYING_REQUESTS_POSTS_PER_WINDOW` | `10` |
| `buying_requests.window_seconds` | `POLICY_BUYING_REQUESTS_WINDOW_SECONDS` | `3600` |
| `buying_requests.page_size` | `POLICY_BUYING_REQUESTS_PAGE_SIZE` | `20` |
| `buying_requests.moderation_enabled` | `POLICY_BUYING_REQUESTS_MODERATION_ENABLED` | `true` |
| `buying_requests.moderation_retention_days` | `POLICY_BUYING_REQUESTS_MODERATION_RETENTION_DAYS` | `180` |

## carrier_changes

| Policy key | Environment variable | Template default |
|---|---|---|
| `carrier_changes.enabled` | `POLICY_CARRIER_CHANGES_ENABLED` | `false` |
| `carrier_changes.page_size` | `POLICY_CARRIER_CHANGES_PAGE_SIZE` | `20` |
| `carrier_changes.max_requests` | `POLICY_CARRIER_CHANGES_MAX_REQUESTS` | `20` |
| `carrier_changes.reason_max_length` | `POLICY_CARRIER_CHANGES_REASON_MAX_LENGTH` | `1000` |

## cart

| Policy key | Environment variable | Template default |
|---|---|---|
| `cart.max_lines` | `POLICY_CART_MAX_LINES` | `100` |
| `cart.max_quantity_per_line` | `POLICY_CART_MAX_QUANTITY_PER_LINE` | `99` |
| `cart.identifier_max_length` | `POLICY_CART_IDENTIFIER_MAX_LENGTH` | `255` |

## catalog

| Policy key | Environment variable | Template default |
|---|---|---|
| `catalog.default_page_size` | `POLICY_CATALOG_DEFAULT_PAGE_SIZE` | `20` |
| `catalog.max_page_size` | `POLICY_CATALOG_MAX_PAGE_SIZE` | `100` |
| `catalog.featured_enabled` | `POLICY_CATALOG_FEATURED_ENABLED` | `true` |
| `catalog.featured_collection_slug` | `POLICY_CATALOG_FEATURED_COLLECTION_SLUG` | `cxtra-featured` |

## checkout

| Policy key | Environment variable | Template default |
|---|---|---|
| `checkout.enabled` | `POLICY_CHECKOUT_ENABLED` | `true` |
| `checkout.email_max_length` | `POLICY_CHECKOUT_EMAIL_MAX_LENGTH` | `254` |
| `checkout.name_max_length` | `POLICY_CHECKOUT_NAME_MAX_LENGTH` | `150` |
| `checkout.max_delivery_options` | `POLICY_CHECKOUT_MAX_DELIVERY_OPTIONS` | `50` |

## cod_collections

| Policy key | Environment variable | Template default |
|---|---|---|
| `cod_collections.enabled` | `POLICY_COD_COLLECTIONS_ENABLED` | `false` |
| `cod_collections.native_posting_enabled` | `POLICY_COD_COLLECTIONS_NATIVE_POSTING_ENABLED` | `false` |
| `cod_collections.page_size` | `POLICY_COD_COLLECTIONS_PAGE_SIZE` | `20` |
| `cod_collections.max_events` | `POLICY_COD_COLLECTIONS_MAX_EVENTS` | `20` |
| `cod_collections.message_max_length` | `POLICY_COD_COLLECTIONS_MESSAGE_MAX_LENGTH` | `1000` |
| `cod_collections.lookback_days` | `POLICY_COD_COLLECTIONS_LOOKBACK_DAYS` | `365` |

## comment_blocking

| Policy key | Environment variable | Template default |
|---|---|---|
| `comment_blocking.enabled` | `POLICY_COMMENT_BLOCKING_ENABLED` | `false` |
| `comment_blocking.page_size` | `POLICY_COMMENT_BLOCKING_PAGE_SIZE` | `20` |
| `comment_blocking.max_active` | `POLICY_COMMENT_BLOCKING_MAX_ACTIVE` | `100` |
| `comment_blocking.max_retained` | `POLICY_COMMENT_BLOCKING_MAX_RETAINED` | `200` |
| `comment_blocking.blocks_per_window` | `POLICY_COMMENT_BLOCKING_BLOCKS_PER_WINDOW` | `10` |
| `comment_blocking.window_seconds` | `POLICY_COMMENT_BLOCKING_WINDOW_SECONDS` | `3600` |
| `comment_blocking.withdrawn_retention_days` | `POLICY_COMMENT_BLOCKING_WITHDRAWN_RETENTION_DAYS` | `30` |
| `comment_blocking.cleanup_batch_size` | `POLICY_COMMENT_BLOCKING_CLEANUP_BATCH_SIZE` | `200` |

## comments

| Policy key | Environment variable | Template default |
|---|---|---|
| `comments.enabled` | `POLICY_COMMENTS_ENABLED` | `true` |
| `comments.moderation_required` | `POLICY_COMMENTS_MODERATION_REQUIRED` | `true` |
| `comments.body_max_length` | `POLICY_COMMENTS_BODY_MAX_LENGTH` | `2000` |
| `comments.posts_per_window` | `POLICY_COMMENTS_POSTS_PER_WINDOW` | `10` |
| `comments.window_seconds` | `POLICY_COMMENTS_WINDOW_SECONDS` | `60` |
| `comments.audit_retention_days` | `POLICY_COMMENTS_AUDIT_RETENTION_DAYS` | `365` |

## demo

| Policy key | Environment variable | Template default |
|---|---|---|
| `demo.count` | `POLICY_DEMO_COUNT` | `100` |
| `demo.currency` | `POLICY_DEMO_CURRENCY` | `VND` |
| `demo.country` | `POLICY_DEMO_COUNTRY` | `VN` |
| `demo.price_base` | `POLICY_DEMO_PRICE_BASE` | `25000` |
| `demo.price_step` | `POLICY_DEMO_PRICE_STEP` | `1000` |
| `demo.allow_seed` | `POLICY_DEMO_ALLOW_SEED` | `false` |

## demo_shipping

| Policy key | Environment variable | Template default |
|---|---|---|
| `demo_shipping.enabled` | `POLICY_DEMO_SHIPPING_ENABLED` | `false` |
| `demo_shipping.page_size` | `POLICY_DEMO_SHIPPING_PAGE_SIZE` | `20` |
| `demo_shipping.max_shipments` | `POLICY_DEMO_SHIPPING_MAX_SHIPMENTS` | `10` |
| `demo_shipping.max_events` | `POLICY_DEMO_SHIPPING_MAX_EVENTS` | `100` |
| `demo_shipping.carrier_max_length` | `POLICY_DEMO_SHIPPING_CARRIER_MAX_LENGTH` | `100` |
| `demo_shipping.tracking_max_length` | `POLICY_DEMO_SHIPPING_TRACKING_MAX_LENGTH` | `255` |
| `demo_shipping.location_max_length` | `POLICY_DEMO_SHIPPING_LOCATION_MAX_LENGTH` | `200` |
| `demo_shipping.message_max_length` | `POLICY_DEMO_SHIPPING_MESSAGE_MAX_LENGTH` | `1000` |

## direct_messaging

| Policy key | Environment variable | Template default |
|---|---|---|
| `direct_messaging.enabled` | `POLICY_DIRECT_MESSAGING_ENABLED` | `true` |
| `direct_messaging.uploads_enabled` | `POLICY_DIRECT_MESSAGING_UPLOADS_ENABLED` | `true` |
| `direct_messaging.page_size` | `POLICY_DIRECT_MESSAGING_PAGE_SIZE` | `20` |
| `direct_messaging.body_max_length` | `POLICY_DIRECT_MESSAGING_BODY_MAX_LENGTH` | `5000` |
| `direct_messaging.messages_per_hour` | `POLICY_DIRECT_MESSAGING_MESSAGES_PER_HOUR` | `300` |
| `direct_messaging.uploads_per_hour` | `POLICY_DIRECT_MESSAGING_UPLOADS_PER_HOUR` | `60` |
| `direct_messaging.max_attachments` | `POLICY_DIRECT_MESSAGING_MAX_ATTACHMENTS` | `4` |
| `direct_messaging.max_live_bytes_mb` | `POLICY_DIRECT_MESSAGING_MAX_LIVE_BYTES_MB` | `500` |
| `direct_messaging.staging_hours` | `POLICY_DIRECT_MESSAGING_STAGING_HOURS` | `24` |
| `direct_messaging.video_max_seconds` | `POLICY_DIRECT_MESSAGING_VIDEO_MAX_SECONDS` | `300` |
| `direct_messaging.image_max_pixels` | `POLICY_DIRECT_MESSAGING_IMAGE_MAX_PIXELS` | `16000000` |
| `direct_messaging.cleanup_batch_size` | `POLICY_DIRECT_MESSAGING_CLEANUP_BATCH_SIZE` | `100` |
| `direct_messaging.max_conversations` | `POLICY_DIRECT_MESSAGING_MAX_CONVERSATIONS` | `1000` |

## favorites

| Policy key | Environment variable | Template default |
|---|---|---|
| `favorites.max_items` | `POLICY_FAVORITES_MAX_ITEMS` | `1000` |
| `favorites.product_id_max_length` | `POLICY_FAVORITES_PRODUCT_ID_MAX_LENGTH` | `255` |

## features

| Policy key | Environment variable | Template default |
|---|---|---|
| `features.google_login` | `POLICY_FEATURES_GOOGLE_LOGIN` | `false` |
| `features.facebook_login` | `POLICY_FEATURES_FACEBOOK_LOGIN` | `false` |
| `features.online_payments` | `POLICY_FEATURES_ONLINE_PAYMENTS` | `false` |
| `features.auctions` | `POLICY_FEATURES_AUCTIONS` | `false` |
| `features.grade_prediction` | `POLICY_FEATURES_GRADE_PREDICTION` | `false` |

## fuzcake_delivery

| Policy key | Environment variable | Template default |
|---|---|---|
| `fuzcake_delivery.enabled` | `POLICY_FUZCAKE_DELIVERY_ENABLED` | `false` |
| `fuzcake_delivery.page_size` | `POLICY_FUZCAKE_DELIVERY_PAGE_SIZE` | `20` |
| `fuzcake_delivery.max_requests` | `POLICY_FUZCAKE_DELIVERY_MAX_REQUESTS` | `20` |
| `fuzcake_delivery.max_events` | `POLICY_FUZCAKE_DELIVERY_MAX_EVENTS` | `100` |
| `fuzcake_delivery.base_fee_vnd` | `POLICY_FUZCAKE_DELIVERY_BASE_FEE_VND` | `20000` |
| `fuzcake_delivery.additional_item_fee_vnd` | `POLICY_FUZCAKE_DELIVERY_ADDITIONAL_ITEM_FEE_VND` | `1000` |
| `fuzcake_delivery.max_fee_vnd` | `POLICY_FUZCAKE_DELIVERY_MAX_FEE_VND` | `1000000` |

## grading

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading.retention_policy_approved` | `POLICY_GRADING_RETENTION_POLICY_APPROVED` | `false` |

## grading_batches

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_batches.enabled` | `POLICY_GRADING_BATCHES_ENABLED` | `false` |
| `grading_batches.minimum_cards` | `POLICY_GRADING_BATCHES_MINIMUM_CARDS` | `1` |
| `grading_batches.max_cards` | `POLICY_GRADING_BATCHES_MAX_CARDS` | `200` |
| `grading_batches.max_submissions` | `POLICY_GRADING_BATCHES_MAX_SUBMISSIONS` | `20` |
| `grading_batches.page_size` | `POLICY_GRADING_BATCHES_PAGE_SIZE` | `20` |
| `grading_batches.text_max_length` | `POLICY_GRADING_BATCHES_TEXT_MAX_LENGTH` | `2000` |
| `grading_batches.lookback_days` | `POLICY_GRADING_BATCHES_LOOKBACK_DAYS` | `30` |
| `grading_batches.max_proofs` | `POLICY_GRADING_BATCHES_MAX_PROOFS` | `10` |
| `grading_batches.proof_total_max_bytes` | `POLICY_GRADING_BATCHES_PROOF_TOTAL_MAX_BYTES` | `8388608` |
| `grading_batches.image_input_max_bytes` | `POLICY_GRADING_BATCHES_IMAGE_INPUT_MAX_BYTES` | `1048576` |
| `grading_batches.image_max_pixels` | `POLICY_GRADING_BATCHES_IMAGE_MAX_PIXELS` | `16000000` |
| `grading_batches.image_max_side` | `POLICY_GRADING_BATCHES_IMAGE_MAX_SIDE` | `1200` |
| `grading_batches.image_max_bytes` | `POLICY_GRADING_BATCHES_IMAGE_MAX_BYTES` | `262144` |

## grading_cases

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_cases.enabled` | `POLICY_GRADING_CASES_ENABLED` | `false` |
| `grading_cases.details_max_length` | `POLICY_GRADING_CASES_DETAILS_MAX_LENGTH` | `3000` |
| `grading_cases.message_max_length` | `POLICY_GRADING_CASES_MESSAGE_MAX_LENGTH` | `1000` |
| `grading_cases.page_size` | `POLICY_GRADING_CASES_PAGE_SIZE` | `20` |
| `grading_cases.max_open_cases` | `POLICY_GRADING_CASES_MAX_OPEN_CASES` | `5` |
| `grading_cases.cases_per_window` | `POLICY_GRADING_CASES_CASES_PER_WINDOW` | `5` |
| `grading_cases.messages_per_window` | `POLICY_GRADING_CASES_MESSAGES_PER_WINDOW` | `20` |
| `grading_cases.max_updates` | `POLICY_GRADING_CASES_MAX_UPDATES` | `100` |
| `grading_cases.window_seconds` | `POLICY_GRADING_CASES_WINDOW_SECONDS` | `3600` |
| `grading_cases.closed_retention_days` | `POLICY_GRADING_CASES_CLOSED_RETENTION_DAYS` | `365` |
| `grading_cases.max_followup_days` | `POLICY_GRADING_CASES_MAX_FOLLOWUP_DAYS` | `30` |

## grading_guide

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_guide.enabled` | `POLICY_GRADING_GUIDE_ENABLED` | `true` |
| `grading_guide.text_max_length` | `POLICY_GRADING_GUIDE_TEXT_MAX_LENGTH` | `2000` |
| `grading_guide.page_size` | `POLICY_GRADING_GUIDE_PAGE_SIZE` | `20` |
| `grading_guide.max_compare` | `POLICY_GRADING_GUIDE_MAX_COMPARE` | `5` |
| `grading_guide.max_cards` | `POLICY_GRADING_GUIDE_MAX_CARDS` | `100` |
| `grading_guide.max_validity_days` | `POLICY_GRADING_GUIDE_MAX_VALIDITY_DAYS` | `90` |
| `grading_guide.currencies` | `POLICY_GRADING_GUIDE_CURRENCIES` | `VND,USD,EUR` |

## grading_journey

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_journey.enabled` | `POLICY_GRADING_JOURNEY_ENABLED` | `false` |
| `grading_journey.fuzcake_delegation_enabled` | `POLICY_GRADING_JOURNEY_FUZCAKE_DELEGATION_ENABLED` | `false` |
| `grading_journey.page_size` | `POLICY_GRADING_JOURNEY_PAGE_SIZE` | `20` |
| `grading_journey.max_events` | `POLICY_GRADING_JOURNEY_MAX_EVENTS` | `500` |
| `grading_journey.max_affected` | `POLICY_GRADING_JOURNEY_MAX_AFFECTED` | `50` |
| `grading_journey.lookback_days` | `POLICY_GRADING_JOURNEY_LOOKBACK_DAYS` | `365` |
| `grading_journey.text_max_length` | `POLICY_GRADING_JOURNEY_TEXT_MAX_LENGTH` | `2000` |
| `grading_journey.detail_retention_days` | `POLICY_GRADING_JOURNEY_DETAIL_RETENTION_DAYS` | `365` |
| `grading_journey.cleanup_batch_size` | `POLICY_GRADING_JOURNEY_CLEANUP_BATCH_SIZE` | `100` |

## grading_listings

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_listings.enabled` | `POLICY_GRADING_LISTINGS_ENABLED` | `false` |
| `grading_listings.terms_version` | `POLICY_GRADING_LISTINGS_TERMS_VERSION` | `grading-listing-v1` |
| `grading_listings.terms` | `POLICY_GRADING_LISTINGS_TERMS` | `Approval creates an unpublished local draft with the card name, reported grade and certificate reference. Catalog synchronization and publication require separate authorized actions. No stock, fees or certificate authenticity are verified by this request.` |
| `grading_listings.max_requests_per_owner` | `POLICY_GRADING_LISTINGS_MAX_REQUESTS_PER_OWNER` | `200` |
| `grading_listings.max_requests_per_card` | `POLICY_GRADING_LISTINGS_MAX_REQUESTS_PER_CARD` | `10` |
| `grading_listings.page_size` | `POLICY_GRADING_LISTINGS_PAGE_SIZE` | `20` |
| `grading_listings.message_max_length` | `POLICY_GRADING_LISTINGS_MESSAGE_MAX_LENGTH` | `1000` |
| `grading_listings.closed_retention_days` | `POLICY_GRADING_LISTINGS_CLOSED_RETENTION_DAYS` | `365` |
| `grading_listings.cleanup_batch_size` | `POLICY_GRADING_LISTINGS_CLEANUP_BATCH_SIZE` | `50` |

## grading_receipts

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_receipts.enabled` | `POLICY_GRADING_RECEIPTS_ENABLED` | `false` |
| `grading_receipts.max_cards` | `POLICY_GRADING_RECEIPTS_MAX_CARDS` | `30` |
| `grading_receipts.max_images` | `POLICY_GRADING_RECEIPTS_MAX_IMAGES` | `96` |
| `grading_receipts.max_versions` | `POLICY_GRADING_RECEIPTS_MAX_VERSIONS` | `10` |
| `grading_receipts.text_max_length` | `POLICY_GRADING_RECEIPTS_TEXT_MAX_LENGTH` | `1000` |
| `grading_receipts.receipt_lookback_days` | `POLICY_GRADING_RECEIPTS_RECEIPT_LOOKBACK_DAYS` | `30` |
| `grading_receipts.image_input_max_bytes` | `POLICY_GRADING_RECEIPTS_IMAGE_INPUT_MAX_BYTES` | `1048576` |
| `grading_receipts.image_max_pixels` | `POLICY_GRADING_RECEIPTS_IMAGE_MAX_PIXELS` | `16000000` |
| `grading_receipts.image_max_side` | `POLICY_GRADING_RECEIPTS_IMAGE_MAX_SIDE` | `1200` |
| `grading_receipts.image_max_bytes` | `POLICY_GRADING_RECEIPTS_IMAGE_MAX_BYTES` | `262144` |
| `grading_receipts.submission_max_bytes` | `POLICY_GRADING_RECEIPTS_SUBMISSION_MAX_BYTES` | `16777216` |

## grading_results

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_results.enabled` | `POLICY_GRADING_RESULTS_ENABLED` | `false` |
| `grading_results.manual_enabled` | `POLICY_GRADING_RESULTS_MANUAL_ENABLED` | `false` |
| `grading_results.max_cards` | `POLICY_GRADING_RESULTS_MAX_CARDS` | `100` |
| `grading_results.max_versions` | `POLICY_GRADING_RESULTS_MAX_VERSIONS` | `10` |
| `grading_results.text_max_length` | `POLICY_GRADING_RESULTS_TEXT_MAX_LENGTH` | `1000` |
| `grading_results.grade_max_length` | `POLICY_GRADING_RESULTS_GRADE_MAX_LENGTH` | `40` |
| `grading_results.certificate_max_length` | `POLICY_GRADING_RESULTS_CERTIFICATE_MAX_LENGTH` | `100` |
| `grading_results.lookback_days` | `POLICY_GRADING_RESULTS_LOOKBACK_DAYS` | `365` |

## grading_return_batches

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_return_batches.enabled` | `POLICY_GRADING_RETURN_BATCHES_ENABLED` | `true` |
| `grading_return_batches.page_size` | `POLICY_GRADING_RETURN_BATCHES_PAGE_SIZE` | `20` |
| `grading_return_batches.max_events` | `POLICY_GRADING_RETURN_BATCHES_MAX_EVENTS` | `100` |
| `grading_return_batches.closed_retention_days` | `POLICY_GRADING_RETURN_BATCHES_CLOSED_RETENTION_DAYS` | `90` |
| `grading_return_batches.message_max_length` | `POLICY_GRADING_RETURN_BATCHES_MESSAGE_MAX_LENGTH` | `2000` |

## grading_returns

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_returns.enabled` | `POLICY_GRADING_RETURNS_ENABLED` | `false` |
| `grading_returns.page_size` | `POLICY_GRADING_RETURNS_PAGE_SIZE` | `20` |
| `grading_returns.max_requests_per_submission` | `POLICY_GRADING_RETURNS_MAX_REQUESTS_PER_SUBMISSION` | `10` |
| `grading_returns.max_events` | `POLICY_GRADING_RETURNS_MAX_EVENTS` | `30` |
| `grading_returns.message_max_length` | `POLICY_GRADING_RETURNS_MESSAGE_MAX_LENGTH` | `1000` |
| `grading_returns.closed_retention_days` | `POLICY_GRADING_RETURNS_CLOSED_RETENTION_DAYS` | `90` |
| `grading_returns.cleanup_batch_size` | `POLICY_GRADING_RETURNS_CLEANUP_BATCH_SIZE` | `100` |

## grading_submissions

| Policy key | Environment variable | Template default |
|---|---|---|
| `grading_submissions.enabled` | `POLICY_GRADING_SUBMISSIONS_ENABLED` | `false` |
| `grading_submissions.terms_version` | `POLICY_GRADING_SUBMISSIONS_TERMS_VERSION` | `intake-v1` |
| `grading_submissions.intake_instructions` | `POLICY_GRADING_SUBMISSIONS_INTAKE_INSTRUCTIONS` | `` |
| `grading_submissions.responsibility_notice` | `POLICY_GRADING_SUBMISSIONS_RESPONSIBILITY_NOTICE` | `` |
| `grading_submissions.max_cards` | `POLICY_GRADING_SUBMISSIONS_MAX_CARDS` | `30` |
| `grading_submissions.max_open_submissions` | `POLICY_GRADING_SUBMISSIONS_MAX_OPEN_SUBMISSIONS` | `5` |
| `grading_submissions.submissions_per_window` | `POLICY_GRADING_SUBMISSIONS_SUBMISSIONS_PER_WINDOW` | `5` |
| `grading_submissions.window_seconds` | `POLICY_GRADING_SUBMISSIONS_WINDOW_SECONDS` | `3600` |
| `grading_submissions.page_size` | `POLICY_GRADING_SUBMISSIONS_PAGE_SIZE` | `20` |
| `grading_submissions.message_max_length` | `POLICY_GRADING_SUBMISSIONS_MESSAGE_MAX_LENGTH` | `1000` |

## identity_images

| Policy key | Environment variable | Template default |
|---|---|---|
| `identity_images.uploads_enabled` | `POLICY_IDENTITY_IMAGES_UPLOADS_ENABLED` | `false` |
| `identity_images.max_images` | `POLICY_IDENTITY_IMAGES_MAX_IMAGES` | `20` |
| `identity_images.submission_max_bytes` | `POLICY_IDENTITY_IMAGES_SUBMISSION_MAX_BYTES` | `4194304` |
| `identity_images.image_input_max_bytes` | `POLICY_IDENTITY_IMAGES_INPUT_MAX_BYTES` | `1048576` |
| `identity_images.image_max_pixels` | `POLICY_IDENTITY_IMAGES_MAX_PIXELS` | `16000000` |
| `identity_images.image_max_side` | `POLICY_IDENTITY_IMAGES_MAX_SIDE` | `1600` |
| `identity_images.image_max_bytes` | `POLICY_IDENTITY_IMAGES_MAX_BYTES` | `524288` |

## identity_review

| Policy key | Environment variable | Template default |
|---|---|---|
| `identity_review.enabled` | `POLICY_IDENTITY_REVIEW_ENABLED` | `false` |
| `identity_review.page_size` | `POLICY_IDENTITY_REVIEW_PAGE_SIZE` | `20` |
| `identity_review.max_submissions_per_user` | `POLICY_IDENTITY_REVIEW_MAX_SUBMISSIONS_PER_USER` | `10` |
| `identity_review.max_updates` | `POLICY_IDENTITY_REVIEW_MAX_UPDATES` | `20` |
| `identity_review.retention_days` | `POLICY_IDENTITY_REVIEW_RETENTION_DAYS` | `90` |
| `identity_review.cleanup_batch_size` | `POLICY_IDENTITY_REVIEW_CLEANUP_BATCH_SIZE` | `100` |
| `identity_review.message_max_length` | `POLICY_IDENTITY_REVIEW_MESSAGE_MAX_LENGTH` | `1000` |

## manual_operations

| Policy key | Environment variable | Template default |
|---|---|---|
| `manual_operations.enabled` | `POLICY_MANUAL_OPERATIONS_ENABLED` | `false` |

## marketplace_auctions

| Policy key | Environment variable | Template default |
|---|---|---|
| `marketplace_auctions.enabled` | `POLICY_MARKETPLACE_AUCTIONS_ENABLED` | `true` |
| `marketplace_auctions.page_size` | `POLICY_MARKETPLACE_AUCTIONS_PAGE_SIZE` | `25` |
| `marketplace_auctions.batch_size` | `POLICY_MARKETPLACE_AUCTIONS_BATCH_SIZE` | `50` |
| `marketplace_auctions.evidence_max_length` | `POLICY_MARKETPLACE_AUCTIONS_EVIDENCE_MAX_LENGTH` | `10000` |
| `marketplace_auctions.evidence_max_count` | `POLICY_MARKETPLACE_AUCTIONS_EVIDENCE_MAX_COUNT` | `100` |
| `marketplace_auctions.review_reason_max_length` | `POLICY_MARKETPLACE_AUCTIONS_REVIEW_REASON_MAX_LENGTH` | `2000` |

## moderation

| Policy key | Environment variable | Template default |
|---|---|---|
| `moderation.enabled` | `POLICY_MODERATION_ENABLED` | `true` |
| `moderation.certificate_reports_enabled` | `POLICY_MODERATION_CERTIFICATE_REPORTS_ENABLED` | `false` |
| `moderation.proposal_reports_enabled` | `POLICY_MODERATION_PROPOSAL_REPORTS_ENABLED` | `false` |
| `moderation.details_max_length` | `POLICY_MODERATION_DETAILS_MAX_LENGTH` | `2000` |
| `moderation.reports_per_window` | `POLICY_MODERATION_REPORTS_PER_WINDOW` | `5` |
| `moderation.window_seconds` | `POLICY_MODERATION_WINDOW_SECONDS` | `3600` |
| `moderation.retention_days` | `POLICY_MODERATION_RETENTION_DAYS` | `180` |

## multi_shop

| Policy key | Environment variable | Template default |
|---|---|---|
| `multi_shop.enabled` | `POLICY_MULTI_SHOP_ENABLED` | `false` |
| `multi_shop.max_shops` | `POLICY_MULTI_SHOP_MAX_SHOPS` | `20` |
| `multi_shop.quote_minutes` | `POLICY_MULTI_SHOP_QUOTE_MINUTES` | `15` |
| `multi_shop.terms_version` | `POLICY_MULTI_SHOP_TERMS_VERSION` | `11.0.0` |
| `multi_shop.instructions` | `POLICY_MULTI_SHOP_INSTRUCTIONS` | `"One native order may contain several shops. Review each shop's allocated merchandise and native shipping, delivery agreement and payment before confirming. Each shop is delivered and settled separately. External carrier fees are paid as agreed and are not added to this quote. Whole-order cancellation requires all affected parties; physical returns or refunds after payout use a separate process."` |

## notifications

| Policy key | Environment variable | Template default |
|---|---|---|
| `notifications.enabled` | `POLICY_NOTIFICATIONS_ENABLED` | `true` |

## order_cancellations

| Policy key | Environment variable | Template default |
|---|---|---|
| `order_cancellations.enabled` | `POLICY_ORDER_CANCELLATIONS_ENABLED` | `true` |
| `order_cancellations.execution_enabled` | `POLICY_ORDER_CANCELLATIONS_EXECUTION_ENABLED` | `false` |
| `order_cancellations.seller_execution_enabled` | `POLICY_ORDER_CANCELLATIONS_SELLER_EXECUTION_ENABLED` | `false` |
| `order_cancellations.page_size` | `POLICY_ORDER_CANCELLATIONS_PAGE_SIZE` | `20` |
| `order_cancellations.message_max_length` | `POLICY_ORDER_CANCELLATIONS_MESSAGE_MAX_LENGTH` | `1000` |
| `order_cancellations.max_open_requests` | `POLICY_ORDER_CANCELLATIONS_MAX_OPEN_REQUESTS` | `10` |
| `order_cancellations.max_requests_per_order` | `POLICY_ORDER_CANCELLATIONS_MAX_REQUESTS_PER_ORDER` | `5` |
| `order_cancellations.max_admin_updates` | `POLICY_ORDER_CANCELLATIONS_MAX_ADMIN_UPDATES` | `30` |
| `order_cancellations.closed_retention_days` | `POLICY_ORDER_CANCELLATIONS_CLOSED_RETENTION_DAYS` | `30` |
| `order_cancellations.cleanup_batch_size` | `POLICY_ORDER_CANCELLATIONS_CLEANUP_BATCH_SIZE` | `200` |

## order_governance

| Policy key | Environment variable | Template default |
|---|---|---|
| `order_governance.enabled` | `POLICY_ORDER_GOVERNANCE_ENABLED` | `true` |
| `order_governance.held_transfer_enabled` | `POLICY_ORDER_GOVERNANCE_HELD_TRANSFER_ENABLED` | `false` |
| `order_governance.page_size` | `POLICY_ORDER_GOVERNANCE_PAGE_SIZE` | `20` |
| `order_governance.message_max_length` | `POLICY_ORDER_GOVERNANCE_MESSAGE_MAX_LENGTH` | `3000` |
| `order_governance.max_cases_per_order` | `POLICY_ORDER_GOVERNANCE_MAX_CASES_PER_ORDER` | `20` |
| `order_governance.max_events_per_order` | `POLICY_ORDER_GOVERNANCE_MAX_EVENTS_PER_ORDER` | `200` |
| `order_governance.transfer_instructions` | `POLICY_ORDER_GOVERNANCE_TRANSFER_INSTRUCTIONS` | `Use only the payment instructions supplied by the authorized platform operator. Funds are recorded as held only after verification; no automatic bank transfer is performed.` |

## orders

| Policy key | Environment variable | Template default |
|---|---|---|
| `orders.cod_enabled` | `POLICY_ORDERS_COD_ENABLED` | `false` |
| `orders.history_enabled` | `POLICY_ORDERS_HISTORY_ENABLED` | `true` |
| `orders.page_size` | `POLICY_ORDERS_PAGE_SIZE` | `20` |
| `orders.max_order_lines` | `POLICY_ORDERS_MAX_ORDER_LINES` | `100` |
| `orders.terms_version` | `POLICY_ORDERS_TERMS_VERSION` | `cod-v1` |
| `orders.cod_instructions` | `POLICY_ORDERS_COD_INSTRUCTIONS` | `` |
| `orders.delivery_enabled` | `POLICY_ORDERS_DELIVERY_ENABLED` | `true` |
| `orders.receipt_enabled` | `POLICY_ORDERS_RECEIPT_ENABLED` | `true` |
| `orders.max_shipments` | `POLICY_ORDERS_MAX_SHIPMENTS` | `50` |
| `orders.tracking_max_length` | `POLICY_ORDERS_TRACKING_MAX_LENGTH` | `255` |

## payment_overview

| Policy key | Environment variable | Template default |
|---|---|---|
| `payment_overview.enabled` | `POLICY_PAYMENT_OVERVIEW_ENABLED` | `true` |
| `payment_overview.max_snapshot_age_seconds` | `POLICY_PAYMENT_OVERVIEW_MAX_SNAPSHOT_AGE_SECONDS` | `300` |
| `payment_overview.max_sandbox_attempts` | `POLICY_PAYMENT_OVERVIEW_MAX_SANDBOX_ATTEMPTS` | `100` |

## phone_demo

| Policy key | Environment variable | Template default |
|---|---|---|
| `phone_demo.enabled` | `POLICY_PHONE_DEMO_ENABLED` | `false` |
| `phone_demo.digits` | `POLICY_PHONE_DEMO_DIGITS` | `6` |
| `phone_demo.code_seconds` | `POLICY_PHONE_DEMO_CODE_SECONDS` | `300` |
| `phone_demo.proof_seconds` | `POLICY_PHONE_DEMO_PROOF_SECONDS` | `86400` |
| `phone_demo.max_attempts` | `POLICY_PHONE_DEMO_MAX_ATTEMPTS` | `5` |
| `phone_demo.cooldown_seconds` | `POLICY_PHONE_DEMO_COOLDOWN_SECONDS` | `60` |
| `phone_demo.requests_per_window` | `POLICY_PHONE_DEMO_REQUESTS_PER_WINDOW` | `5` |
| `phone_demo.window_seconds` | `POLICY_PHONE_DEMO_WINDOW_SECONDS` | `3600` |
| `phone_demo.max_challenges_per_user` | `POLICY_PHONE_DEMO_MAX_CHALLENGES_PER_USER` | `100` |
| `phone_demo.retention_days` | `POLICY_PHONE_DEMO_RETENTION_DAYS` | `1` |
| `phone_demo.cleanup_batch_size` | `POLICY_PHONE_DEMO_CLEANUP_BATCH_SIZE` | `200` |

## product_reviews

| Policy key | Environment variable | Template default |
|---|---|---|
| `product_reviews.enabled` | `POLICY_PRODUCT_REVIEWS_ENABLED` | `true` |
| `product_reviews.page_size` | `POLICY_PRODUCT_REVIEWS_PAGE_SIZE` | `10` |
| `product_reviews.body_max_length` | `POLICY_PRODUCT_REVIEWS_BODY_MAX_LENGTH` | `5000` |
| `product_reviews.reply_max_length` | `POLICY_PRODUCT_REVIEWS_REPLY_MAX_LENGTH` | `5000` |
| `product_reviews.max_events` | `POLICY_PRODUCT_REVIEWS_MAX_EVENTS` | `100` |

## products

| Policy key | Environment variable | Template default |
|---|---|---|
| `products.name_max_length` | `POLICY_PRODUCTS_NAME_MAX_LENGTH` | `200` |
| `products.description_max_length` | `POLICY_PRODUCTS_DESCRIPTION_MAX_LENGTH` | `10000` |
| `products.max_tags` | `POLICY_PRODUCTS_MAX_TAGS` | `20` |
| `products.tag_max_length` | `POLICY_PRODUCTS_TAG_MAX_LENGTH` | `32` |
| `products.default_kind` | `POLICY_PRODUCTS_DEFAULT_KIND` | `SINGLE` |
| `products.default_condition` | `POLICY_PRODUCTS_DEFAULT_CONDITION` | `NEAR_MINT` |
| `products.default_language` | `POLICY_PRODUCTS_DEFAULT_LANGUAGE` | `ENGLISH` |
| `products.seller_publication` | `POLICY_PRODUCTS_SELLER_PUBLICATION` | `APPROVAL_REQUIRED` |
| `products.track_inventory` | `POLICY_PRODUCTS_TRACK_INVENTORY` | `true` |
| `products.warehouse_ids` | `POLICY_PRODUCTS_WAREHOUSE_IDS` | `` |
| `products.max_stock` | `POLICY_PRODUCTS_MAX_STOCK` | `100000` |
| `products.max_images` | `POLICY_PRODUCTS_MAX_IMAGES` | `10` |
| `products.image_max_bytes` | `POLICY_PRODUCTS_IMAGE_MAX_BYTES` | `1048576` |

## reporting

| Policy key | Environment variable | Template default |
|---|---|---|
| `reporting.enabled` | `POLICY_REPORTING_ENABLED` | `true` |
| `reporting.max_days` | `POLICY_REPORTING_MAX_DAYS` | `366` |
| `reporting.max_orders` | `POLICY_REPORTING_MAX_ORDERS` | `2000` |
| `reporting.max_snapshot_age_hours` | `POLICY_REPORTING_MAX_SNAPSHOT_AGE_HOURS` | `24` |
| `reporting.time_zone` | `POLICY_REPORTING_TIME_ZONE` | `Asia/Ho_Chi_Minh` |

## seller_delivery

| Policy key | Environment variable | Template default |
|---|---|---|
| `seller_delivery.enabled` | `POLICY_SELLER_DELIVERY_ENABLED` | `false` |

## seller_orders

| Policy key | Environment variable | Template default |
|---|---|---|
| `seller_orders.enabled` | `POLICY_SELLER_ORDERS_ENABLED` | `true` |
| `seller_orders.page_size` | `POLICY_SELLER_ORDERS_PAGE_SIZE` | `20` |
| `seller_orders.max_lines` | `POLICY_SELLER_ORDERS_MAX_LINES` | `100` |
| `seller_orders.message_max_length` | `POLICY_SELLER_ORDERS_MESSAGE_MAX_LENGTH` | `1000` |

## seller_reviews

| Policy key | Environment variable | Template default |
|---|---|---|
| `seller_reviews.enabled` | `POLICY_SELLER_REVIEWS_ENABLED` | `true` |
| `seller_reviews.body_max_length` | `POLICY_SELLER_REVIEWS_BODY_MAX_LENGTH` | `1000` |
| `seller_reviews.page_size` | `POLICY_SELLER_REVIEWS_PAGE_SIZE` | `20` |
| `seller_reviews.max_updates` | `POLICY_SELLER_REVIEWS_MAX_UPDATES` | `30` |

## stores

| Policy key | Environment variable | Template default |
|---|---|---|
| `stores.name_max_length` | `POLICY_STORES_NAME_MAX_LENGTH` | `150` |
| `stores.text_max_length` | `POLICY_STORES_TEXT_MAX_LENGTH` | `10000` |
| `stores.logo_uploads_enabled` | `POLICY_STORES_LOGO_UPLOADS_ENABLED` | `true` |
| `stores.logo_input_max_bytes` | `POLICY_STORES_LOGO_INPUT_MAX_BYTES` | `1048576` |
| `stores.logo_max_pixels` | `POLICY_STORES_LOGO_MAX_PIXELS` | `16000000` |
| `stores.logo_max_side` | `POLICY_STORES_LOGO_MAX_SIDE` | `512` |
| `stores.logo_max_bytes` | `POLICY_STORES_LOGO_MAX_BYTES` | `262144` |
| `stores.logo_alt_max_length` | `POLICY_STORES_LOGO_ALT_MAX_LENGTH` | `180` |
| `stores.status_updates_enabled` | `POLICY_STORES_STATUS_UPDATES_ENABLED` | `true` |
| `stores.status_retention_days` | `POLICY_STORES_STATUS_RETENTION_DAYS` | `180` |
| `stores.status_updates_per_window` | `POLICY_STORES_STATUS_UPDATES_PER_WINDOW` | `100` |
| `stores.status_window_seconds` | `POLICY_STORES_STATUS_WINDOW_SECONDS` | `3600` |
| `stores.onboarding_retention_days` | `POLICY_STORES_ONBOARDING_RETENTION_DAYS` | `180` |
| `stores.onboarding_reviews_per_window` | `POLICY_STORES_ONBOARDING_REVIEWS_PER_WINDOW` | `100` |
| `stores.onboarding_window_seconds` | `POLICY_STORES_ONBOARDING_WINDOW_SECONDS` | `3600` |

## version

| Policy key | Environment variable | Template default |
|---|---|---|
| `version` | `POLICY_VERSION` | `1` |

## vnpay_sandbox

| Policy key | Environment variable | Template default |
|---|---|---|
| `vnpay_sandbox.enabled` | `POLICY_VNPAY_SANDBOX_ENABLED` | `false` |
| `vnpay_sandbox.gateway_url` | `POLICY_VNPAY_SANDBOX_GATEWAY_URL` | `https://sandbox.vnpayment.vn/paymentv2/vpcpay.html` |
| `vnpay_sandbox.return_url` | `POLICY_VNPAY_SANDBOX_RETURN_URL` | `https://example.invalid/api/payments/vnpay-sandbox/return/` |
| `vnpay_sandbox.expiry_minutes` | `POLICY_VNPAY_SANDBOX_EXPIRY_MINUTES` | `15` |
| `vnpay_sandbox.max_attempts` | `POLICY_VNPAY_SANDBOX_MAX_ATTEMPTS` | `5` |
| `vnpay_sandbox.max_amount` | `POLICY_VNPAY_SANDBOX_MAX_AMOUNT` | `9999999999` |
| `vnpay_sandbox.max_callback_bytes` | `POLICY_VNPAY_SANDBOX_MAX_CALLBACK_BYTES` | `8192` |

## wallet_payments

| Policy key | Environment variable | Template default |
|---|---|---|
| `wallet_payments.enabled` | `POLICY_WALLET_PAYMENTS_ENABLED` | `false` |
| `wallet_payments.auto_release_enabled` | `POLICY_WALLET_PAYMENTS_AUTO_RELEASE_ENABLED` | `false` |
| `wallet_payments.release_days` | `POLICY_WALLET_PAYMENTS_RELEASE_DAYS` | `7` |
| `wallet_payments.max_amount_vnd` | `POLICY_WALLET_PAYMENTS_MAX_AMOUNT_VND` | `100000000` |
| `wallet_payments.page_size` | `POLICY_WALLET_PAYMENTS_PAGE_SIZE` | `20` |
| `wallet_payments.batch_size` | `POLICY_WALLET_PAYMENTS_BATCH_SIZE` | `20` |
| `wallet_payments.terms_version` | `POLICY_WALLET_PAYMENTS_TERMS_VERSION` | `5.0.0` |
| `wallet_payments.instructions` | `POLICY_WALLET_PAYMENTS_INSTRUCTIONS` | `Fuzcake purchases use test credits, not bank funds. The order amount is reserved before placement. It stays reserved while the placement result is unclear. Credits are returned after a verified, mutually agreed cancellation, or transferred to the original seller when you confirm receipt or the disclosed delivery waiting period ends without an open dispute. Carrier charges are paid separately under the agreed delivery terms.` |

## warehouse

| Policy key | Environment variable | Template default |
|---|---|---|
| `warehouse.enabled` | `POLICY_WAREHOUSE_ENABLED` | `false` |
| `warehouse.terms_version` | `POLICY_WAREHOUSE_TERMS_VERSION` | `storage-v1` |
| `warehouse.terms` | `POLICY_WAREHOUSE_TERMS` | `Daily rate covers the whole submission. Storage starts only after operator receipt. Only explicitly accepted periods have agreed fees. No automatic overdue fees or payment collection.` |
| `warehouse.initial_days` | `POLICY_WAREHOUSE_INITIAL_DAYS` | `30` |
| `warehouse.free_days` | `POLICY_WAREHOUSE_FREE_DAYS` | `30` |
| `warehouse.daily_fee_vnd` | `POLICY_WAREHOUSE_DAILY_FEE_VND` | `0` |
| `warehouse.daily_fee_usd` | `POLICY_WAREHOUSE_DAILY_FEE_USD` | `0.00` |
| `warehouse.daily_fee_eur` | `POLICY_WAREHOUSE_DAILY_FEE_EUR` | `0.00` |
| `warehouse.max_extension_days` | `POLICY_WAREHOUSE_MAX_EXTENSION_DAYS` | `365` |
| `warehouse.max_total_days` | `POLICY_WAREHOUSE_MAX_TOTAL_DAYS` | `3650` |
| `warehouse.max_extensions` | `POLICY_WAREHOUSE_MAX_EXTENSIONS` | `10` |
| `warehouse.max_events` | `POLICY_WAREHOUSE_MAX_EVENTS` | `100` |
| `warehouse.max_holdings_per_owner` | `POLICY_WAREHOUSE_MAX_HOLDINGS_PER_OWNER` | `20` |
| `warehouse.max_cards` | `POLICY_WAREHOUSE_MAX_CARDS` | `100` |
| `warehouse.page_size` | `POLICY_WAREHOUSE_PAGE_SIZE` | `20` |
| `warehouse.closed_retention_days` | `POLICY_WAREHOUSE_CLOSED_RETENTION_DAYS` | `365` |
| `warehouse.cleanup_batch_size` | `POLICY_WAREHOUSE_CLEANUP_BATCH_SIZE` | `50` |
| `warehouse.message_max_length` | `POLICY_WAREHOUSE_MESSAGE_MAX_LENGTH` | `1000` |
| `warehouse.location_max_length` | `POLICY_WAREHOUSE_LOCATION_MAX_LENGTH` | `200` |

[🧭 Navigation](../NAVIGATION.md)
