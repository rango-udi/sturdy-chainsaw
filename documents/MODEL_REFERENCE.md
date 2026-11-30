[🧭 Navigation](../NAVIGATION.md)

# Local data model reference

Storage objects are not public API contracts. Knowing a primary key grants no access. Native Saleor references are private capabilities; never write Saleor tables through the application ORM. Constraints and permissions are generated from models; deploy schema changes through migrations.

## accounts.AccountStatusEvent

Minimal administrative history; no free text, contacts or request payload.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `target` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `previous_active` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `active` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=30 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## accounts.Address

Private address-book entry; checkout addresses remain owned by Saleor.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `label` | `CharField` | False / True | `NOT_PROVIDED` | max_length=80 |  |
| `recipient` | `CharField` | False / False | `NOT_PROVIDED` | max_length=150 |  |
| `phone_number` | `CharField` | False / True | `NOT_PROVIDED` | max_length=16 |  |
| `company` | `CharField` | False / True | `NOT_PROVIDED` | max_length=150 |  |
| `street_line1` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `street_line2` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `city` | `CharField` | False / False | `NOT_PROVIDED` | max_length=120 |  |
| `district` | `CharField` | False / True | `NOT_PROVIDED` | max_length=120 |  |
| `region` | `CharField` | False / True | `NOT_PROVIDED` | max_length=120 |  |
| `postal_code` | `CharField` | False / True | `NOT_PROVIDED` | max_length=30 |  |
| `country` | `CharField` | False / False | `NOT_PROVIDED` | max_length=2 |  |
| `delivery_note` | `CharField` | False / True | `NOT_PROVIDED` | max_length=500 |  |
| `is_default` | `BooleanField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `address_one_default_per_user`: `{'name': 'address_one_default_per_user', 'fields': ('user',), 'condition': <Q: (AND: ('is_default', True))>}`

## accounts.ContactToken

Single-use hashed proof, bound to a user, purpose and email snapshot.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `purpose` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `contact` | `CharField` | False / False | `NOT_PROVIDED` | max_length=254 |  |
| `expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `consumed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## accounts.DemoPhoneChallenge

Owner-only simulated SMS challenge; no plaintext OTP or real phone-verification privilege.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `phone_snapshot` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `security_stamp` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `key_tag` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `code_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `digits` | `PositiveSmallIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `max_attempts` | `PositiveSmallIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `attempts` | `PositiveSmallIntegerField` | False / False | `` |  |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=16 |  |
| `expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `verified_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `demo_phone_owner_reference`: `{'name': 'demo_phone_owner_reference', 'fields': ('user', 'client_reference')}`
- `demo_phone_one_pending`: `{'name': 'demo_phone_one_pending', 'fields': ('user',), 'condition': <Q: (AND: ('status', 'PENDING'))>}`
- `demo_phone_valid_status`: `{'name': 'demo_phone_valid_status', 'condition': <Q: (AND: ('status__in', ['PENDING', 'VERIFIED', 'LOCKED', 'SUPERSEDED', 'EXPIRED', 'INVALIDATED']))>}`
- `demo_phone_attempt_bound`: `{'name': 'demo_phone_attempt_bound', 'condition': <Q: (AND: ('attempts__lte', F(max_attempts)))>}`

## accounts.DemoPhoneProof

Short-lived simulation result; never consulted by real authentication or recovery policy.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `challenge` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.DemoPhoneChallenge |
| `phone_snapshot` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `verified_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## accounts.IdentityEvidenceContent

Normalized JPEG bytes, excluded from ordinary identity listings and metadata.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `image` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.IdentityEvidenceImage |
| `content` | `BinaryField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## accounts.IdentityEvidenceImage

Private immutable photo attached to an exact identity-reference/version.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.IdentitySubmission |
| `evidence_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=5 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `size` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `identity_image_nonce`: `{'name': 'identity_image_nonce', 'fields': ('submission', 'client_reference')}`
- `identity_image_reference_kind`: `{'name': 'identity_image_reference_kind', 'fields': ('submission', 'evidence_reference', 'kind')}`
- `identity_image_kind`: `{'name': 'identity_image_kind', 'condition': <Q: (AND: ('kind__in', ['FRONT', 'BACK']))>}`

## accounts.IdentitySubmission

Private manual review; never grants authentication or seller privileges.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `request_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `legal_name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=150 |  |
| `country` | `CharField` | False / False | `NOT_PROVIDED` | max_length=2 |  |
| `evidence_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=20 |  |
| `revision` | `PositiveIntegerField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `identity_owner_nonce`: `{'name': 'identity_owner_nonce', 'fields': ('owner', 'client_reference')}`
- `identity_one_open`: `{'name': 'identity_one_open', 'fields': ('owner',), 'condition': <Q: (AND: ('status__in', ['PENDING', 'NEEDS_INFO']))>}`
- `identity_valid_status`: `{'name': 'identity_valid_status', 'condition': <Q: (AND: ('status__in', ['PENDING', 'NEEDS_INFO', 'APPROVED', 'REJECTED', 'WITHDRAWN', 'EXPIRED']))>}`

## accounts.IdentitySubmissionEvent

Immutable submission versions and decisions; deleted with retention cleanup.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.IdentitySubmission |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `request_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `action` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `legal_name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=150 |  |
| `country` | `CharField` | False / False | `NOT_PROVIDED` | max_length=2 |  |
| `evidence_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `identity_event_nonce`: `{'name': 'identity_event_nonce', 'fields': ('submission', 'client_reference')}`
- `identity_event_revision`: `{'name': 'identity_event_revision', 'fields': ('submission', 'revision')}`

## accounts.RateBucket

Database-backed fixed-window budget shared across API processes.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `key` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `count` | `PositiveIntegerField` | False / False | `` |  |  |
| `resets_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## accounts.User

Platform identity; contact verification is independent of registration.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `password` | `CharField` | False / False | `NOT_PROVIDED` | max_length=128 |  |
| `last_login` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `is_superuser` | `BooleanField` | False / False | `` |  |  |
| `first_name` | `CharField` | False / True | `NOT_PROVIDED` | max_length=150 |  |
| `last_name` | `CharField` | False / True | `NOT_PROVIDED` | max_length=150 |  |
| `is_staff` | `BooleanField` | False / False | `` |  |  |
| `is_active` | `BooleanField` | False / False | `True` |  |  |
| `date_joined` | `DateTimeField` | False / False | `now` |  |  |
| `username` | `CharField` | False / False | `NOT_PROVIDED` | max_length=30 |  |
| `email` | `CharField` | True / True | `NOT_PROVIDED` | max_length=254 |  |
| `display_name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=100 |  |
| `phone_number` | `CharField` | True / True | `NOT_PROVIDED` | max_length=16 |  |
| `email_verified` | `BooleanField` | False / False | `` |  |  |
| `phone_verified` | `BooleanField` | False / False | `` |  |  |
| `role` | `CharField` | False / False | `CUSTOMER` | max_length=10; choices=CUSTOMER,SELLER,ADMIN |  |
| `session_version` | `PositiveIntegerField` | False / False | `` |  |  |
| `is_local_admin` | `BooleanField` | False / False | `` |  |  |
| `saleor_user_id` | `CharField` | True / True | `NOT_PROVIDED` | max_length=255 |  |
| `terms_accepted_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `privacy_accepted_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `bio` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `locale` | `CharField` | False / True | `NOT_PROVIDED` | max_length=20 |  |

Permissions: view_platform_accounts: View platform account summaries and status history; view_account_contacts: View private account contact information; manage_account_status: Suspend and reactivate non-administrative accounts; view_identity_submissions: View private manual identity submissions; review_identity_submissions: Review manual identity submissions

- `account_username_ci_unique`: `{'name': 'account_username_ci_unique'}`
- `account_email_ci_unique`: `{'name': 'account_email_ci_unique', 'condition': <Q: (AND: ('email__isnull', False))>}`
- `account_has_contact`: `{'name': 'account_has_contact', 'condition': <Q: (OR: ('email__isnull', False), ('phone_number__isnull', False))>}`
- `account_contacts_not_empty`: `{'name': 'account_contacts_not_empty', 'condition': <Q: (AND: (NOT (AND: ('email', ''))), (NOT (AND: ('phone_number', ''))))>}`

## activity.ActivityEvent

ActivityEvent(id, subject_id, event_id, type, fingerprint, view_id, target_id, page_key, search_text, duration_ms, occurred_at, received_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `subject_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `event_id` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `type` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `fingerprint` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `view_id` | `UUIDField` | True / False | `NOT_PROVIDED` | max_length=32 |  |
| `target_id` | `CharField` | True / False | `NOT_PROVIDED` | max_length=255 |  |
| `page_key` | `CharField` | True / False | `NOT_PROVIDED` | max_length=100 |  |
| `search_text` | `CharField` | True / False | `NOT_PROVIDED` | max_length=200 |  |
| `duration_ms` | `PositiveIntegerField` | True / False | `NOT_PROVIDED` |  |  |
| `occurred_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `received_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `activity_subject_event_unique`: `{'name': 'activity_subject_event_unique', 'fields': ('subject_id', 'event_id')}`

## activity.ActivityNamespace

ActivityNamespace(id, value)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `PositiveSmallIntegerField` | False / False | `1` |  |  |
| `value` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |

Permissions: Django model permissions only; API scope still applies.



## activity.ActivityPreference

ActivityPreference(subject_id, consent, scope, updated_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `subject_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `consent` | `BooleanField` | False / False | `` |  |  |
| `scope` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## activity.ActivityQuota

ActivityQuota(subject_id, minute, count)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `subject_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `minute` | `BigIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `count` | `PositiveIntegerField` | False / False | `` |  |  |

Permissions: Django model permissions only; API scope still applies.



## auctions.AuctionCreditHold

An auction's contribution to one wallet's aggregate held balance.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `auction` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceAuction |
| `wallet` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.Wallet |
| `amount` | `DecimalField` | False / False | `` | max_digits=18; decimal_places=0 |  |

Permissions: Django model permissions only; API scope still applies.

- `auction_credit_one_hold`: `{'name': 'auction_credit_one_hold', 'fields': ('auction', 'wallet')}`
- `auction_credit_hold_nonnegative`: `{'name': 'auction_credit_hold_nonnegative', 'condition': <Q: (AND: ('amount__gte', 0))>}`

## auctions.AuctionCreditHoldEvent

An immutable decision linked to a hold and a wallet-scoped reference.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `hold` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.AuctionCreditHold |
| `wallet` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.Wallet |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `previous_amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `wallet_held` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `auction_credit_event_reference`: `{'name': 'auction_credit_event_reference', 'fields': ('wallet', 'client_reference')}`
- `auction_credit_event_bounds`: `{'name': 'auction_credit_event_bounds', 'condition': <Q: (AND: ('amount__gte', 0), ('previous_amount__gte', 0), ('wallet_held__gte', F(amount)))>}`

## auctions.AuctionPlan

AuctionPlan(id, mode, owner, product, configuration, product_snapshot, status, revision, created_at, closed_at, expires_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `mode` | `CharField` | False / False | `DEMO` | max_length=8; choices=DEMO,MANUAL |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `product` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | catalog.ManagedProduct |
| `configuration` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `product_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `DRAFT` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `expires_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |

Permissions: view_auction_plans: View private demo auction configuration proposals; review_auction_plans: Review demo auction configuration without opening bidding; review_manual_auction_plans: Review actual auction configuration proposals

- `auctionplan_valid_mode`: `{'name': 'auctionplan_valid_mode', 'condition': <Q: (AND: ('mode__in', ['DEMO', 'MANUAL']))>}`
- `auction_one_open_plan_product`: `{'name': 'auction_one_open_plan_product', 'fields': ('product',), 'condition': <Q: (AND: ('status__in', ['DRAFT', 'NEEDS_INFO', 'SUBMITTED', 'APPROVED']))>}`
- `auction_plan_status_closed`: `{'name': 'auction_plan_status_closed', 'condition': <Q: (OR: (AND: ('closed_at__isnull', True), ('expires_at__isnull', True), ('status__in', ['DRAFT', 'NEEDS_INFO', 'SUBMITTED', 'APPROVED'])), (AND: ('closed_at__isnull', False), ('expires_at__isnull', False), ('status__in', ['CANCELLED', 'REJECTED'])))>}`

## auctions.AuctionPlanEvent

Immutable configuration and decision versions, removed with terminal retention cleanup.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `plan` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.AuctionPlan |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `action` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `configuration` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `product_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=2000 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `auction_plan_actor_nonce`: `{'name': 'auction_plan_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `auction_plan_event_revision`: `{'name': 'auction_plan_event_revision', 'fields': ('plan', 'revision')}`

## auctions.AuctionPlatformCredit

Platform-owned test credit, never an operator's personal wallet.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `PositiveSmallIntegerField` | False / False | `1` |  |  |
| `balance` | `DecimalField` | False / False | `` | max_digits=18; decimal_places=0 |  |

Permissions: Django model permissions only; API scope still applies.

- `auction_platform_credit_valid`: `{'name': 'auction_platform_credit_valid', 'condition': <Q: (AND: ('balance__gte', 0), ('id', 1))>}`

## auctions.AuctionPlatformFee

One immutable platform fee for a settled auction-backed wallet payment.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `payment` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.WalletOrderPayment |
| `account` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.AuctionPlatformCredit |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `balance_after` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `auction_platform_fee_valid`: `{'name': 'auction_platform_fee_valid', 'condition': <Q: (AND: ('amount__gt', 0), ('balance_after__gte', F(amount)))>}`

## auctions.AuctionPreview

Explicit public demo preview of one approved immutable configuration revision.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `plan` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | auctions.AuctionPlan |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `plan_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `configuration` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `product_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `title` | `CharField` | False / False | `NOT_PROVIDED` | max_length=250 |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `starts_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `ends_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `PUBLISHED` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_auction_previews: View private demo auction preview history; moderate_auction_previews: Remove published demo auction previews; moderate_manual_auction_previews: Moderate actual auction configuration publications

- `auction_preview_status`: `{'name': 'auction_preview_status', 'condition': <Q: (AND: ('status__in', ['PUBLISHED', 'WITHDRAWN', 'HIDDEN']))>}`

## auctions.AuctionPreviewEvent

AuctionPreviewEvent(id, preview, actor, client_reference, digest, status, reason, revision, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `preview` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.AuctionPreview |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `reason` | `CharField` | False / True | `NOT_PROVIDED` | max_length=20 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `auction_preview_actor_nonce`: `{'name': 'auction_preview_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `auction_preview_event_revision`: `{'name': 'auction_preview_event_revision', 'fields': ('preview', 'revision')}`

## auctions.AuctionPreviewFollow

Session-owned follows; unfollow is terminal so a late create retry cannot restore interest.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `preview` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.AuctionPreview |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `active` | `BooleanField` | False / False | `True` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `withdrawn_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `expires_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `auction_follow_owner_nonce`: `{'name': 'auction_follow_owner_nonce', 'fields': ('owner', 'client_reference')}`
- `auction_follow_active_pair`: `{'name': 'auction_follow_active_pair', 'fields': ('owner', 'preview'), 'condition': <Q: (AND: ('active', True))>}`
- `auction_follow_lifecycle`: `{'name': 'auction_follow_lifecycle', 'condition': <Q: (OR: (AND: ('active', True), ('expires_at__isnull', True), ('withdrawn_at__isnull', True)), (AND: ('active', False), ('expires_at__isnull', False), ('withdrawn_at__isnull', False)))>}`

## auctions.DemoAuctionBid

DemoAuctionBid(id, session, participant, user, client_reference, amount, withdrawn_at, sequence, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `session` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.DemoAuctionSession |
| `participant` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.DemoAuctionParticipant |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=2 |  |
| `withdrawn_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `sequence` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `demo_bid_user_nonce`: `{'name': 'demo_bid_user_nonce', 'fields': ('user', 'client_reference')}`
- `demo_bid_sequence`: `{'name': 'demo_bid_sequence', 'fields': ('session', 'sequence')}`
- `demo_bid_positive`: `{'name': 'demo_bid_positive', 'condition': <Q: (AND: ('amount__gt', 0), ('sequence__gt', 0))>}`

## auctions.DemoAuctionEvent

DemoAuctionEvent(id, session, actor, client_reference, status, revision, digest, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `session` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.DemoAuctionSession |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `demo_session_event_nonce`: `{'name': 'demo_session_event_nonce', 'fields': ('actor', 'client_reference')}`
- `demo_session_event_revision`: `{'name': 'demo_session_event_revision', 'fields': ('session', 'revision')}`

## auctions.DemoAuctionParticipant

DemoAuctionParticipant(reference, session, user, client_reference, terms_digest, revision, guarantee_status, guarantee_amount, guarantee_expires_at, bid_count, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `session` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.DemoAuctionSession |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `terms_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `guarantee_status` | `CharField` | False / False | `NONE` | max_length=12 |  |
| `guarantee_amount` | `DecimalField` | False / False | `` | max_digits=18; decimal_places=2 |  |
| `guarantee_expires_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `bid_count` | `PositiveIntegerField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `demo_participant_user_nonce`: `{'name': 'demo_participant_user_nonce', 'fields': ('user', 'client_reference')}`
- `demo_participant_session_user`: `{'name': 'demo_participant_session_user', 'fields': ('session', 'user')}`
- `demo_guarantee_status`: `{'name': 'demo_guarantee_status', 'condition': <Q: (AND: ('guarantee_status__in', ['NONE', 'CONFIRMED', 'RELEASED']))>}`
- `demo_guarantee_consistent`: `{'name': 'demo_guarantee_consistent', 'condition': <Q: (OR: (AND: ('guarantee_amount', 0), ('guarantee_expires_at__isnull', True), ('guarantee_status__in', ['NONE', 'RELEASED'])), (AND: ('guarantee_amount__gt', 0), ('guarantee_expires_at__isnull', False), ('guarantee_status', 'CONFIRMED')))>}`

## auctions.DemoAuctionSession

Local-only simulation with independent retention, never a real auction obligation.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `preview_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `configuration` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `product_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `plan_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `preview_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `limits` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `terms_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `status` | `CharField` | False / False | `SCHEDULED` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `bid_count` | `PositiveIntegerField` | False / False | `` |  |  |
| `active_bid_count` | `PositiveIntegerField` | False / False | `` |  |  |
| `highest_amount` | `DecimalField` | True / False | `NOT_PROVIDED` | max_digits=18; decimal_places=2 |  |
| `leader_alias` | `UUIDField` | True / False | `NOT_PROVIDED` | max_length=32 |  |
| `starts_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `ends_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_auction_simulations: Open and close local-only auction simulations; record_demo_auction_guarantees: Record and release simulated guarantees without PSP verification; view_auction_simulations: Read private local auction simulation participants and audit

- `demo_auction_owner_nonce`: `{'name': 'demo_auction_owner_nonce', 'fields': ('owner', 'client_reference')}`
- `demo_auction_session_status`: `{'name': 'demo_auction_session_status', 'condition': <Q: (AND: ('status__in', ['SCHEDULED', 'OPEN', 'CLOSED', 'CANCELLED']))>}`
- `demo_auction_leader_consistent`: `{'name': 'demo_auction_leader_consistent', 'condition': <Q: (OR: (AND: ('active_bid_count', 0), ('highest_amount__isnull', True), ('leader_alias__isnull', True)), (AND: ('active_bid_count__gt', 0), ('highest_amount__gt', 0), ('highest_amount__isnull', False), ('leader_alias__isnull', False)))>}`
- `demo_active_bids_within_attempts`: `{'name': 'demo_active_bids_within_attempts', 'condition': <Q: (AND: ('active_bid_count__lte', F(bid_count)))>}`

## auctions.DemoBidWithdrawalEvent

DemoBidWithdrawalEvent(id, request, actor, client_reference, digest, status, revision, session_revision, demo_leader_alias, demo_amount, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `request` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.DemoBidWithdrawalRequest |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `session_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `demo_leader_alias` | `UUIDField` | True / False | `NOT_PROVIDED` | max_length=32 |  |
| `demo_amount` | `DecimalField` | True / False | `NOT_PROVIDED` | max_digits=18; decimal_places=2 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `demo_withdrawal_event_nonce`: `{'name': 'demo_withdrawal_event_nonce', 'fields': ('actor', 'client_reference')}`
- `demo_withdrawal_event_revision`: `{'name': 'demo_withdrawal_event_revision', 'fields': ('request', 'revision')}`

## auctions.DemoBidWithdrawalRequest

Private human-reviewed inquiry about one immutable simulated bid.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `session` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.DemoAuctionSession |
| `bid` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.DemoAuctionBid |
| `requester` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `details` | `CharField` | False / False | `NOT_PROVIDED` | max_length=2000 |  |
| `evidence_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `context` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `decision_message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=2000 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |

Permissions: view_demo_bid_withdrawals: View private local bid-withdrawal inquiries; review_demo_bid_withdrawals: Review local simulated bid-withdrawal requests

- `demo_withdrawal_request_nonce`: `{'name': 'demo_withdrawal_request_nonce', 'fields': ('requester', 'client_reference')}`
- `demo_one_pending_bid_withdrawal`: `{'name': 'demo_one_pending_bid_withdrawal', 'fields': ('bid',), 'condition': <Q: (AND: ('status', 'PENDING'))>}`
- `demo_withdrawal_lifecycle`: `{'name': 'demo_withdrawal_lifecycle', 'condition': <Q: (OR: (AND: ('closed_at__isnull', True), ('revision', 1), ('status', 'PENDING')), (AND: ('closed_at__isnull', False), ('revision', 2), ('status__in', ['APPROVED', 'REJECTED', 'WITHDRAWN'])))>}`

## auctions.DemoGuaranteeEvent

DemoGuaranteeEvent(id, participant, actor, client_reference, digest, status, amount, revision, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `participant` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.DemoAuctionParticipant |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=2 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `demo_guarantee_actor_nonce`: `{'name': 'demo_guarantee_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `demo_guarantee_event_revision`: `{'name': 'demo_guarantee_event_revision', 'fields': ('participant', 'revision')}`

## auctions.MarketplaceAuction

Server-persisted bids with frozen simulated or test-credit settlement terms.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `product` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | catalog.ManagedProduct |
| `title` | `CharField` | False / False | `NOT_PROVIDED` | max_length=250 |  |
| `product_snapshot` | `JSONField` | False / False | `dict` |  |  |
| `terms` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `starting_price` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=16; decimal_places=2 |  |
| `bid_increment` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=16; decimal_places=2 |  |
| `buyer_fee` | `DecimalField` | False / False | `` | max_digits=16; decimal_places=2 |  |
| `guarantee_amount` | `DecimalField` | False / False | `` | max_digits=16; decimal_places=2 |  |
| `compensation_limit` | `DecimalField` | False / False | `` | max_digits=16; decimal_places=0 |  |
| `last_maintenance_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `policy_version` | `CharField` | False / False | `1.0.0` | max_length=16 |  |
| `credit_policy` | `CharField` | False / False | `SIMULATED` | max_length=16; choices=SIMULATED,PARTICIPATION,BID_TOTAL,PREFUNDED_LIMIT |  |
| `starts_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `ends_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `payment_hours` | `PositiveIntegerField` | False / False | `24` |  |  |
| `status` | `CharField` | False / False | `OPEN` | max_length=20 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `market_auction_compensation_nonnegative`: `{'name': 'market_auction_compensation_nonnegative', 'condition': <Q: (AND: ('compensation_limit__gte', 0))>}`
- `market_auction_amounts`: `{'name': 'market_auction_amounts', 'condition': <Q: (AND: ('bid_increment__gt', 0), ('buyer_fee__gte', 0), ('guarantee_amount__gte', 0), ('starting_price__gt', 0))>}`
- `market_auction_credit_policy`: `{'name': 'market_auction_credit_policy', 'condition': <Q: (OR: ('credit_policy', 'SIMULATED'), (AND: ('credit_policy__in', ['PARTICIPATION', 'BID_TOTAL', 'PREFUNDED_LIMIT']), ('currency', 'VND')))>}`
- `market_auction_window`: `{'name': 'market_auction_window', 'condition': <Q: (AND: ('ends_at__gt', F(starts_at)))>}`
- `market_auction_payment_rules`: `{'name': 'market_auction_payment_rules', 'condition': <Q: (AND: ('currency__in', ['VND', 'USD', 'EUR']), ('payment_hours__gte', 1), ('payment_hours__lte', 168))>}`
- `market_auction_state`: `{'name': 'market_auction_state', 'condition': <Q: (AND: ('status__in', ['RESERVING', 'OPEN', 'AWAITING_PAYMENT', 'SCO_READY', 'SCO_OFFERED', 'PAID_SIMULATED', 'UNSOLD', 'ORDERED']))>}`
- `market_one_active_auction_product`: `{'name': 'market_one_active_auction_product', 'fields': ('product',), 'condition': <Q: (AND: ('status__in', ['RESERVING', 'OPEN', 'AWAITING_PAYMENT', 'SCO_READY', 'SCO_OFFERED']))>}`

## auctions.MarketplaceAuctionEvent

MarketplaceAuctionEvent(id, auction, actor, client_reference, digest, action, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `auction` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceAuction |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `action` | `CharField` | False / False | `NOT_PROVIDED` | max_length=30 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `market_auction_actor_nonce`: `{'name': 'market_auction_actor_nonce', 'fields': ('actor', 'client_reference')}`

## auctions.MarketplaceBid

MarketplaceBid(id, auction, bidder, amount, guarantee_accepted, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `auction` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceAuction |
| `bidder` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=16; decimal_places=2 |  |
| `guarantee_accepted` | `BooleanField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `market_bid_positive`: `{'name': 'market_bid_positive', 'condition': <Q: (AND: ('amount__gt', 0))>}`

## auctions.MarketplaceCheckoutPreparation

Buyer-authorized price preparation; the regular cart remains separately bound.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `offer` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceOffer |
| `terms_digest` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `state` | `CharField` | False / False | `SUBMITTING` | max_length=20 |  |
| `failure_code` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `market_checkout_preparation_state`: `{'name': 'market_checkout_preparation_state', 'condition': <Q: (AND: ('state__in', ['SUBMITTING', 'UNKNOWN', 'READY', 'CONSUMED', 'NEEDS_CONSENT']))>}`

## auctions.MarketplaceOffer

MarketplaceOffer(id, auction, buyer, bid, kind, status, amount, fee, expires_at, failure_reason, review_required_at, payment_disputed_at, payment_dispute_reason, paid_at, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `auction` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceAuction |
| `buyer` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `bid` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceBid |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=8 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=16; decimal_places=2 |  |
| `fee` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=16; decimal_places=2 |  |
| `expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `failure_reason` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `review_required_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `payment_disputed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `payment_dispute_reason` | `CharField` | False / True | `NOT_PROVIDED` | max_length=24 |  |
| `paid_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: resolve_credit_offer: Resolve an auction credit offer without charging the buyer

- `market_one_offer_per_bidder`: `{'name': 'market_one_offer_per_bidder', 'fields': ('auction', 'buyer')}`
- `market_offer_valid`: `{'name': 'market_offer_valid', 'condition': <Q: (AND: ('amount__gt', 0), ('fee__gte', 0), ('kind__in', ['WINNER', 'SCO']), ('status__in', ['PAYMENT_DUE', 'OFFERED', 'DECLINED', 'EXPIRED', 'FAILED', 'PAID_SIMULATED', 'ORDERED']))>}`
- `market_offer_dispute_valid`: `{'name': 'market_offer_dispute_valid', 'condition': <Q: (OR: (AND: ('payment_dispute_reason', ''), ('payment_disputed_at__isnull', True)), (AND: ('payment_dispute_reason__in', ['ITEM_MISMATCH', 'SELLER_ISSUE', 'AUCTION_ISSUE', 'PAYMENT_ISSUE', 'OTHER']), ('payment_disputed_at__isnull', False), ('review_required_at__isnull', False)))>}`
- `market_offer_payment_time`: `{'name': 'market_offer_payment_time', 'condition': <Q: (OR: (AND: ('paid_at__isnull', False), ('status', 'PAID_SIMULATED')), (AND: (NOT (AND: ('status', 'PAID_SIMULATED'))), ('paid_at__isnull', True)))>}`

## auctions.MarketplaceOfferDecision

Permanent review proof, independent of a participant's later account state.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `event` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceAuctionEvent |
| `offer` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceOffer |
| `action` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `amount` | `DecimalField` | False / False | `` | max_digits=18; decimal_places=0 |  |
| `reason` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `evidence_ids` | `JSONField` | False / False | `list` |  |  |
| `debit_entry` | `OneToOneField` | True / False | `NOT_PROVIDED` |  | fuzcake.WalletEntry |
| `credit_entry` | `OneToOneField` | True / False | `NOT_PROVIDED` |  | fuzcake.WalletEntry |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: review_credit_offer: Review auction evidence and resolve outstanding credit obligations; charge_auction_compensation: Apply consented and evidenced auction compensation

- `market_decision_valid`: `{'name': 'market_decision_valid', 'condition': <Q: (AND: ('action__in', ['RELEASE', 'RESUME', 'COMPENSATE']), ('amount__gte', 0))>}`

## auctions.MarketplaceOfferEvidence

Immutable private statement supplied by an actual transaction participant.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `offer` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceOffer |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `statement` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `market_evidence_nonce`: `{'name': 'market_evidence_nonce', 'fields': ('actor', 'client_reference')}`

## auctions.MarketplaceOrderBinding

Transfer only this auction obligation into the existing order payment ledger.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `offer` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceOffer |
| `placement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `previous_hold` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `active` | `BooleanField` | False / False | `True` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `one_active_offer_order`: `{'name': 'one_active_offer_order', 'fields': ('offer',), 'condition': <Q: (AND: ('active', True))>}`
- `market_order_previous_hold`: `{'name': 'market_order_previous_hold', 'condition': <Q: (AND: ('previous_hold__gte', 0))>}`

## auctions.MarketplaceStockReservation

Durable binding to one native checkout-backed stock reservation.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `auction` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceAuction |
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `channel_slug` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `variant_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `checkout_id` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `state` | `CharField` | False / False | `SUBMITTING` | max_length=24 |  |
| `snapshot` | `JSONField` | False / False | `dict` |  |  |
| `release_requested` | `BooleanField` | False / False | `` |  |  |
| `published_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `observed_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `failure_code` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `last_attempt_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `market_stock_reservation_state`: `{'name': 'market_stock_reservation_state', 'condition': <Q: (AND: ('state__in', ['SUBMITTING', 'UNKNOWN', 'HELD', 'RELEASING', 'RELEASED', 'CONVERTED', 'REVIEW_REQUIRED']))>}`

## buying_requests.BuyingMessageModerationEvent

Bounded audit without message text, contact data or a copy of private report evidence.      Numeric source references intentionally survive source deletion until audit     cleanup. They are never exposed without rechecking the source/report scope.     

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `target_id` | `PositiveBigIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `report_reference` | `PositiveBigIntegerField` | True / True | `NOT_PROVIDED` |  |  |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `previous_hidden` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `hidden` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `buy_moderation_actor_nonce`: `{'name': 'buy_moderation_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `buy_moderation_source_revision`: `{'name': 'buy_moderation_source_revision', 'fields': ('kind', 'target_id', 'revision')}`
- `buy_moderation_positive_ids`: `{'name': 'buy_moderation_positive_ids', 'condition': <Q: (AND: ('revision__gt', 0), ('target_id__gt', 0))>}`
- `buy_moderation_source_valid`: `{'name': 'buy_moderation_source_valid', 'condition': <Q: (OR: (AND: ('kind', 'BUYING_REQUEST'), ('report_reference__isnull', True)), (AND: ('kind', 'SELLER_PROPOSAL'), ('report_reference__gt', 0), ('report_reference__isnull', False)))>}`
- `buy_moderation_changed`: `{'name': 'buy_moderation_changed', 'condition': <Q: (NOT (AND: ('previous_hidden', F(hidden))))>}`

## buying_requests.BuyingRequest

Immutable public post; closing is terminal and preserves retry references.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `is_hidden` | `BooleanField` | False / False | `` |  |  |
| `moderation_revision` | `PositiveIntegerField` | False / False | `` |  |  |
| `moderation_reason` | `CharField` | False / True | `NOT_PROVIDED` | max_length=24 |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `title` | `CharField` | False / False | `NOT_PROVIDED` | max_length=180 |  |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `OPEN` | max_length=10; choices=OPEN,CLOSED |  |
| `revision` | `PositiveIntegerField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: moderate_buying_messages: Hide and restore buying messages with independent audit

- `buy_request_owner_reference`: `{'name': 'buy_request_owner_reference', 'fields': ('owner', 'client_reference')}`
- `buy_request_valid_status`: `{'name': 'buy_request_valid_status', 'condition': <Q: (AND: ('status__in', ['OPEN', 'CLOSED']))>}`

## buying_requests.SellerProposal

One immutable proposal per store/post; withdrawal never deletes retry identity.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `is_hidden` | `BooleanField` | False / False | `` |  |  |
| `moderation_revision` | `PositiveIntegerField` | False / False | `` |  |  |
| `moderation_reason` | `CharField` | False / True | `NOT_PROVIDED` | max_length=24 |  |
| `request` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | buying_requests.BuyingRequest |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `ACTIVE` | max_length=12; choices=ACTIVE,WITHDRAWN |  |
| `revision` | `PositiveIntegerField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `buy_proposal_store_request`: `{'name': 'buy_proposal_store_request', 'fields': ('request', 'store')}`
- `buy_proposal_valid_status`: `{'name': 'buy_proposal_valid_status', 'condition': <Q: (AND: ('status__in', ['ACTIVE', 'WITHDRAWN']))>}`

## catalog.Favorite

One owner's reference to a Saleor product, without cached prices or PII.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `product_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `unique_user_favorite`: `{'name': 'unique_user_favorite', 'fields': ('user', 'product_id')}`

## catalog.ManagedProduct

Authoritative local ownership and desired product state, not price authority.      A stable UUID external reference lets an interrupted create resume without     blindly creating another upstream product. No client can choose saleor_id.     

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `saleor_id` | `CharField` | True / True | `NOT_PROVIDED` | max_length=255 |  |
| `variant_id` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=250 |  |
| `slug` | `SlugField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `description` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `product_type_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `category_id` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `sku` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `price` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=16; decimal_places=3 |  |
| `expected_currency` | `CharField` | False / True | `` | max_length=3 |  |
| `kind` | `CharField` | False / False | `SINGLE` | max_length=20 |  |
| `condition` | `CharField` | False / False | `NEAR_MINT` | max_length=20 |  |
| `language` | `CharField` | False / False | `ENGLISH` | max_length=20 |  |
| `tags` | `JSONField` | False / True | `list` |  |  |
| `low_stock_threshold` | `PositiveIntegerField` | True / True | `NOT_PROVIDED` |  |  |
| `desired_published` | `BooleanField` | False / False | `` |  |  |
| `sync_status` | `CharField` | False / False | `PENDING` | max_length=20 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `updated_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_all_products: Manage all platform products

- `managed_product_expected_currency`: `{'name': 'managed_product_expected_currency', 'condition': <Q: (AND: ('expected_currency__in', ['', 'VND', 'USD', 'EUR']))>}`

## catalog.ProductAsset

An application-owned file retained while any product references it.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `storage_key` | `CharField` | False / False | `NOT_PROVIDED` | max_length=160 |  |
| `content_type` | `CharField` | False / False | `NOT_PROVIDED` | max_length=40 |  |
| `size` | `PositiveBigIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `width` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `height` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `duration` | `DecimalField` | True / False | `NOT_PROVIDED` | max_digits=12; decimal_places=3 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `purged_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `cleanup_attempted_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## catalog.ProductAssetCommand

ProductAssetCommand(id, actor, client_reference, digest, asset, product, action, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `asset` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | catalog.ProductAsset |
| `product` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | catalog.ManagedProduct |
| `action` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `product_asset_actor_nonce`: `{'name': 'product_asset_actor_nonce', 'fields': ('actor', 'client_reference')}`

## catalog.ProductAssetReference

ProductAssetReference(id, asset, product, alt, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `asset` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | catalog.ProductAsset |
| `product` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | catalog.ManagedProduct |
| `alt` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `one_product_asset_reference`: `{'name': 'one_product_asset_reference', 'fields': ('asset', 'product')}`

## catalog.SellerReview

One receipt-confirmed buyer statement per proven order/store; withdrawal keeps only a tombstone.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `entitlement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `author` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `stars` | `PositiveSmallIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `body` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=16 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: moderate_seller_reviews: Read and moderate seller reviews and seller replies

- `seller_review_author_reference`: `{'name': 'seller_review_author_reference', 'fields': ('author', 'client_reference')}`
- `seller_review_stars`: `{'name': 'seller_review_stars', 'condition': <Q: (AND: ('stars__gte', 1), ('stars__lte', 5))>}`
- `seller_review_status`: `{'name': 'seller_review_status', 'condition': <Q: (AND: ('status__in', ['PENDING', 'PUBLISHED', 'HIDDEN', 'WITHDRAWN']))>}`

## catalog.SellerReviewEvent

Transactional local audit, without copying review text or order/contact data.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `review` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | catalog.SellerReview |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `reason` | `CharField` | False / True | `NOT_PROVIDED` | max_length=32 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `seller_review_event_reference`: `{'name': 'seller_review_event_reference', 'fields': ('actor', 'client_reference')}`
- `seller_review_event_revision`: `{'name': 'seller_review_event_revision', 'fields': ('review', 'revision')}`

## catalog.SellerReviewReply

Single immutable seller response, moderated independently of its parent rating.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `review` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | catalog.SellerReview |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=16 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `seller_reply_actor_reference`: `{'name': 'seller_reply_actor_reference', 'fields': ('actor', 'client_reference')}`
- `seller_reply_status`: `{'name': 'seller_reply_status', 'condition': <Q: (AND: ('status__in', ['PENDING', 'PUBLISHED', 'HIDDEN', 'WITHDRAWN']))>}`

## commerce.CancellationConsent

One immutable participant decision on a particular cancellation inquiry.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `request` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderCancellationRequest |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `accepted` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `cancel_consent_party`: `{'name': 'cancel_consent_party', 'fields': ('request', 'actor')}`
- `cancel_consent_nonce`: `{'name': 'cancel_consent_nonce', 'fields': ('actor', 'client_reference')}`

## commerce.CartLink

One private active checkout capability per local account.      checkout_id is confidential and never returned through the platform API.     An empty ID means no checkout has been created. Channel is recorded to     prevent silently moving an existing cart after a deployment channel change.     

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `checkout_id` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `channel_slug` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## commerce.CheckoutSellerDelivery

CheckoutSellerDelivery(id, user, store, option, checkout_id, cart_digest, option_revision, snapshot)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `option` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.StoreDeliveryOption |
| `checkout_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `cart_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `option_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `checkout_seller_delivery_unique`: `{'name': 'checkout_seller_delivery_unique', 'fields': ('user', 'store', 'checkout_id')}`

## commerce.CodCollection

Actual admin cash record, distinct from native payment settlement; retained with its order.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `receipt` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderReceiptConfirmation |
| `status` | `CharField` | False / False | `RECORDED` | max_length=16 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=24; decimal_places=6 |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `collected_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `recorded_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `evidence_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `native_updated_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `message` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `voided_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_cod_collections: View actual COD cash collection records; record_cod_collections: Record actual full-order COD cash collection; void_cod_collections: Correct an incorrect COD cash entry recorded by another administrator

- `cod_collection_positive`: `{'name': 'cod_collection_positive', 'condition': <Q: (AND: ('amount__gt', 0), ('revision__gt', 0))>}`
- `cod_collection_state`: `{'name': 'cod_collection_state', 'condition': <Q: (OR: (AND: ('status', 'RECORDED'), ('voided_at__isnull', True)), (AND: ('status', 'VOIDED'), ('voided_at__isnull', False)))>}`

## commerce.CodCollectionEvent

Append-only versioned cash record/correction audit; no bank or PSP transaction.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `collection` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.CodCollection |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=24; decimal_places=6 |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `collected_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `evidence_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `message` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `native_updated_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `cod_event_actor_reference`: `{'name': 'cod_event_actor_reference', 'fields': ('actor', 'client_reference')}`
- `cod_event_revision`: `{'name': 'cod_event_revision', 'fields': ('collection', 'revision')}`
- `cod_event_valid`: `{'name': 'cod_event_valid', 'condition': <Q: (AND: ('amount__gt', 0), ('revision__gt', 0), ('status__in', ['RECORDED', 'VOIDED']))>}`

## commerce.CodNativePosting

Permanent one-attempt latch for posting already-collected COD cash to Saleor.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `collection` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.CodCollection |
| `collection_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `correlation_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `evidence_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `state` | `CharField` | False / False | `SUBMITTING` | max_length=16 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `confirmation_source` | `CharField` | False / True | `NOT_PROVIDED` | max_length=16 |  |
| `confirmed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `verified_native_updated_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `verified_observed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `last_observed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: post_cod_collections_to_saleor: Review another administrator cash record and post one native manual payment

- `cod_posting_actor_reference`: `{'name': 'cod_posting_actor_reference', 'fields': ('actor', 'client_reference')}`
- `cod_posting_positive_revision`: `{'name': 'cod_posting_positive_revision', 'condition': <Q: (AND: ('collection_revision__gt', 0), ('revision__gt', 0))>}`
- `cod_posting_confirmation`: `{'name': 'cod_posting_confirmation', 'condition': <Q: (OR: (AND: ('confirmation_source', ''), ('confirmed_at__isnull', True), ('state__in', ['SUBMITTING', 'UNKNOWN'])), (AND: ('confirmation_source__in', ['SALEOR_RESPONSE', 'SALEOR_READ']), ('confirmed_at__isnull', False), ('state', 'CONFIRMED')))>}`
- `cod_posting_proof_pair`: `{'name': 'cod_posting_proof_pair', 'condition': <Q: (OR: (AND: ('verified_native_updated_at__isnull', True), ('verified_observed_at__isnull', True)), (AND: ('state', 'CONFIRMED'), ('verified_native_updated_at__isnull', False), ('verified_observed_at__isnull', False)))>}`

## commerce.CodNativePostingEvent

State transitions only; source proof and transaction capabilities never enter owner metadata.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `posting` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.CodNativePosting |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `state` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `source` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `cod_posting_event_revision`: `{'name': 'cod_posting_event_revision', 'fields': ('posting', 'revision')}`
- `cod_posting_event_valid`: `{'name': 'cod_posting_event_valid', 'condition': <Q: (AND: ('revision__gt', 0), ('source__in', ['CXTRA_LOCAL', 'SALEOR_RESPONSE', 'SALEOR_READ']), ('state__in', ['SUBMITTING', 'UNKNOWN', 'CONFIRMED']))>}`

## commerce.DemoShipment

DemoShipment(id, handover_reference, evidence_reference, mode, entitlement, placement, created_by, client_reference, digest, carrier, tracking_number, status, revision, created_at, updated_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `handover_reference` | `CharField` | False / True | `` | max_length=255 |  |
| `evidence_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `mode` | `CharField` | False / False | `DEMO` | max_length=8; choices=DEMO,MANUAL |  |
| `entitlement` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `created_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `carrier` | `CharField` | False / False | `NOT_PROVIDED` | max_length=100 |  |
| `tracking_number` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `status` | `CharField` | False / False | `CREATED` | max_length=32 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_demo_shipments: View simulated shipment administration; manage_demo_shipments: Create and update simulated shipments; view_manual_shipments: View actual operator shipment records; manage_manual_shipments: Create and update actual operator shipment records

- `demoshipment_valid_mode`: `{'name': 'demoshipment_valid_mode', 'condition': <Q: (AND: ('mode__in', ['DEMO', 'MANUAL']))>}`
- `shipment_mode_evidence`: `{'name': 'shipment_mode_evidence', 'condition': <Q: (OR: (AND: ('evidence_reference__isnull', True), ('handover_reference', ''), ('mode', 'DEMO')), (AND: ('mode', 'MANUAL'), (OR: ('evidence_reference__isnull', False), (NOT (AND: ('handover_reference', ''))))))>}`
- `demo_shipment_create_reference`: `{'name': 'demo_shipment_create_reference', 'fields': ('created_by', 'client_reference')}`

## commerce.DemoShipmentEvent

DemoShipmentEvent(id, evidence_reference, shipment, actor, client_reference, digest, revision, status, location, message, occurred_at, recorded_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `evidence_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `shipment` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.DemoShipment |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `location` | `CharField` | False / True | `NOT_PROVIDED` | max_length=200 |  |
| `message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `occurred_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `recorded_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `demo_shipment_event_reference`: `{'name': 'demo_shipment_event_reference', 'fields': ('shipment', 'client_reference')}`
- `demo_shipment_event_revision`: `{'name': 'demo_shipment_event_revision', 'fields': ('shipment', 'revision')}`

## commerce.FuzcakeDelivery

Fictional platform-courier booking; no external carrier or payment authority.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `entitlement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `requested_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `delivery_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `arrangement` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `pickup_address` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `destination` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `tracking_number` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `fee` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `currency` | `CharField` | False / False | `VND` | max_length=3 |  |
| `fee_finalized` | `BooleanField` | False / False | `` |  |  |
| `tariff` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `REQUESTED` | max_length=24 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `shipment` | `OneToOneField` | True / False | `NOT_PROVIDED` |  | commerce.DemoShipment |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_fuzcake_delivery: View fuzcake courier bookings and private delivery contacts; manage_fuzcake_delivery: Manage fuzcake courier fees and shipment observations

- `fuz_delivery_amount_valid`: `{'name': 'fuz_delivery_amount_valid', 'condition': <Q: (AND: ('currency', 'VND'), ('fee__gte', 0), ('revision__gte', 1))>}`
- `fuz_delivery_status_valid`: `{'name': 'fuz_delivery_status_valid', 'condition': <Q: (AND: ('status__in', ['REQUESTED', 'PICKED_UP', 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 'EXCEPTION', 'DELIVERED', 'RETURNED', 'CANCELED']))>}`
- `fuz_delivery_handover_valid`: `{'name': 'fuz_delivery_handover_valid', 'condition': <Q: (OR: (AND: ('fee_finalized', False), ('shipment__isnull', True), ('status__in', ['REQUESTED', 'CANCELED'])), (AND: ('fee_finalized', True), ('shipment__isnull', False), (NOT (AND: ('status', 'REQUESTED')))))>}`
- `fuz_delivery_one_active`: `{'name': 'fuz_delivery_one_active', 'fields': ('entitlement',), 'condition': <Q: (NOT (AND: ('status__in', ['CANCELED', 'RETURNED', 'DELIVERED'])))>}`

## commerce.FuzcakeDeliveryEvent

Atomic courier audit/retry receipt; contacts are never copied to the timeline.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `delivery` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.FuzcakeDelivery |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `fee` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `fee_finalized` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `location` | `CharField` | False / True | `NOT_PROVIDED` | max_length=200 |  |
| `message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `occurred_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `recorded_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `fuz_delivery_actor_nonce`: `{'name': 'fuz_delivery_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `fuz_delivery_event_revision`: `{'name': 'fuz_delivery_event_revision', 'fields': ('delivery', 'revision')}`
- `fuz_delivery_event_valid`: `{'name': 'fuz_delivery_event_valid', 'condition': <Q: (AND: ('fee__gte', 0), ('kind__in', ['REQUESTED', 'CANCELED', 'DELIVERY_CHANGED', 'OBSERVATION', 'CORRECTION']), ('revision__gte', 1), ('status__in', ['REQUESTED', 'PICKED_UP', 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 'EXCEPTION', 'DELIVERED', 'RETURNED', 'CANCELED']))>}`

## commerce.MultiShopTermsVersion

Freeze first-used allocation terms; changing a version in place is forbidden.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `version` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `terms` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## commerce.OrderCancellationEvent

Transactional inquiry audit; private staff notes never enter requester projections.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `request` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderCancellationRequest |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `source` | `CharField` | False / False | `CXTRA_LOCAL` | max_length=16 |  |
| `message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `cancel_event_actor_reference`: `{'name': 'cancel_event_actor_reference', 'fields': ('actor', 'client_reference')}`
- `cancel_event_revision`: `{'name': 'cancel_event_revision', 'fields': ('request', 'revision')}`

## commerce.OrderCancellationExecution

Permanent per-order write latch; inquiry cleanup must never permit a second native attempt.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `request` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | commerce.OrderCancellationRequest |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `state` | `CharField` | False / False | `SUBMITTING` | max_length=16 |  |
| `confirmation_source` | `CharField` | False / True | `NOT_PROVIDED` | max_length=16 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: execute_order_cancellations: Execute one native cancellation of an eligible unpaid buyer order; execute_held_transfer_cancellations: Execute a mutually agreed unpaid native held-transfer order cancellation; execute_seller_order_cancellations: Execute an approved seller cancellation of a fully owned unpaid COD order

- `cancel_execution_reference`: `{'name': 'cancel_execution_reference', 'fields': ('actor', 'client_reference')}`
- `cancel_execution_state`: `{'name': 'cancel_execution_state', 'condition': <Q: (AND: ('state__in', ['SUBMITTING', 'UNKNOWN', 'CONFIRMED', 'REJECTED']))>}`
- `cancel_execution_confirmation`: `{'name': 'cancel_execution_confirmation', 'condition': <Q: (OR: (AND: ('confirmation_source__in', ['SALEOR_RESPONSE', 'SALEOR_READ']), ('state', 'CONFIRMED')), (AND: ('confirmation_source', ''), ('state__in', ['SUBMITTING', 'UNKNOWN', 'REJECTED'])))>}`

## commerce.OrderCancellationRequest

Private cancellation inquiry; completion requires observing native CANCELED, never local approval alone.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `requester` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `entitlement` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `requester_kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=8 |  |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `context` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `OPEN` | max_length=32 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `admin_updates` | `PositiveIntegerField` | False / False | `` |  |  |
| `native_status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `native_updated_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `observed_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `attention_reasons` | `JSONField` | False / False | `list` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |

Permissions: manage_order_cancellations: Review private buyer and seller cancellation inquiries

- `cancel_requester_reference`: `{'name': 'cancel_requester_reference', 'fields': ('requester', 'client_reference')}`
- `cancel_one_active_buyer`: `{'name': 'cancel_one_active_buyer', 'fields': ('placement',), 'condition': <Q: (AND: ('requester_kind', 'CUSTOMER'), ('status__in', ['OPEN', 'IN_REVIEW', 'AWAITING_NATIVE_CANCELLATION']))>}`
- `cancel_one_active_seller`: `{'name': 'cancel_one_active_seller', 'fields': ('entitlement',), 'condition': <Q: (AND: ('requester_kind', 'SELLER'), ('status__in', ['OPEN', 'IN_REVIEW', 'AWAITING_NATIVE_CANCELLATION']))>}`
- `cancel_request_kind_scope`: `{'name': 'cancel_request_kind_scope', 'condition': <Q: (OR: (AND: ('entitlement__isnull', True), ('requester_kind', 'CUSTOMER')), (AND: ('entitlement__isnull', False), ('requester_kind', 'SELLER')))>}`
- `cancel_request_status_closed`: `{'name': 'cancel_request_status_closed', 'condition': <Q: (OR: (AND: ('closed_at__isnull', True), ('status__in', ['OPEN', 'IN_REVIEW', 'AWAITING_NATIVE_CANCELLATION'])), (AND: ('closed_at__isnull', False), ('status__in', ['COMPLETED', 'REJECTED', 'WITHDRAWN'])))>}`

## commerce.OrderCarrierChange

One immutable proposal and one final decision; original checkout terms stay intact.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `entitlement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `proposed_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `option` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.StoreDeliveryOption |
| `option_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `base_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `applied_revision` | `PositiveIntegerField` | True / False | `NOT_PROVIDED` |  |  |
| `previous_arrangement` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `proposed_arrangement` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `reason` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `decided_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `carrier_change_one_pending`: `{'name': 'carrier_change_one_pending', 'fields': ('entitlement',), 'condition': <Q: (AND: ('status', 'PENDING'))>}`
- `carrier_change_result_valid`: `{'name': 'carrier_change_result_valid', 'condition': <Q: (OR: (AND: ('applied_revision__isnull', True), ('decided_at__isnull', True), ('revision', 1), ('status', 'PENDING')), (AND: ('applied_revision', <CombinedExpression: F(base_revision) + Value(1)>), ('applied_revision__isnull', False), ('decided_at__isnull', False), ('revision', 2), ('status', 'ACCEPTED')), (AND: ('applied_revision__isnull', True), ('decided_at__isnull', False), ('revision', 2), ('status__in', ['DECLINED', 'WITHDRAWN'])))>}`

## commerce.OrderCarrierChangeEvent

Append-only participant action and retry receipt, without copied customer contacts.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `change` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderCarrierChange |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `carrier_change_actor_reference`: `{'name': 'carrier_change_actor_reference', 'fields': ('actor', 'client_reference')}`
- `carrier_change_event_status`: `{'name': 'carrier_change_event_status', 'fields': ('change', 'status')}`
- `carrier_change_event_valid`: `{'name': 'carrier_change_event_valid', 'condition': <Q: (AND: ('status__in', ['PENDING', 'ACCEPTED', 'DECLINED', 'WITHDRAWN']))>}`

## commerce.OrderComplaint

Private case between the buyer, one historically bound seller and authorized support.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `entitlement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `opened_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `status` | `CharField` | False / False | `OPEN` | max_length=16 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `category` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `details` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `resolution` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_order_complaints: Read and resolve private order complaints

- `complaint_one_open_party`: `{'name': 'complaint_one_open_party', 'fields': ('entitlement', 'opened_by'), 'condition': <Q: (AND: ('status', 'OPEN'))>}`
- `complaint_status_closed`: `{'name': 'complaint_status_closed', 'condition': <Q: (OR: (AND: ('closed_at__isnull', True), ('status', 'OPEN')), (AND: ('closed_at__isnull', False), ('status__in', ['RESOLVED', 'WITHDRAWN'])))>}`

## commerce.OrderDeliverySnapshot

Latest validated native fulfillment view; observation time is not carrier delivery time.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `payload` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `native_updated_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `observed_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## commerce.OrderFunds

Manual custody ledger. No PSP authorization, bank transfer or native paid mutation.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `allocation` | `OneToOneField` | True / False | `NOT_PROVIDED` |  | commerce.OrderShopAllocation |
| `status` | `CharField` | False / False | `AWAITING_PAYMENT` | max_length=24 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=24; decimal_places=6 |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `recorded_by` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | accounts.User |
| `buyer_completed` | `BooleanField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_held_order_funds: Record verified platform-held transfers and authorized dispositions

- `order_funds_legacy_unique`: `{'name': 'order_funds_legacy_unique', 'fields': ('placement',), 'condition': <Q: (AND: ('allocation__isnull', True))>}`
- `order_funds_valid`: `{'name': 'order_funds_valid', 'condition': <Q: (AND: ('amount__gt', 0), ('revision__gt', 0), ('status__in', ['AWAITING_PAYMENT', 'HELD', 'RELEASE_READY', 'REFUND_READY', 'PAID_OUT', 'REFUNDED']))>}`

## commerce.OrderGovernanceEvent

Atomic, ordered audit and retry keys; evidence is available only to authorized staff.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `complaint` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | commerce.OrderComplaint |
| `funds` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | commerce.OrderFunds |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=40 |  |
| `evidence_reference` | `UUIDField` | True / False | `NOT_PROVIDED` | max_length=32 |  |
| `message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `governance_event_nonce`: `{'name': 'governance_event_nonce', 'fields': ('actor', 'client_reference')}`

## commerce.OrderPlacement

Durable owner-bound intent before a single irreversible Saleor create request.      Native identifiers are private capabilities. A pending/unknown intent locks     cart writes until read-only reconciliation proves that its order exists.     

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `checkout_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `checkout_token` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `channel_slug` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `state` | `CharField` | False / False | `SUBMITTING` | max_length=32 |  |
| `payment_method` | `CharField` | False / False | `COD` | max_length=24 |  |
| `expected_total` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=24; decimal_places=6 |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `terms_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `seller_snapshot` | `JSONField` | False / False | `list` |  |  |
| `native_order_id` | `CharField` | True / True | `NOT_PROVIDED` | max_length=255 |  |
| `snapshot` | `JSONField` | True / True | `NOT_PROVIDED` |  |  |
| `search_text` | `TextField` | False / True | `` |  |  |
| `attention_reasons` | `JSONField` | False / False | `list` |  |  |
| `failure_code` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `observed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_order_reports: View platform cached order and native payment observation reports; manage_platform_orders: View and reconcile platform orders with customer contact details

- `placement_payment_method`: `{'name': 'placement_payment_method', 'condition': <Q: (AND: ('payment_method__in', ['COD', 'HELD_TRANSFER', 'FUZCAKE_WALLET']))>}`
- `order_placement_owner_reference`: `{'name': 'order_placement_owner_reference', 'fields': ('user', 'client_reference')}`
- `order_one_active_checkout`: `{'name': 'order_one_active_checkout', 'fields': ('checkout_id',), 'condition': <Q: (AND: ('state__in', ['SUBMITTING', 'UNKNOWN', 'CREATED', 'CREATED_REVIEW_REQUIRED']))>}`
- `order_placement_valid_state`: `{'name': 'order_placement_valid_state', 'condition': <Q: (AND: ('state__in', ['SUBMITTING', 'UNKNOWN', 'REJECTED', 'CREATED', 'CREATED_REVIEW_REQUIRED']))>}`
- `order_expected_total_nonnegative`: `{'name': 'order_expected_total_nonnegative', 'condition': <Q: (AND: ('expected_total__gte', 0))>}`

## commerce.OrderReceiptConfirmation

Immutable owner statement about physical receipt, independent of payment and native fulfillment.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `confirmed_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `delivery_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `delivery_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `confirmed_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `review_window_days` | `PositiveIntegerField` | False / False | `default_review_window_days` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `order_receipt_owner_reference`: `{'name': 'order_receipt_owner_reference', 'fields': ('confirmed_by', 'client_reference')}`

## commerce.OrderSellerEntitlement

OrderSellerEntitlement(id, delivery_revision, delivery_override, line_snapshot, line_snapshot_updated_at, placement, store, seller, quantity, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `delivery_revision` | `PositiveIntegerField` | False / False | `` |  |  |
| `delivery_override` | `JSONField` | True / True | `NOT_PROVIDED` |  |  |
| `line_snapshot` | `JSONField` | True / True | `NOT_PROVIDED` |  |  |
| `line_snapshot_updated_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `seller` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `quantity` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `order_seller_entitlement_unique`: `{'name': 'order_seller_entitlement_unique', 'fields': ('placement', 'store')}`
- `order_delivery_revision_valid`: `{'name': 'order_delivery_revision_valid', 'condition': <Q: (OR: (AND: ('delivery_override__isnull', True), ('delivery_revision', 0)), (AND: ('delivery_override__isnull', False), ('delivery_revision__gt', 0)))>}`

## commerce.OrderShopAllocation

Immutable accepted native-price share; not an independent native order or charge.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `seller` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `store_name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=150 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=24; decimal_places=6 |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `order_shop_allocation_unique`: `{'name': 'order_shop_allocation_unique', 'fields': ('placement', 'store')}`
- `order_shop_amount_nonnegative`: `{'name': 'order_shop_amount_nonnegative', 'condition': <Q: (AND: ('amount__gte', 0))>}`

## commerce.OrderShopReceipt

An explicit buyer assertion for one historical seller slice, never all shops.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `entitlement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `confirmed_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `shipment` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.DemoShipment |
| `shipment_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `confirmed_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `review_window_days` | `PositiveIntegerField` | False / False | `default_review_window_days` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `shop_receipt_actor_nonce`: `{'name': 'shop_receipt_actor_nonce', 'fields': ('confirmed_by', 'client_reference')}`
- `shop_receipt_revision_positive`: `{'name': 'shop_receipt_revision_positive', 'condition': <Q: (AND: ('shipment_revision__gte', 1))>}`

## commerce.SandboxPayment

VNPAY sandbox attempt; never a Saleor transaction or evidence of real settlement.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `reference` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `merchant_code` | `CharField` | False / False | `NOT_PROVIDED` | max_length=8 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=12; decimal_places=0 |  |
| `payment_url` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=24 |  |
| `response_code` | `CharField` | False / True | `NOT_PROVIDED` | max_length=2 |  |
| `transaction_status` | `CharField` | False / True | `NOT_PROVIDED` | max_length=2 |  |
| `transaction_number` | `CharField` | False / True | `NOT_PROVIDED` | max_length=15 |  |
| `bank_code` | `CharField` | False / True | `NOT_PROVIDED` | max_length=20 |  |
| `callback_digest` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `paid_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `callback_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `sandbox_payment_owner_reference`: `{'name': 'sandbox_payment_owner_reference', 'fields': ('user', 'client_reference')}`
- `sandbox_payment_positive_amount`: `{'name': 'sandbox_payment_positive_amount', 'condition': <Q: (AND: ('amount__gt', 0))>}`
- `sandbox_payment_valid_status`: `{'name': 'sandbox_payment_valid_status', 'condition': <Q: (AND: ('status__in', ['PENDING', 'SUCCEEDED', 'FAILED', 'REVIEW_REQUIRED']))>}`

## commerce.SellerObligationConfirmation

Immutable seller assertion of completed obligations; not carrier verification.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `funds` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderFunds |
| `entitlement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## commerce.SellerOrderWork

SellerOrderWork(id, shipping_fee, shipping_currency, mode, entitlement, status, revision, snapshot_revision, snapshot_digest, snapshot, observed_at, shipment, created_at, updated_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `shipping_fee` | `DecimalField` | True / True | `NOT_PROVIDED` | max_digits=24; decimal_places=6 |  |
| `shipping_currency` | `CharField` | False / True | `NOT_PROVIDED` | max_length=3 |  |
| `mode` | `CharField` | False / False | `DEMO` | max_length=8; choices=DEMO,MANUAL |  |
| `entitlement` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `status` | `CharField` | False / False | `NEW` | max_length=24 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `snapshot_revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `snapshot_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `observed_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `shipment` | `OneToOneField` | True / True | `NOT_PROVIDED` |  | commerce.DemoShipment |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `sellerorderwork_valid_mode`: `{'name': 'sellerorderwork_valid_mode', 'condition': <Q: (AND: ('mode__in', ['DEMO', 'MANUAL']))>}`
- `seller_work_status`: `{'name': 'seller_work_status', 'condition': <Q: (AND: ('status__in', ['NEW', 'ACCEPTED', 'PACKING', 'READY_FOR_HANDOVER', 'HANDED_OVER']))>}`

## commerce.SellerOrderWorkEvent

Append-only seller audit; buyer projection omits actor, internal notes and private slice snapshots.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `work` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.SellerOrderWork |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `snapshot_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `seller_work_event_reference`: `{'name': 'seller_work_event_reference', 'fields': ('actor', 'client_reference')}`
- `seller_work_event_revision`: `{'name': 'seller_work_event_revision', 'fields': ('work', 'revision')}`

## commerce.StoreDeliveryOption

Seller-published arrangements; external carrier fees are never native checkout charges.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `code` | `SlugField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=150 |  |
| `carrier_code` | `CharField` | False / False | `NOT_PROVIDED` | max_length=30 |  |
| `fee_payer` | `CharField` | False / False | `RECIPIENT` | max_length=20 |  |
| `instructions` | `CharField` | False / False | `NOT_PROVIDED` | max_length=2000 |  |
| `active` | `BooleanField` | False / False | `True` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `store_delivery_code`: `{'name': 'store_delivery_code', 'fields': ('store', 'code')}`
- `store_delivery_payer`: `{'name': 'store_delivery_payer', 'condition': <Q: (AND: ('fee_payer__in', ['RECIPIENT', 'SELLER']))>}`

## commerce.WalletOrderPayment

Order-bound fuzcake credit reservation, never a bank or native charge.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `allocation` | `OneToOneField` | True / False | `NOT_PROVIDED` |  | commerce.OrderShopAllocation |
| `buyer_wallet` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.Wallet |
| `seller_wallet` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.Wallet |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `currency` | `CharField` | False / False | `VND` | max_length=3 |  |
| `terms` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `release_days` | `PositiveSmallIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `RESERVED` | max_length=12 |  |
| `release_review_required` | `BooleanField` | False / False | `` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `debit_entry` | `OneToOneField` | True / False | `NOT_PROVIDED` |  | fuzcake.WalletEntry |
| `credit_entry` | `OneToOneField` | True / False | `NOT_PROVIDED` |  | fuzcake.WalletEntry |
| `completed_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_wallet_payments: View fuzcake credit payment records; manage_wallet_payments: Settle or refund eligible fuzcake credit orders

- `wallet_order_store_unique`: `{'name': 'wallet_order_store_unique', 'fields': ('placement', 'store')}`
- `wallet_order_amount_valid`: `{'name': 'wallet_order_amount_valid', 'condition': <Q: (AND: ('amount__gt', 0), ('currency', 'VND'), ('release_days__gte', 1), ('release_days__lte', 30), ('revision__gte', 1), (NOT (AND: ('buyer_wallet', F(seller_wallet)))))>}`
- `wallet_order_result_valid`: `{'name': 'wallet_order_result_valid', 'condition': <Q: (OR: (AND: ('completed_at__isnull', True), ('credit_entry__isnull', True), ('debit_entry__isnull', True), ('status__in', ['RESERVED', 'HELD'])), (AND: ('completed_at__isnull', False), ('credit_entry__isnull', True), ('debit_entry__isnull', True), ('status__in', ['VOIDED', 'REFUNDED'])), (AND: ('completed_at__isnull', False), ('credit_entry__isnull', False), ('debit_entry__isnull', False), ('status', 'RELEASED')))>}`

## commerce.WalletPaymentEvent

Atomic disposition/retry receipt; system actions have no invented actor.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `payment` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.WalletOrderPayment |
| `actor` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `buyer_balance` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `buyer_held` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `seller_balance` | `DecimalField` | True / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `wallet_payment_actor_nonce`: `{'name': 'wallet_payment_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `wallet_payment_event_revision`: `{'name': 'wallet_payment_event_revision', 'fields': ('payment', 'revision')}`
- `wallet_payment_event_valid`: `{'name': 'wallet_payment_event_valid', 'condition': <Q: (AND: ('buyer_balance__gte', 0), ('buyer_held__gte', 0), ('buyer_held__lte', F(buyer_balance)), ('kind__in', ['RESERVED', 'CREATED', 'VOIDED', 'BUYER_RELEASE', 'ADMIN_RELEASE', 'AUTO_RELEASE', 'REFUNDED', 'BUYER_RECEIPT', 'DISPUTE_OPENED']), ('revision__gte', 1), ('status__in', ['RESERVED', 'HELD', 'VOIDED', 'REFUNDED', 'RELEASED']))>}`

## commerce.WalletPaymentTermsVersion

First-use freeze of an operator-configured wallet policy, never overwritten.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `version` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `terms` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## commerce.WalletSettlementCursor

Round-robin scan checkpoint; blocked early orders cannot starve later ones.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `PositiveSmallIntegerField` | False / False | `1` |  |  |
| `last_id` | `PositiveBigIntegerField` | False / False | `` |  |  |
| `end_id` | `PositiveBigIntegerField` | False / False | `` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `wallet_settlement_cursor_single`: `{'name': 'wallet_settlement_cursor_single', 'condition': <Q: (AND: ('id', 1))>}`

## conversations.CommentAuthorBlock

Private one-way viewing preference and bilateral direct-interaction guard.      An unblocked row is terminal; a later block creates a new row so retry never     restores an old preference. No comment text, contact or peer notification.     

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `target` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `source_comment` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | conversations.ProductComment |
| `source_comment_id_snapshot` | `PositiveBigIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `status` | `CharField` | False / False | `ACTIVE` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `withdrawn_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `expires_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `comment_block_owner_nonce`: `{'name': 'comment_block_owner_nonce', 'fields': ('owner', 'client_reference')}`
- `comment_block_active_pair`: `{'name': 'comment_block_active_pair', 'fields': ('owner', 'target'), 'condition': <Q: (AND: ('status', 'ACTIVE'))>}`
- `comment_block_not_self`: `{'name': 'comment_block_not_self', 'condition': <Q: (NOT (AND: ('owner', F(target))))>}`
- `comment_block_lifecycle`: `{'name': 'comment_block_lifecycle', 'condition': <Q: (OR: (AND: ('expires_at__isnull', True), ('revision', 1), ('status', 'ACTIVE'), ('withdrawn_at__isnull', True)), (AND: ('expires_at__isnull', False), ('revision', 2), ('status', 'WITHDRAWN'), ('withdrawn_at__isnull', False)))>}`

## conversations.CommentModerationEvent

Minimal decision history; never duplicate body, contacts or request payloads.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `comment` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | conversations.ProductComment |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `previous_status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `comment_decision_revision_unique`: `{'name': 'comment_decision_revision_unique', 'fields': ('comment', 'revision')}`

## conversations.DirectAttachment

Metadata only. A private filesystem object is not a database transaction.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `conversation` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | conversations.DirectConversation |
| `message` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | conversations.DirectMessage |
| `command` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | conversations.DirectCommand |
| `storage_key` | `CharField` | False / False | `NOT_PROVIDED` | max_length=160 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `content_type` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `size` | `PositiveBigIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `width` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `height` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `duration` | `DecimalField` | True / False | `NOT_PROVIDED` | max_digits=8; decimal_places=3 |  |
| `state` | `CharField` | False / False | `READY` | max_length=10 |  |
| `expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `purged_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `direct_file_valid`: `{'name': 'direct_file_valid', 'condition': <Q: (AND: ('height__gt', 0), ('size__gt', 0), ('state__in', ['READY', 'ATTACHED', 'DELETED', 'EXPIRED']), ('width__gt', 0))>}`
- `direct_file_attached`: `{'name': 'direct_file_attached', 'condition': <Q: (OR: (NOT (AND: ('state', 'ATTACHED'))), ('message__isnull', False))>}`
- `direct_file_staged`: `{'name': 'direct_file_staged', 'condition': <Q: (OR: (NOT (AND: ('state', 'READY'))), ('message__isnull', True))>}`

## conversations.DirectCommand

Minimal retry/audit identity; never copy message text or file bytes.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `conversation` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | conversations.DirectConversation |
| `message` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | conversations.DirectMessage |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `direct_actor_nonce`: `{'name': 'direct_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `direct_command_revision`: `{'name': 'direct_command_revision', 'fields': ('conversation', 'revision')}`
- `direct_command_valid`: `{'name': 'direct_command_valid', 'condition': <Q: (AND: ('kind__in', ['OPEN', 'SEND', 'EDIT', 'DELETE', 'READ', 'BLOCK', 'UNBLOCK', 'UPLOAD', 'DROP']), ('revision__gte', 1))>}`

## conversations.DirectConversation

A private pair, never a user directory or an administrator inbox.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `low` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `high` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `low_read` | `PositiveBigIntegerField` | False / False | `` |  |  |
| `high_read` | `PositiveBigIntegerField` | False / False | `` |  |  |
| `low_blocked` | `BooleanField` | False / False | `` |  |  |
| `high_blocked` | `BooleanField` | False / False | `` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `direct_unique_pair`: `{'name': 'direct_unique_pair', 'fields': ('low', 'high')}`
- `direct_pair_ordered`: `{'name': 'direct_pair_ordered', 'condition': <Q: (AND: ('low__lt', F(high)), ('revision__gte', 1))>}`

## conversations.DirectMediaSweep

Rotate through owned object names without starving files after a full batch.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `namespace` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `last_name` | `CharField` | False / True | `NOT_PROVIDED` | max_length=80 |  |
| `end_name` | `CharField` | False / True | `NOT_PROVIDED` | max_length=80 |  |

Permissions: Django model permissions only; API scope still applies.



## conversations.DirectMessage

DirectMessage(id, conversation, author, body, reply_to, revision, edited_at, deleted_at, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `conversation` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | conversations.DirectConversation |
| `author` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `body` | `TextField` | False / True | `NOT_PROVIDED` | max_length=10000 |  |
| `reply_to` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | conversations.DirectMessage |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `edited_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `deleted_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `direct_message_revision`: `{'name': 'direct_message_revision', 'condition': <Q: (AND: ('revision__gte', 1))>}`
- `direct_deleted_redacted`: `{'name': 'direct_deleted_redacted', 'condition': <Q: (OR: ('deleted_at__isnull', True), ('body', ''))>}`

## conversations.ProductComment

One root comment or one-level seller reply; body is always plain text.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `product` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | catalog.ManagedProduct |
| `author` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `parent` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | conversations.ProductComment |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `body` | `TextField` | False / True | `NOT_PROVIDED` | max_length=5000 |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=12; choices=PENDING,PUBLISHED,HIDDEN,DELETED |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: moderate_product_comments: Review, publish, hide and redact product comments

- `comment_author_retry_unique`: `{'name': 'comment_author_retry_unique', 'fields': ('author', 'client_reference')}`
- `comment_revision_positive`: `{'name': 'comment_revision_positive', 'condition': <Q: (AND: ('revision__gt', 0))>}`
- `comment_status_valid`: `{'name': 'comment_status_valid', 'condition': <Q: (AND: ('status__in', ['PENDING', 'PUBLISHED', 'HIDDEN', 'DELETED']))>}`
- `comment_deleted_body_empty`: `{'name': 'comment_deleted_body_empty', 'condition': <Q: (OR: (NOT (AND: ('status', 'DELETED'))), ('body', ''))>}`

## fuzcake.AuctionFixture

Five operator-created fictional examples; bids and consent remain separate.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `slot` | `PositiveSmallIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `auction` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | auctions.MarketplaceAuction |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `fuzcake_auction_slot`: `{'name': 'fuzcake_auction_slot', 'condition': <Q: (AND: ('slot__gte', 1), ('slot__lte', 5))>}`

## fuzcake.CatalogImport

One source record and a journal of its confirmed native import steps.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `source_id` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `product` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | catalog.ManagedProduct |
| `source_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `inventory_plan` | `JSONField` | False / False | `dict` |  |  |
| `attributes` | `JSONField` | False / False | `dict` |  |  |
| `completed` | `JSONField` | False / False | `list` |  |  |
| `pending_step` | `CharField` | False / True | `NOT_PROVIDED` | max_length=20 |  |
| `pending_values` | `JSONField` | False / False | `dict` |  |  |
| `ready` | `BooleanField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## fuzcake.CommentVersion

CommentVersion(id, comment, revision, body, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `comment` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.CommunityComment |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `community_comment_version`: `{'name': 'community_comment_version', 'fields': ('comment', 'revision')}`

## fuzcake.CommunityComment

CommunityComment(id, post, author, parent, client_reference, body, revision, hidden, created_at, updated_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `post` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.CommunityPost |
| `author` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `parent` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | fuzcake.CommunityComment |
| `client_reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `hidden` | `BooleanField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `community_comment_nonce`: `{'name': 'community_comment_nonce', 'fields': ('author', 'client_reference')}`

## fuzcake.CommunityPost

Public buying request; private legacy seller proposals are never copied here.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `author` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `title` | `CharField` | False / False | `NOT_PROVIDED` | max_length=180 |  |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `OPEN` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `hidden` | `BooleanField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `community_post_status`: `{'name': 'community_post_status', 'condition': <Q: (AND: ('status__in', ['OPEN', 'CLOSED']))>}`
- `community_post_nonce`: `{'name': 'community_post_nonce', 'fields': ('author', 'client_reference')}`

## fuzcake.GradingFixture

Provenance binding, never a provider endorsement or permission grant.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `key` | `SlugField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `package` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | grading.ServicePackage |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## fuzcake.Persona

Stable seed identity; existence never grants consent or a business permission.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `index` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `user` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## fuzcake.PostVersion

PostVersion(id, post, revision, title, body, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `post` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.CommunityPost |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `title` | `CharField` | False / False | `NOT_PROVIDED` | max_length=180 |  |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `community_post_version`: `{'name': 'community_post_version', 'fields': ('post', 'revision')}`

## fuzcake.ProductReview

Immutable rating of one product in one receipt-confirmed purchase.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `placement` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | commerce.OrderPlacement |
| `receipt` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | commerce.OrderReceiptConfirmation |
| `shop_receipt` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | commerce.OrderShopReceipt |
| `author` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `product_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `entitlement` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | commerce.OrderSellerEntitlement |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `updated_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `stars` | `PositiveSmallIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `body` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `hidden` | `BooleanField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_product_reviews: View product review moderation queues and audit; moderate_product_reviews: Hide or restore product reviews and seller responses

- `product_review_receipt_source`: `{'name': 'product_review_receipt_source', 'condition': <Q: (OR: (AND: ('receipt__isnull', False), ('shop_receipt__isnull', True)), (AND: ('receipt__isnull', True), ('shop_receipt__isnull', False)))>}`
- `product_review_revision_valid`: `{'name': 'product_review_revision_valid', 'condition': <Q: (AND: ('revision__gte', 1))>}`
- `purchase_product_review_once`: `{'name': 'purchase_product_review_once', 'fields': ('placement', 'product_id')}`
- `purchase_product_review_nonce`: `{'name': 'purchase_product_review_nonce', 'fields': ('author', 'client_reference')}`
- `purchase_product_stars`: `{'name': 'purchase_product_stars', 'condition': <Q: (AND: ('stars__gte', 1), ('stars__lte', 5))>}`

## fuzcake.ProductReviewEvent

Revision and retry audit without copying buyer content or order contacts.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `review` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.ProductReview |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `reason` | `CharField` | False / True | `NOT_PROVIDED` | max_length=24 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `product_review_actor_nonce`: `{'name': 'product_review_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `product_review_event_revision`: `{'name': 'product_review_event_revision', 'fields': ('review', 'revision')}`
- `product_review_event_valid`: `{'name': 'product_review_event_valid', 'condition': <Q: (AND: ('kind__in', ['CREATED', 'REPLIED', 'REVIEW_HIDDEN', 'REVIEW_RESTORED', 'REPLY_HIDDEN', 'REPLY_RESTORED']), ('revision__gte', 1))>}`

## fuzcake.ProductReviewReply

One immutable seller response, moderated independently of the purchase rating.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `review` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | fuzcake.ProductReview |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `hidden` | `BooleanField` | False / False | `` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## fuzcake.Wallet

Fuzcake-only VND test credits, never bank funds or production balances.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `balance` | `DecimalField` | False / False | `` | max_digits=18; decimal_places=0 |  |
| `held_balance` | `DecimalField` | False / False | `` | max_digits=18; decimal_places=0 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `fuzcake_wallet_nonnegative`: `{'name': 'fuzcake_wallet_nonnegative', 'condition': <Q: (AND: ('balance__gte', 0))>}`
- `fuzcake_wallet_held_bounds`: `{'name': 'fuzcake_wallet_held_bounds', 'condition': <Q: (AND: ('held_balance__gte', 0), ('held_balance__lte', F(balance)))>}`

## fuzcake.WalletEntry

Immutable test-credit entry; top-ups and order transfers keep separate bindings.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `wallet` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.Wallet |
| `reference` | `CharField` | False / False | `NOT_PROVIDED` | max_length=120 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `fuzcake_wallet_reference`: `{'name': 'fuzcake_wallet_reference', 'fields': ('wallet', 'reference')}`

## fuzcake.WalletTopup

Prepared, owner-bound simulated top-up with an atomic ledger receipt.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `wallet` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | fuzcake.Wallet |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `amount` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `source` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `state` | `CharField` | False / False | `DRAFT` | max_length=12 |  |
| `entry` | `OneToOneField` | True / False | `NOT_PROVIDED` |  | fuzcake.WalletEntry |
| `balance_after` | `DecimalField` | True / False | `NOT_PROVIDED` | max_digits=18; decimal_places=0 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `completed_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `fuzcake_topup_reference`: `{'name': 'fuzcake_topup_reference', 'fields': ('wallet', 'client_reference')}`
- `fuzcake_topup_one_draft`: `{'name': 'fuzcake_topup_one_draft', 'fields': ('wallet',), 'condition': <Q: (AND: ('state', 'DRAFT'))>}`
- `fuzcake_topup_positive`: `{'name': 'fuzcake_topup_positive', 'condition': <Q: (AND: ('amount__gt', 0))>}`
- `fuzcake_topup_result_state`: `{'name': 'fuzcake_topup_result_state', 'condition': <Q: (OR: (AND: ('balance_after__gte', 0), ('balance_after__isnull', False), ('completed_at__isnull', False), ('entry__isnull', False), ('state', 'COMPLETED')), (AND: ('balance_after__isnull', True), ('completed_at__isnull', True), ('entry__isnull', True), ('state__in', ['DRAFT', 'CANCELLED'])))>}`

## grading.BatchEvent

Transactional shipment audit; public messages are explicitly separated from internal notes.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `batch` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingBatch |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `observed_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `public_message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_batch_event_reference`: `{'name': 'grading_batch_event_reference', 'fields': ('batch', 'client_reference')}`
- `grading_batch_event_revision`: `{'name': 'grading_batch_event_revision', 'fields': ('batch', 'revision')}`

## grading.BatchMember

Frozen received-card manifest; cancelling a draft releases only its active allocation.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `batch` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingBatch |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `receipt` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.IntakeReceipt |
| `cards` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `active` | `BooleanField` | False / False | `True` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_one_active_allocation`: `{'name': 'grading_one_active_allocation', 'fields': ('submission',), 'condition': <Q: (AND: ('active', True))>}`
- `grading_batch_submission_unique`: `{'name': 'grading_batch_submission_unique', 'fields': ('batch', 'submission')}`

## grading.BatchProof

Private normalized handover document; only explicitly cleared proofs are shared with members.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `batch` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingBatch |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `owner_visible` | `BooleanField` | False / False | `` |  |  |
| `size` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `uploaded_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_batch_proof_reference`: `{'name': 'grading_batch_proof_reference', 'fields': ('batch', 'client_reference')}`

## grading.BatchProofContent

Bounded immutable JPEG bytes, excluded from ordinary batch queries.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `proof` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | grading.BatchProof |
| `content` | `BinaryField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## grading.GradeSubmitCommand

Actor-bound idempotent command, including atomic batch fanout or explicit delegation.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `operation` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `capacity` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `scope_kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `scope_id` | `PositiveBigIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `affected` | `JSONField` | False / False | `list` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grade_command_actor_nonce`: `{'name': 'grade_command_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `grade_command_capacity`: `{'name': 'grade_command_capacity', 'condition': <Q: (AND: ('capacity__in', ['OPERATOR', 'DELEGATED_OWNER']))>}`

## grading.GradeSubmitEvent

Immutable actual observation or inspection correction, with owner/staff projections.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `journey` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradeSubmitJourney |
| `command` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradeSubmitCommand |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `milestone` | `CharField` | False / False | `NOT_PROVIDED` | max_length=48 |  |
| `card_references` | `JSONField` | False / False | `list` |  |  |
| `before` | `JSONField` | False / False | `dict` |  |  |
| `after` | `JSONField` | False / False | `dict` |  |  |
| `source` | `JSONField` | False / False | `dict` |  |  |
| `occurred_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `public_message` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `reason` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `evidence_reference` | `UUIDField` | True / False | `NOT_PROVIDED` | max_length=32 |  |
| `private_expires_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `redacted_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grade_event_journey_revision`: `{'name': 'grade_event_journey_revision', 'fields': ('journey', 'revision')}`
- `grade_event_command_once`: `{'name': 'grade_event_command_once', 'fields': ('journey', 'command')}`
- `grade_event_kind_valid`: `{'name': 'grade_event_kind_valid', 'condition': <Q: (AND: ('kind__in', ['MILESTONE', 'ADOPTED', 'CHECK_REQUIRED', 'CHECK_RESOLVED', 'OWNER_ACTION', 'PUBLICATION_OBSERVED']), ('revision__gte', 1))>}`

## grading.GradeSubmitJourney

Per-card operational timeline; source custody and consent ledgers stay authoritative.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `submission` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `phase` | `CharField` | False / False | `NOT_STARTED` | max_length=16 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `cards` | `JSONField` | False / False | `dict` |  |  |
| `checks` | `JSONField` | False / False | `dict` |  |  |
| `completed_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_grading_journeys: View private GradeSubmit queues and operational timelines; manage_grading_journeys: Record evidenced GradeSubmit milestones and inspection corrections; operate_fuzcake_grading: Perform explicitly audited fuzcake grading owner and self-operator actions

- `grade_journey_revision_valid`: `{'name': 'grade_journey_revision_valid', 'condition': <Q: (AND: ('revision__gte', 1))>}`
- `grade_journey_phase_valid`: `{'name': 'grade_journey_phase_valid', 'condition': <Q: (OR: (AND: ('completed_at__isnull', False), ('phase', 'COMPLETED')), (AND: ('completed_at__isnull', True), ('phase__in', ['NOT_STARTED', 'ACTIVE', 'CANCELLED'])))>}`

## grading.GradingBatch

Outbound whole-submission manifest with operator-reported shipment progress.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `code` | `SlugField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `package_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `card_count` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `DRAFT` | max_length=16 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `carrier` | `CharField` | False / True | `NOT_PROVIDED` | max_length=100 |  |
| `tracking_number` | `CharField` | False / True | `NOT_PROVIDED` | max_length=100 |  |
| `destination` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `handover_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `proof` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | grading.BatchProof |
| `dispatched_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `last_observed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_grading_batches: Create outbound grading manifests, hand over shipments and report progress

- `grading_batch_valid_status`: `{'name': 'grading_batch_valid_status', 'condition': <Q: (AND: ('status__in', ['DRAFT', 'DISPATCHED', 'IN_TRANSIT', 'DELAYED', 'DELIVERED', 'CANCELLED']))>}`
- `grading_batch_card_count`: `{'name': 'grading_batch_card_count', 'condition': <Q: (AND: ('card_count__gte', 1))>}`

## grading.GradingCase

Private delay/missing inquiry; its outcome never rewrites physical shipment or financial state.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=10 |  |
| `details` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `context` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `OPEN` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `next_update_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: review_grading_cases: Read and review private grading delay and missing-card inquiries

- `grading_case_owner_reference`: `{'name': 'grading_case_owner_reference', 'fields': ('owner', 'client_reference')}`
- `grading_one_active_case`: `{'name': 'grading_one_active_case', 'fields': ('submission',), 'condition': <Q: (AND: ('status__in', ['OPEN', 'IN_REVIEW']))>}`
- `grading_case_kind`: `{'name': 'grading_case_kind', 'condition': <Q: (AND: ('kind__in', ['DELAYED', 'MISSING']))>}`
- `grading_case_status_closed`: `{'name': 'grading_case_status_closed', 'condition': <Q: (OR: (AND: ('closed_at__isnull', True), ('status__in', ['OPEN', 'IN_REVIEW'])), (AND: ('closed_at__isnull', False), ('status__in', ['RESOLVED', 'DISMISSED', 'WITHDRAWN'])))>}`

## grading.GradingCaseEvent

Append-only case timeline, with internal notes omitted from owner projections.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `case` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingCase |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `next_update_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_case_event_revision`: `{'name': 'grading_case_event_revision', 'fields': ('case', 'revision')}`

## grading.GradingListingEvent

Two immutable private lifecycle versions; redaction preserves decision facts and product linkage.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `request` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingListingRequest |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `internal_note` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `evidence_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_listing_event_nonce`: `{'name': 'grading_listing_event_nonce', 'fields': ('actor', 'client_reference')}`
- `grading_listing_event_revision`: `{'name': 'grading_listing_event_revision', 'fields': ('request', 'revision')}`

## grading.GradingListingRequest

Private owner intent for one returned card; approval creates only an unpublished local draft.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `result` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingResult |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `source_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `card_key` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `card_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `terms_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `title` | `CharField` | False / False | `NOT_PROVIDED` | max_length=250 |  |
| `price` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=16; decimal_places=3 |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `condition` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `language` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `seller_note` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `product` | `OneToOneField` | True / True | `NOT_PROVIDED` |  | catalog.ManagedProduct |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `private_expires_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `redacted_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |

Permissions: view_grading_listing_requests: View private post-grading listing requests; review_grading_listing_requests: Review actual post-grading listing requests

- `grading_listing_owner_nonce`: `{'name': 'grading_listing_owner_nonce', 'fields': ('owner', 'client_reference')}`
- `grading_listing_one_active_card`: `{'name': 'grading_listing_one_active_card', 'fields': ('submission', 'card_key'), 'condition': <Q: (AND: ('status__in', ['PENDING', 'APPROVED']))>}`
- `grading_listing_price_currency`: `{'name': 'grading_listing_price_currency', 'condition': <Q: (AND: ('currency__in', ['VND', 'USD', 'EUR']), ('price__gt', 0))>}`
- `grading_listing_lifecycle`: `{'name': 'grading_listing_lifecycle', 'condition': <Q: (OR: (AND: ('closed_at__isnull', True), ('private_expires_at__isnull', True), ('product__isnull', True), ('revision', 1), ('status', 'PENDING')), (AND: ('closed_at__isnull', False), ('private_expires_at__isnull', False), ('revision', 2), ('status__in', ['APPROVED', 'REJECTED', 'WITHDRAWN'])))>}`
- `grading_listing_draft_status`: `{'name': 'grading_listing_draft_status', 'condition': <Q: (OR: (AND: ('product__isnull', False), ('status', 'APPROVED')), (AND: ('product__isnull', True), ('status__in', ['PENDING', 'REJECTED', 'WITHDRAWN'])))>}`

## grading.GradingResult

Immutable manual or demo return report bound to a frozen outbound member.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `mode` | `CharField` | False / False | `DEMO` | max_length=8; choices=DEMO,MANUAL |  |
| `evidence_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `records_checked` | `BooleanField` | False / False | `` |  |  |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `member` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.BatchMember |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `version` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `submission_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `payload` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `unresolved_issues` | `JSONField` | False / False | `list` |  |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `recorded_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: record_grading_results: Record demo and read private grading return reports; record_manual_grading_results: Record actual manually checked grading return reports

- `grading_result_mode_evidence`: `{'name': 'grading_result_mode_evidence', 'condition': <Q: (OR: (AND: ('evidence_reference__isnull', True), ('mode', 'DEMO'), ('records_checked', False)), (AND: ('evidence_reference__isnull', False), ('mode', 'MANUAL'), ('records_checked', True)))>}`
- `grading_result_reference`: `{'name': 'grading_result_reference', 'fields': ('submission', 'client_reference')}`
- `grading_result_version`: `{'name': 'grading_result_version', 'fields': ('submission', 'version')}`
- `grading_result_revision`: `{'name': 'grading_result_revision', 'fields': ('submission', 'submission_revision')}`

## grading.GradingResultDecision

Immutable owner acknowledgment or dispute; follow-up actions are intentions only.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `result` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | grading.GradingResult |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `decision` | `CharField` | False / False | `NOT_PROVIDED` | max_length=10 |  |
| `requested_action` | `CharField` | False / True | `NOT_PROVIDED` | max_length=24 |  |
| `message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `submission_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_result_owner_reference`: `{'name': 'grading_result_owner_reference', 'fields': ('owner', 'client_reference')}`
- `grading_result_decision_action`: `{'name': 'grading_result_decision_action', 'condition': <Q: (OR: (AND: ('decision', 'DISPUTE'), ('requested_action', '')), (AND: ('decision', 'CONFIRM'), ('requested_action__in', ['RETURN_DOMESTIC', 'LIST_FOR_SALE', 'HOLD'])))>}`

## grading.GradingReturnBatch

Actual whole-outbound-manifest return parcel; never a grading result or carrier verification.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `outbound` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | grading.GradingBatch |
| `created_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `manifest` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `DISPATCHED` | max_length=16 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `carrier` | `CharField` | False / False | `NOT_PROVIDED` | max_length=100 |  |
| `tracking_number` | `CharField` | False / False | `NOT_PROVIDED` | max_length=100 |  |
| `dispatched_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `last_observed_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `private_expires_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `redacted_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_grading_return_batches: Record actual international grading return parcels and private evidence

- `return_batch_actor_nonce`: `{'name': 'return_batch_actor_nonce', 'fields': ('created_by', 'client_reference')}`
- `return_batch_revision_positive`: `{'name': 'return_batch_revision_positive', 'condition': <Q: (AND: ('revision__gt', 0))>}`
- `return_batch_status_valid`: `{'name': 'return_batch_status_valid', 'condition': <Q: (AND: ('status__in', ['DISPATCHED', 'IN_TRANSIT', 'DELAYED', 'RECEIVED']))>}`
- `return_batch_terminal_expiry`: `{'name': 'return_batch_terminal_expiry', 'condition': <Q: (OR: (AND: ('private_expires_at__isnull', False), ('status', 'RECEIVED')), (AND: (NOT (AND: ('status', 'RECEIVED'))), ('private_expires_at__isnull', True), ('redacted_at__isnull', True)))>}`

## grading.GradingReturnBatchEvent

Append-only progress; private proof and notes are redacted with the terminal parcel.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `batch` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingReturnBatch |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `observed_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `public_message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `location` | `CharField` | False / True | `NOT_PROVIDED` | max_length=200 |  |
| `internal_note` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `evidence_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `return_batch_event_nonce`: `{'name': 'return_batch_event_nonce', 'fields': ('batch', 'client_reference')}`
- `return_batch_event_revision`: `{'name': 'return_batch_event_revision', 'fields': ('batch', 'revision')}`

## grading.GradingReturnEvent

GradingReturnEvent(id, evidence_reference, request, actor, client_reference, digest, status, revision, observed_at, location, message, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `evidence_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `request` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingReturnRequest |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `observed_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `location` | `CharField` | False / True | `NOT_PROVIDED` | max_length=200 |  |
| `message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_return_event_nonce`: `{'name': 'grading_return_event_nonce', 'fields': ('request', 'client_reference')}`
- `grading_return_event_revision`: `{'name': 'grading_return_event_revision', 'fields': ('request', 'revision')}`

## grading.GradingReturnRequest

GradingReturnRequest(id, mode, submission, decision, owner, client_reference, digest, address_id_snapshot, address_snapshot, card_references, status, revision, carrier, tracking_number, last_observed_at, closed_at, private_expires_at, redacted_at, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `mode` | `CharField` | False / False | `DEMO` | max_length=8; choices=DEMO,MANUAL |  |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `decision` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingResultDecision |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `address_id_snapshot` | `PositiveBigIntegerField` | True / False | `NOT_PROVIDED` |  |  |
| `address_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `card_references` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `REQUESTED` | max_length=20 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `carrier` | `CharField` | False / True | `NOT_PROVIDED` | max_length=100 |  |
| `tracking_number` | `CharField` | False / True | `NOT_PROVIDED` | max_length=100 |  |
| `last_observed_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `private_expires_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `redacted_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_grading_returns: Read private grading demo return addresses and report demo journeys; manage_manual_grading_returns: Read and process actual manual grading returns

- `gradingreturnrequest_valid_mode`: `{'name': 'gradingreturnrequest_valid_mode', 'condition': <Q: (AND: ('mode__in', ['DEMO', 'MANUAL']))>}`
- `grading_return_owner_nonce`: `{'name': 'grading_return_owner_nonce', 'fields': ('owner', 'client_reference')}`
- `grading_one_live_return`: `{'name': 'grading_one_live_return', 'fields': ('submission',), 'condition': <Q: (NOT (AND: ('status', 'CANCELLED')))>}`
- `grading_return_valid_status`: `{'name': 'grading_return_valid_status', 'condition': <Q: (AND: ('status__in', ['REQUESTED', 'PACKED', 'IN_TRANSIT', 'DELAYED', 'DELIVERED', 'OWNER_CONFIRMED', 'CANCELLED']))>}`
- `grading_return_closed_state`: `{'name': 'grading_return_closed_state', 'condition': <Q: (OR: (AND: ('closed_at__isnull', False), ('private_expires_at__isnull', False), ('status__in', ['OWNER_CONFIRMED', 'CANCELLED'])), (AND: ('closed_at__isnull', True), ('private_expires_at__isnull', True), ('status__in', ['REQUESTED', 'PACKED', 'IN_TRANSIT', 'DELAYED', 'DELIVERED'])))>}`

## grading.IntakeImage

Immutable normalized evidence; bytes are separate from ordinary receipt queries.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16 |  |
| `card_reference` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `size` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `uploaded_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_intake_image_reference`: `{'name': 'grading_intake_image_reference', 'fields': ('submission', 'client_reference')}`
- `grading_intake_image_kind`: `{'name': 'grading_intake_image_kind', 'condition': <Q: (AND: ('kind__in', ['PACKAGE', 'LABEL', 'PACKING_LIST', 'FRONT', 'BACK']))>}`

## grading.IntakeImageContent

Bounded JPEG blob committed with its immutable evidence metadata.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `image` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | grading.IntakeImage |
| `content` | `BinaryField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## grading.IntakeReceipt

Immutable physical receipt version, including discrepancy resolution claims.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `payload` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `observed_issues` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `unresolved_issues` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `submission_revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `recorded_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: receive_grading_cards: Record physical grading receipts and read private receipt evidence

- `grading_intake_receipt_reference`: `{'name': 'grading_intake_receipt_reference', 'fields': ('submission', 'client_reference')}`
- `grading_intake_receipt_revision`: `{'name': 'grading_intake_receipt_revision', 'fields': ('submission', 'submission_revision')}`

## grading.PackageRevision

Atomic operator audit snapshot; not activity collection or a public price feed.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `package` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.ServicePackage |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_package_revision_unique`: `{'name': 'grading_package_revision_unique', 'fields': ('package', 'revision')}`

## grading.ServicePackage

Published informational fees with explicit validity and no booking authority.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `code` | `SlugField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `organization` | `CharField` | False / False | `NOT_PROVIDED` | max_length=80 |  |
| `name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=120 |  |
| `description` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `fee_per_card` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=14; decimal_places=2 |  |
| `handling_fee` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=14; decimal_places=2 |  |
| `minimum_cards` | `PositiveIntegerField` | False / False | `1` |  |  |
| `maximum_declared_value` | `DecimalField` | True / True | `NOT_PROVIDED` | max_digits=14; decimal_places=2 |  |
| `business_days_min` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `business_days_max` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `timeline_note` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `delay_notice` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `included_fees` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `excluded_fees` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `source_note` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `valid_from` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `valid_until` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `published` | `BooleanField` | False / False | `` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_service_packages: Manage grading service packages and read revision history

- `grading_package_fees_nonnegative`: `{'name': 'grading_package_fees_nonnegative', 'condition': <Q: (AND: ('fee_per_card__gte', 0), ('handling_fee__gte', 0))>}`
- `grading_package_declared_nonnegative`: `{'name': 'grading_package_declared_nonnegative', 'condition': <Q: (OR: ('maximum_declared_value__isnull', True), ('maximum_declared_value__gte', 0))>}`
- `grading_package_minimum_positive`: `{'name': 'grading_package_minimum_positive', 'condition': <Q: (AND: ('minimum_cards__gte', 1))>}`
- `grading_package_days_ordered`: `{'name': 'grading_package_days_ordered', 'condition': <Q: (AND: ('business_days_min__gte', 1), ('business_days_max__gte', F(business_days_min)))>}`
- `grading_package_validity_ordered`: `{'name': 'grading_package_validity_ordered', 'condition': <Q: (AND: ('valid_until__gt', F(valid_from)))>}`

## grading.Submission

Owner intake request, immutable declarations and current workflow state.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `package` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.ServicePackage |
| `request_digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `cards` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `package_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `policy_snapshot` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `fee_total` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=2 |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `status` | `CharField` | False / False | `SUBMITTED` | max_length=20 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: review_grading_submissions: Review private grading intake requests before physical receipt

- `grading_submission_owner_ref`: `{'name': 'grading_submission_owner_ref', 'fields': ('owner', 'client_reference')}`
- `grading_submission_valid_status`: `{'name': 'grading_submission_valid_status', 'condition': <Q: (AND: ('status__in', ['SUBMITTED', 'IN_REVIEW', 'READY_TO_SEND', 'REJECTED', 'CANCELLED', 'RECEIPT_REVIEW', 'RECEIPT_DISPUTED', 'RECEIPT_CONFIRMED', 'BATCHED', 'SENT_TO_GRADER', 'AT_GRADER', 'RESULT_REVIEW', 'RESULT_DISPUTED', 'RESULT_CONFIRMED']))>}`
- `grading_submission_fee_nonnegative`: `{'name': 'grading_submission_fee_nonnegative', 'condition': <Q: (AND: ('fee_total__gte', 0))>}`

## grading.SubmissionEvent

SubmissionEvent(id, result, receipt, batch, submission, actor, status, reason, message, revision, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `result` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | grading.GradingResult |
| `receipt` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | grading.IntakeReceipt |
| `batch` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | grading.GradingBatch |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `grading_submission_event_revision`: `{'name': 'grading_submission_event_revision', 'fields': ('submission', 'revision')}`

## legal.DocumentVersion

Published text; changing content requires a new version, never an update.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `scope` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12; choices=FUZCAKE,DEPLOYMENT |  |
| `slug` | `CharField` | False / False | `NOT_PROVIDED` | max_length=48 |  |
| `version` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `content` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `published_at` | `DateTimeField` | False / False | `now` |  |  |
| `published_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |

Permissions: Django model permissions only; API scope still applies.

- `legal_document_version_unique`: `{'name': 'legal_document_version_unique', 'fields': ('scope', 'slug', 'version')}`

## legal.Publication

A complete policy collection published atomically, with its original author.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `scope` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12; choices=FUZCAKE,DEPLOYMENT |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `origin` | `CharField` | False / False | `OPERATOR_MANUAL` | max_length=20; choices=OPERATOR_MANUAL,FUZCAKE_SETUP |  |
| `created_at` | `DateTimeField` | False / False | `now` |  |  |
| `created_by` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |

Permissions: publish_policies: Publish and activate versioned platform policies

- `legal_publication_digest_unique`: `{'name': 'legal_publication_digest_unique', 'fields': ('scope', 'digest')}`

## legal.PublicationChange

Audit every activation, including an explicit return to an older collection.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `registry` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | legal.Registry |
| `publication` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | legal.Publication |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `origin` | `CharField` | False / False | `OPERATOR_MANUAL` | max_length=20; choices=OPERATOR_MANUAL,FUZCAKE_SETUP |  |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `created_at` | `DateTimeField` | False / False | `now` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `legal_activation_revision_unique`: `{'name': 'legal_activation_revision_unique', 'fields': ('registry', 'revision')}`

## legal.RegistrationAcceptance

Evidence of the two explicit choices made in one account registration.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `publication` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | legal.Publication |
| `terms` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | legal.DocumentVersion |
| `privacy` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | legal.DocumentVersion |
| `accepted_at` | `DateTimeField` | False / False | `now` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `legal_acceptance_distinct_documents`: `{'name': 'legal_acceptance_distinct_documents', 'condition': <Q: (NOT (AND: ('terms', F(privacy))))>}`

## legal.Registry

Current collection per deployment context; writers serialize on this row.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `scope` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12; choices=FUZCAKE,DEPLOYMENT |  |
| `current` | `ForeignKey` | True / False | `NOT_PROVIDED` |  | legal.Publication |
| `revision` | `PositiveIntegerField` | False / False | `` |  |  |

Permissions: Django model permissions only; API scope still applies.



## moderation.ReportDecision

Atomic decision history, deleted with its case at the retention deadline.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `report` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | moderation.ViolationReport |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `previous_status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=12 |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `report_decision_revision_unique`: `{'name': 'report_decision_revision_unique', 'fields': ('report', 'revision')}`

## moderation.ViolationReport

Immutable allegation; target references are not proof of a violation.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `reporter` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `subject` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `source_actor` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | accounts.User |
| `source_context` | `JSONField` | False / False | `dict` |  |  |
| `private_expires_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `target_kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16; choices=PRODUCT,COMMENT,PRODUCT_REVIEW,PRODUCT_REPLY,STORE,USER,CERTIFICATE,BUYING_REQUEST,SELLER_PROPOSAL |  |
| `target_reference` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `details` | `TextField` | False / False | `NOT_PROVIDED` | max_length=5000 |  |
| `status` | `CharField` | False / False | `OPEN` | max_length=12; choices=OPEN,IN_REVIEW,CONFIRMED,DISMISSED |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `decision_reason` | `CharField` | False / True | `NOT_PROVIDED` | max_length=24 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: review_violation_reports: Read private reports and record moderation decisions; review_certificate_reports: Read and review owner-shared private certificate reports; review_proposal_reports: Read and review recipient-shared private proposal reports

- `report_reporter_retry_unique`: `{'name': 'report_reporter_retry_unique', 'fields': ('reporter', 'client_reference')}`
- `report_revision_positive`: `{'name': 'report_revision_positive', 'condition': <Q: (AND: ('revision__gt', 0))>}`
- `report_kind_valid`: `{'name': 'report_kind_valid', 'condition': <Q: (AND: ('target_kind__in', ['PRODUCT', 'COMMENT', 'STORE', 'USER', 'CERTIFICATE', 'BUYING_REQUEST', 'SELLER_PROPOSAL', 'PRODUCT_REVIEW', 'PRODUCT_REPLY']))>}`
- `report_status_valid`: `{'name': 'report_status_valid', 'condition': <Q: (AND: ('status__in', ['OPEN', 'IN_REVIEW', 'CONFIRMED', 'DISMISSED']))>}`
- `report_private_expiry`: `{'name': 'report_private_expiry', 'condition': <Q: (OR: (AND: ('private_expires_at__isnull', False), ('target_kind__in', ['CERTIFICATE', 'SELLER_PROPOSAL'])), (AND: (NOT (AND: ('target_kind__in', ['CERTIFICATE', 'SELLER_PROPOSAL']))), ('private_expires_at__isnull', True)))>}`

## notifications.MaintenanceLease

MaintenanceLease(name, token, until, cursor)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=50 |  |
| `token` | `CharField` | False / True | `NOT_PROVIDED` | max_length=36 |  |
| `until` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `cursor` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |

Permissions: Django model permissions only; API scope still applies.



## notifications.Notification

Notification(id, user, event, target, read_at, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `event` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | notifications.NotificationEvent |
| `target` | `CharField` | False / False | `NOT_PROVIDED` | max_length=500 |  |
| `read_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `notification_user_event`: `{'name': 'notification_user_event', 'fields': ('user', 'event')}`

## notifications.NotificationEvent

NotificationEvent(id, key, category, kind, title, body, target, audience, created_at, recipient_after, delivered_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `key` | `CharField` | False / False | `NOT_PROVIDED` | max_length=220 |  |
| `category` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20; choices=GRADING,MESSAGES,ORDERS,SELLER_NEWS,AUCTIONS,PRODUCTS,ACCOUNT |  |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=60 |  |
| `title` | `CharField` | False / False | `NOT_PROVIDED` | max_length=250 |  |
| `body` | `CharField` | False / False | `NOT_PROVIDED` | max_length=1000 |  |
| `target` | `CharField` | False / False | `NOT_PROVIDED` | max_length=500 |  |
| `audience` | `JSONField` | False / False | `dict` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `recipient_after` | `PositiveBigIntegerField` | False / False | `` |  |  |
| `delivered_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## notifications.NotificationPreference

NotificationPreference(id, user, category, enabled)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `category` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `enabled` | `BooleanField` | False / False | `True` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `notification_category_preference`: `{'name': 'notification_category_preference', 'fields': ('user', 'category')}`

## notifications.ProductObservation

ProductObservation(product_id, digest, available, observed_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `product_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `available` | `BooleanField` | False / False | `True` |  |  |
| `observed_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## notifications.StoreNews

StoreNews(id, store, author, client_reference, title, body, published, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `author` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `title` | `CharField` | False / False | `NOT_PROVIDED` | max_length=200 |  |
| `body` | `TextField` | False / False | `NOT_PROVIDED` |  |  |
| `published` | `BooleanField` | False / False | `True` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `store_news_author_nonce`: `{'name': 'store_news_author_nonce', 'fields': ('author', 'client_reference')}`

## notifications.Subscription

Subscription(id, user, kind, object_id, label, target, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `kind` | `CharField` | False / False | `NOT_PROVIDED` | max_length=16; choices=STORE,PRODUCT,AUCTION,PREVIEW |  |
| `object_id` | `CharField` | False / False | `NOT_PROVIDED` | max_length=255 |  |
| `label` | `CharField` | False / False | `NOT_PROVIDED` | max_length=250 |  |
| `target` | `CharField` | False / False | `NOT_PROVIDED` | max_length=500 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `notification_subscription_unique`: `{'name': 'notification_subscription_unique', 'fields': ('user', 'kind', 'object_id')}`

## stores.SellerApplication

Owner-submitted application, reviewed only by a dedicated Django permission.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `user` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `store_name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=150 |  |
| `legal_name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=150 |  |
| `business_registration` | `CharField` | False / True | `NOT_PROVIDED` | max_length=100 |  |
| `country` | `CharField` | False / True | `NOT_PROVIDED` | max_length=2 |  |
| `description` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `evidence_reference` | `CharField` | False / True | `NOT_PROVIDED` | max_length=255 |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=20; choices=PENDING,APPROVED,REJECTED,NEEDS_INFO |  |
| `decision_reason` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `submission_version` | `PositiveIntegerField` | False / False | `1` |  |  |
| `reviewed_by` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | accounts.User |
| `reviewed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `submitted_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: review_sellerapplication: Review seller applications

- `seller_application_versions_valid`: `{'name': 'seller_application_versions_valid', 'condition': <Q: (AND: ('revision__gt', 0), ('submission_version__gt', 0), ('submission_version__lte', F(revision)))>}`

## stores.SellerApplicationEvent

Version-bound owner-visible decision history without copies of legal declarations or evidence.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `application` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.SellerApplication |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `action` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `previous_status` | `CharField` | False / True | `NOT_PROVIDED` | max_length=20 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `message` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `submission_version` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `seller_application_event_revision`: `{'name': 'seller_application_event_revision', 'fields': ('application', 'revision')}`
- `seller_application_actor_nonce`: `{'name': 'seller_application_actor_nonce', 'fields': ('actor', 'client_reference'), 'condition': <Q: (AND: ('client_reference__isnull', False))>}`
- `seller_application_event_positive`: `{'name': 'seller_application_event_positive', 'condition': <Q: (AND: ('revision__gt', 0), ('submission_version__gt', 0))>}`
- `seller_application_event_action`: `{'name': 'seller_application_event_action', 'condition': <Q: (AND: ('action__in', ['SUBMITTED', 'RESUBMITTED', 'APPROVED', 'REJECTED', 'NEEDS_INFO']))>}`

## stores.Store

Public storefront with a single immutable owner and separate moderation lock.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `owner` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `name` | `CharField` | False / False | `NOT_PROVIDED` | max_length=150 |  |
| `slug` | `SlugField` | False / False | `NOT_PROVIDED` | max_length=180 |  |
| `description` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `shipping_policy` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `return_policy` | `TextField` | False / True | `NOT_PROVIDED` |  |  |
| `country` | `CharField` | False / True | `NOT_PROVIDED` | max_length=2 |  |
| `is_active` | `BooleanField` | False / False | `True` |  |  |
| `is_suspended` | `BooleanField` | False / False | `` |  |  |
| `status_revision` | `PositiveIntegerField` | False / False | `` |  |  |
| `logo_revision` | `PositiveIntegerField` | False / False | `` |  |  |
| `logo_digest` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `logo_alt` | `CharField` | False / True | `NOT_PROVIDED` | max_length=180 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `updated_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: manage_store_status: Suspend and reinstate stores with versioned status audit



## stores.StoreClosure

Permanent store closure keeps ownership and order history.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `store` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=1000 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `completed_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `last_attempt_at` | `DateTimeField` | True / False | `NOT_PROVIDED` |  |  |
| `failure_code` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |

Permissions: close_store: Permanently close a store and remove its product media

- `store_closure_actor_nonce`: `{'name': 'store_closure_actor_nonce', 'fields': ('actor', 'client_reference')}`

## stores.StoreLogo

Small normalized JPEG in a separate table, atomic with Store logo metadata.      The bounded blob avoids fetching image bytes for ordinary store list queries     and avoids filesystem/DB commit gaps or orphaned uploads for this one image.     It is not a general product media or attachment storage system.     

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `store` | `OneToOneField` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `content` | `BinaryField` | False / False | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.



## stores.StoreStatusEvent

Minimal atomic availability audit; never copy profile text, contact data or report evidence.

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `store` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | stores.Store |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / True | `NOT_PROVIDED` | max_length=64 |  |
| `source` | `CharField` | False / False | `NOT_PROVIDED` | max_length=20 |  |
| `previous_active` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `previous_suspended` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `active` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `suspended` | `BooleanField` | False / False | `NOT_PROVIDED` |  |  |
| `reason` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `store_status_actor_nonce`: `{'name': 'store_status_actor_nonce', 'fields': ('actor', 'client_reference'), 'condition': <Q: (AND: ('client_reference__isnull', False))>}`
- `store_status_revision`: `{'name': 'store_status_revision', 'fields': ('store', 'revision')}`
- `store_status_positive_revision`: `{'name': 'store_status_positive_revision', 'condition': <Q: (AND: ('revision__gt', 0))>}`
- `store_status_changed`: `{'name': 'store_status_changed', 'condition': <Q: (NOT (AND: ('previous_active', F(active)), ('previous_suspended', F(suspended))))>}`
- `store_status_source_valid`: `{'name': 'store_status_source_valid', 'condition': <Q: (AND: ('source__in', ['OWNER', 'ADMIN', 'LEGACY_PROFILE', 'LEGACY_ADMIN']))>}`

## warehouse.Extension

Extension(reference, holding, client_reference, digest, days, fee, original_ends_at, proposed_ends_at, status, revision, message, created_at, closed_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `reference` | `UUIDField` | False / False | `uuid4` | max_length=32 |  |
| `holding` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | warehouse.Holding |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `days` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `fee` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=2 |  |
| `original_ends_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `proposed_ends_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `status` | `CharField` | False / False | `PENDING` | max_length=12 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `storage_extension_nonce`: `{'name': 'storage_extension_nonce', 'fields': ('holding', 'client_reference')}`
- `storage_one_pending_extension`: `{'name': 'storage_one_pending_extension', 'fields': ('holding',), 'condition': <Q: (AND: ('status', 'PENDING'))>}`
- `storage_extension_fee_period`: `{'name': 'storage_extension_fee_period', 'condition': <Q: (AND: ('days__gte', 1), ('fee__gte', 0), ('proposed_ends_at__gt', F(original_ends_at)))>}`
- `storage_extension_lifecycle`: `{'name': 'storage_extension_lifecycle', 'condition': <Q: (OR: (AND: ('closed_at__isnull', True), ('revision', 1), ('status', 'PENDING')), (AND: ('closed_at__isnull', False), ('revision', 2), ('status__in', ['APPROVED', 'REJECTED', 'WITHDRAWN'])))>}`

## warehouse.Holding

Holding(id, submission, result, owner, client_reference, digest, contract, cards, currency, agreed_fee_total, status, revision, total_days, internal_location, stored_at, ends_at, last_observed_at, closed_at, private_expires_at, redacted_at, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `submission` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.Submission |
| `result` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | grading.GradingResult |
| `owner` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `contract` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `cards` | `JSONField` | False / False | `NOT_PROVIDED` |  |  |
| `currency` | `CharField` | False / False | `NOT_PROVIDED` | max_length=3 |  |
| `agreed_fee_total` | `DecimalField` | False / False | `` | max_digits=18; decimal_places=2 |  |
| `status` | `CharField` | False / False | `REQUESTED` | max_length=24 |  |
| `revision` | `PositiveIntegerField` | False / False | `1` |  |  |
| `total_days` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `internal_location` | `CharField` | False / True | `NOT_PROVIDED` | max_length=200 |  |
| `stored_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `ends_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `last_observed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `closed_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `private_expires_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `redacted_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: view_storage: View private storage holdings and custody audit; manage_storage: Receive and hand over actual stored cards and review extensions

- `storage_owner_nonce`: `{'name': 'storage_owner_nonce', 'fields': ('owner', 'client_reference')}`
- `storage_one_live_submission`: `{'name': 'storage_one_live_submission', 'fields': ('submission',), 'condition': <Q: (NOT (AND: ('status', 'CANCELLED')))>}`
- `storage_fee_days_nonnegative`: `{'name': 'storage_fee_days_nonnegative', 'condition': <Q: (AND: ('agreed_fee_total__gte', 0), ('total_days__gte', 1))>}`
- `storage_valid_status`: `{'name': 'storage_valid_status', 'condition': <Q: (AND: ('status__in', ['REQUESTED', 'STORED', 'WITHDRAWAL_REQUESTED', 'RELEASE_READY', 'HANDED_OVER', 'RELEASED', 'CANCELLED']))>}`
- `storage_period_consistent`: `{'name': 'storage_period_consistent', 'condition': <Q: (OR: (AND: ('ends_at__isnull', True), ('status__in', ['REQUESTED', 'CANCELLED']), ('stored_at__isnull', True)), (AND: ('ends_at__gt', F(stored_at)), ('ends_at__isnull', False), ('status__in', ['STORED', 'WITHDRAWAL_REQUESTED', 'RELEASE_READY', 'HANDED_OVER', 'RELEASED']), ('stored_at__isnull', False)))>}`
- `storage_terminal_dates`: `{'name': 'storage_terminal_dates', 'condition': <Q: (OR: (AND: ('closed_at__isnull', False), ('private_expires_at__isnull', False), ('status__in', ['RELEASED', 'CANCELLED'])), (AND: ('closed_at__isnull', True), ('private_expires_at__isnull', True), ('status__in', ['REQUESTED', 'STORED', 'WITHDRAWAL_REQUESTED', 'RELEASE_READY', 'HANDED_OVER'])))>}`

## warehouse.StorageEvent

StorageEvent(id, holding, extension, actor, client_reference, digest, action, status, revision, ends_at, agreed_fee_total, occurred_at, message, internal_note, evidence_reference, created_at)

| Attribute | Storage type | null / blank | Default | Limits / choices | Relation |
|---|---|---|---|---|---|
| `id` | `BigAutoField` | False / True | `NOT_PROVIDED` |  |  |
| `holding` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | warehouse.Holding |
| `extension` | `ForeignKey` | True / True | `NOT_PROVIDED` |  | warehouse.Extension |
| `actor` | `ForeignKey` | False / False | `NOT_PROVIDED` |  | accounts.User |
| `client_reference` | `UUIDField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `digest` | `CharField` | False / False | `NOT_PROVIDED` | max_length=64 |  |
| `action` | `CharField` | False / False | `NOT_PROVIDED` | max_length=32 |  |
| `status` | `CharField` | False / False | `NOT_PROVIDED` | max_length=24 |  |
| `revision` | `PositiveIntegerField` | False / False | `NOT_PROVIDED` |  |  |
| `ends_at` | `DateTimeField` | True / True | `NOT_PROVIDED` |  |  |
| `agreed_fee_total` | `DecimalField` | False / False | `NOT_PROVIDED` | max_digits=18; decimal_places=2 |  |
| `occurred_at` | `DateTimeField` | False / False | `NOT_PROVIDED` |  |  |
| `message` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `internal_note` | `CharField` | False / True | `NOT_PROVIDED` | max_length=1000 |  |
| `evidence_reference` | `UUIDField` | True / True | `NOT_PROVIDED` | max_length=32 |  |
| `created_at` | `DateTimeField` | False / True | `NOT_PROVIDED` |  |  |

Permissions: Django model permissions only; API scope still applies.

- `storage_event_actor_nonce`: `{'name': 'storage_event_actor_nonce', 'fields': ('actor', 'client_reference')}`
- `storage_event_revision`: `{'name': 'storage_event_revision', 'fields': ('holding', 'revision')}`

[🧭 Navigation](../NAVIGATION.md)
