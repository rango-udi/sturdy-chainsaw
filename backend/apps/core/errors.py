# SPDX-License-Identifier: AGPL-3.0-only
"""Platform issue registry. Codes are stable; messages never reveal internals."""
from enum import Enum


class ErrorCode(str, Enum):
    ORDER_SHOP_QUOTE_REQUIRED = 'ORDER_SHOP_QUOTE_REQUIRED'
    ORDER_SHOP_QUOTE_CHANGED = 'ORDER_SHOP_QUOTE_CHANGED'
    ORDER_SHOP_ALLOCATION_REQUIRED = 'ORDER_SHOP_ALLOCATION_REQUIRED'
    ORDER_SHOP_ALLOCATION_INVALID = 'ORDER_SHOP_ALLOCATION_INVALID'
    ORDER_CONSENT_REQUIRED = 'ORDER_CONSENT_REQUIRED'
    ORDER_GOVERNANCE_STATE = 'ORDER_GOVERNANCE_STATE'
    ORDER_GOVERNANCE_LIMIT = 'ORDER_GOVERNANCE_LIMIT'

    """Machine-readable categories for business and infrastructure failures."""

    VALIDATION_REQUIRED = 'VALIDATION_REQUIRED'
    VALIDATION_INVALID = 'VALIDATION_INVALID'
    PARAMETER_UNKNOWN = 'PARAMETER_UNKNOWN'
    PARAMETER_TYPE = 'PARAMETER_TYPE'
    METHOD_NOT_ALLOWED = 'METHOD_NOT_ALLOWED'
    CSRF_FAILED = 'CSRF_FAILED'
    TUNNEL_HTTPS_REQUIRED = 'TUNNEL_HTTPS_REQUIRED'
    COMMENT_PRODUCT_UNAVAILABLE = 'COMMENT_PRODUCT_UNAVAILABLE'
    COMMENT_REMOVED = 'COMMENT_REMOVED'
    COMMENT_INTERACTION_UNAVAILABLE = 'COMMENT_INTERACTION_UNAVAILABLE'
    COMMENT_BLOCK_LIMIT = 'COMMENT_BLOCK_LIMIT'
    COMMENT_BLOCK_EXPIRED = 'COMMENT_BLOCK_EXPIRED'
    REPORT_EXPIRED = 'REPORT_EXPIRED'
    REPORT_CONSENT_REQUIRED = 'REPORT_CONSENT_REQUIRED'
    REPORT_MESSAGE_CONSENT_REQUIRED = 'REPORT_MESSAGE_CONSENT_REQUIRED'
    ACCOUNT_PROTECTED = 'ACCOUNT_PROTECTED'
    DIRECT_CONTACT_UNAVAILABLE = 'DIRECT_CONTACT_UNAVAILABLE'
    DIRECT_LIMIT = 'DIRECT_LIMIT'
    DIRECT_MEDIA_UNAVAILABLE = 'DIRECT_MEDIA_UNAVAILABLE'
    DIRECT_MESSAGE_REMOVED = 'DIRECT_MESSAGE_REMOVED'
    AUTH_REQUIRED = 'AUTH_REQUIRED'
    AUTH_INVALID_CREDENTIALS = 'AUTH_INVALID_CREDENTIALS'
    AUTH_FORBIDDEN = 'AUTH_FORBIDDEN'
    TOKEN_INVALID = 'TOKEN_INVALID'
    NOT_FOUND = 'NOT_FOUND'
    CONFLICT = 'CONFLICT'
    RATE_LIMITED = 'RATE_LIMITED'
    PROVIDER_UNAVAILABLE = 'PROVIDER_UNAVAILABLE'
    UPSTREAM_NETWORK = 'UPSTREAM_NETWORK'
    WALLET_INSUFFICIENT_FUNDS = 'WALLET_INSUFFICIENT_FUNDS'
    WALLET_PAYMENT_REVIEW_REQUIRED = 'WALLET_PAYMENT_REVIEW_REQUIRED'
    WALLET_ORDER_STATE = 'WALLET_ORDER_STATE'
    WALLET_RECIPIENT_LIMIT = 'WALLET_RECIPIENT_LIMIT'
    INTERNAL_ERROR = 'INTERNAL_ERROR'
    CART_QUANTITY_EXCEEDED = 'CART_QUANTITY_EXCEEDED'
    CART_PRODUCT_UNAVAILABLE = 'CART_PRODUCT_UNAVAILABLE'
    CART_CHANNEL_UNAVAILABLE = 'CART_CHANNEL_UNAVAILABLE'
    CART_CHANNEL_MISMATCH = 'CART_CHANNEL_MISMATCH'
    CART_LINE_LIMIT = 'CART_LINE_LIMIT'
    CART_REJECTED = 'CART_REJECTED'
    GRADING_INTAKE_POLICY_CHANGED = 'GRADING_INTAKE_POLICY_CHANGED'
    PHONE_DEMO_ACK_REQUIRED = 'PHONE_DEMO_ACK_REQUIRED'
    PHONE_CONTACT_REQUIRED = 'PHONE_CONTACT_REQUIRED'
    PHONE_DEMO_COOLDOWN = 'PHONE_DEMO_COOLDOWN'
    PHONE_DEMO_LIMIT = 'PHONE_DEMO_LIMIT'
    GRADING_RETURN_STATE = 'GRADING_RETURN_STATE'
    GRADING_RETURN_INELIGIBLE = 'GRADING_RETURN_INELIGIBLE'
    GRADING_RETURN_LIMIT = 'GRADING_RETURN_LIMIT'
    GRADING_RETURN_EXPIRED = 'GRADING_RETURN_EXPIRED'
    GRADING_RETURN_ACK_REQUIRED = 'GRADING_RETURN_ACK_REQUIRED'
    IDENTITY_EVIDENCE_FROZEN = 'IDENTITY_EVIDENCE_FROZEN'
    IDENTITY_EVIDENCE_LIMIT = 'IDENTITY_EVIDENCE_LIMIT'
    AUCTION_WITHDRAWAL_STATE = 'AUCTION_WITHDRAWAL_STATE'
    AUCTION_WITHDRAWAL_LIMIT = 'AUCTION_WITHDRAWAL_LIMIT'
    AUCTION_WITHDRAWAL_POLICY = 'AUCTION_WITHDRAWAL_POLICY'
    AUCTION_SIMULATION_STATE = 'AUCTION_SIMULATION_STATE'
    AUCTION_SIMULATION_LIMIT = 'AUCTION_SIMULATION_LIMIT'
    AUCTION_SIMULATION_EXPIRED = 'AUCTION_SIMULATION_EXPIRED'
    AUCTION_SIMULATION_TERMS = 'AUCTION_SIMULATION_TERMS'
    AUCTION_DEMO_GUARANTEE = 'AUCTION_DEMO_GUARANTEE'
    AUCTION_BID_INVALID = 'AUCTION_BID_INVALID'
    AUCTION_PREVIEW_ACK_REQUIRED = 'AUCTION_PREVIEW_ACK_REQUIRED'
    AUCTION_PREVIEW_STATE = 'AUCTION_PREVIEW_STATE'
    AUCTION_PREVIEW_SCAN_LIMIT = 'AUCTION_PREVIEW_SCAN_LIMIT'
    AUCTION_FOLLOW_LIMIT = 'AUCTION_FOLLOW_LIMIT'
    AUCTION_FOLLOW_EXPIRED = 'AUCTION_FOLLOW_EXPIRED'
    AUCTION_PLAN_STATE = 'AUCTION_PLAN_STATE'
    AUCTION_PLAN_PRODUCT = 'AUCTION_PLAN_PRODUCT'
    AUCTION_PLAN_LIMIT = 'AUCTION_PLAN_LIMIT'
    AUCTION_PLAN_EXPIRED = 'AUCTION_PLAN_EXPIRED'
    AUCTION_PLAN_ACK_REQUIRED = 'AUCTION_PLAN_ACK_REQUIRED'
    IDENTITY_STATE = 'IDENTITY_STATE'
    IDENTITY_LIMIT = 'IDENTITY_LIMIT'
    IDENTITY_EXPIRED = 'IDENTITY_EXPIRED'
    REPORT_SCAN_LIMIT = 'REPORT_SCAN_LIMIT'
    REPORT_DATA_UNAVAILABLE = 'REPORT_DATA_UNAVAILABLE'
    SELLER_ORDER_STATE = 'SELLER_ORDER_STATE'
    SELLER_ORDER_HOLD = 'SELLER_ORDER_HOLD'
    SELLER_ORDER_MAPPING_CHANGED = 'SELLER_ORDER_MAPPING_CHANGED'
    SELLER_ORDER_DEMO_ACK_REQUIRED = 'SELLER_ORDER_DEMO_ACK_REQUIRED'
    CANCELLATION_STATE = 'CANCELLATION_STATE'
    COD_COLLECTION_STATE = 'COD_COLLECTION_STATE'
    COD_COLLECTION_LIMIT = 'COD_COLLECTION_LIMIT'
    COD_NATIVE_POSTING_UNKNOWN = 'COD_NATIVE_POSTING_UNKNOWN'
    CANCELLATION_OUTCOME_UNKNOWN = 'CANCELLATION_OUTCOME_UNKNOWN'
    CANCELLATION_LIMIT = 'CANCELLATION_LIMIT'
    CANCELLATION_EXPIRED = 'CANCELLATION_EXPIRED'
    REVIEW_INELIGIBLE = 'REVIEW_INELIGIBLE'
    REVIEW_STATE = 'REVIEW_STATE'
    REVIEW_UPDATE_LIMIT = 'REVIEW_UPDATE_LIMIT'
    GRADING_RESULT_STATE = 'GRADING_RESULT_STATE'
    GRADING_RESULT_LIMIT = 'GRADING_RESULT_LIMIT'
    GRADING_RESULT_UNRESOLVED = 'GRADING_RESULT_UNRESOLVED'
    GRADING_RESULT_ACK_REQUIRED = 'GRADING_RESULT_ACK_REQUIRED'
    GRADING_RESULT_MODE = 'GRADING_RESULT_MODE'
    GRADING_MANUAL_RESULT_ACK_REQUIRED = 'GRADING_MANUAL_RESULT_ACK_REQUIRED'
    DEMO_SHIPMENT_STATE = 'DEMO_SHIPMENT_STATE'
    DEMO_SHIPMENT_LIMIT = 'DEMO_SHIPMENT_LIMIT'
    SANDBOX_ACK_REQUIRED = 'SANDBOX_ACK_REQUIRED'
    SANDBOX_PAYMENT_UNSUPPORTED = 'SANDBOX_PAYMENT_UNSUPPORTED'
    SANDBOX_PAYMENT_LIMIT = 'SANDBOX_PAYMENT_LIMIT'
    ORDER_RECEIPT_ACK_REQUIRED = 'ORDER_RECEIPT_ACK_REQUIRED'
    ORDER_RECEIPT_NOT_READY = 'ORDER_RECEIPT_NOT_READY'
    ORDER_OUTCOME_UNKNOWN = 'ORDER_OUTCOME_UNKNOWN'
    ORDER_REQUEST_NOT_SUBMITTED = 'ORDER_REQUEST_NOT_SUBMITTED'
    ORDER_TERMS_REQUIRED = 'ORDER_TERMS_REQUIRED'
    ORDER_CHECKOUT_INCOMPLETE = 'ORDER_CHECKOUT_INCOMPLETE'
    ORDER_CHANNEL_UNSAFE = 'ORDER_CHANNEL_UNSAFE'
    ORDER_PAYMENT_UNSUPPORTED = 'ORDER_PAYMENT_UNSUPPORTED'
    ORDER_INTEGRATION_UNREADY = 'ORDER_INTEGRATION_UNREADY'
    GRADING_CASE_CONTEXT_CONSENT_REQUIRED = 'GRADING_CASE_CONTEXT_CONSENT_REQUIRED'
    GRADING_CASE_EXPIRED = 'GRADING_CASE_EXPIRED'
    GRADING_CASE_INELIGIBLE = 'GRADING_CASE_INELIGIBLE'
    GRADING_CASE_ACTIVE = 'GRADING_CASE_ACTIVE'
    GRADING_CASE_LIMIT = 'GRADING_CASE_LIMIT'
    GRADING_CASE_UPDATE_LIMIT = 'GRADING_CASE_UPDATE_LIMIT'
    GRADING_CASE_STATE = 'GRADING_CASE_STATE'
    GRADING_BATCH_INELIGIBLE = 'GRADING_BATCH_INELIGIBLE'
    GRADING_RETURN_BATCH_STATE = 'GRADING_RETURN_BATCH_STATE'
    GRADING_RETURN_BATCH_INELIGIBLE = 'GRADING_RETURN_BATCH_INELIGIBLE'
    GRADING_RETURN_BATCH_LIMIT = 'GRADING_RETURN_BATCH_LIMIT'
    GRADING_BATCH_STATE = 'GRADING_BATCH_STATE'
    GRADING_BATCH_LIMIT = 'GRADING_BATCH_LIMIT'
    GRADING_RECEIPT_LIMIT = 'GRADING_RECEIPT_LIMIT'
    GRADING_RECEIPT_UNRESOLVED = 'GRADING_RECEIPT_UNRESOLVED'
    GRADING_TERMS_REQUIRED = 'GRADING_TERMS_REQUIRED'
    GRADING_PACKAGE_CHANGED = 'GRADING_PACKAGE_CHANGED'
    GRADING_PACKAGE_INELIGIBLE = 'GRADING_PACKAGE_INELIGIBLE'
    GRADING_SUBMISSION_LIMIT = 'GRADING_SUBMISSION_LIMIT'
    GRADING_JOURNEY_STATE = 'GRADING_JOURNEY_STATE'
    GRADING_JOURNEY_SOURCE = 'GRADING_JOURNEY_SOURCE'
    GRADING_JOURNEY_LIMIT = 'GRADING_JOURNEY_LIMIT'
    GRADING_JOURNEY_REVIEW_REQUIRED = 'GRADING_JOURNEY_REVIEW_REQUIRED'
    GRADING_SUBMISSION_STATE = 'GRADING_SUBMISSION_STATE'
    GRADING_CURRENCY_MISMATCH = 'GRADING_CURRENCY_MISMATCH'
    BUYING_REQUEST_LIMIT = 'BUYING_REQUEST_LIMIT'
    CHECKOUT_REQUIRED = 'CHECKOUT_REQUIRED'
    CHECKOUT_ADDRESS_INVALID = 'CHECKOUT_ADDRESS_INVALID'
    CHECKOUT_DELIVERY_UNAVAILABLE = 'CHECKOUT_DELIVERY_UNAVAILABLE'
    CHECKOUT_REJECTED = 'CHECKOUT_REJECTED'
    STOCK_INSUFFICIENT = 'STOCK_INSUFFICIENT'
    FAVORITES_LIMIT = 'FAVORITES_LIMIT'
    INTEGRATION_NOT_CONFIGURED = 'INTEGRATION_NOT_CONFIGURED'
    FEATURE_DISABLED = 'FEATURE_DISABLED'
    WORKFLOW_MODE = 'WORKFLOW_MODE'
    STORAGE_STATE = 'STORAGE_STATE'
    GRADING_LISTING_STATE = 'GRADING_LISTING_STATE'
    GRADING_LISTING_LIMIT = 'GRADING_LISTING_LIMIT'
    GRADING_LISTING_EXPIRED = 'GRADING_LISTING_EXPIRED'
    CATALOG_CURRENCY_MISMATCH = 'CATALOG_CURRENCY_MISMATCH'
    STORAGE_LIMIT = 'STORAGE_LIMIT'
    STORAGE_EXPIRED = 'STORAGE_EXPIRED'
    OPERATION_ACK_REQUIRED = 'OPERATION_ACK_REQUIRED'
    ACTIVITY_DATA_UNAVAILABLE = 'ACTIVITY_DATA_UNAVAILABLE'
    ACTIVITY_TYPE_DISABLED = 'ACTIVITY_TYPE_DISABLED'
    ACTIVITY_CONSENT_REQUIRED = 'ACTIVITY_CONSENT_REQUIRED'
    ACTIVITY_STORAGE_BUSY = 'ACTIVITY_STORAGE_BUSY'
    ACTIVITY_STORAGE_UNAVAILABLE = 'ACTIVITY_STORAGE_UNAVAILABLE'
    FEATURE_UNAVAILABLE = 'FEATURE_UNAVAILABLE'


class WarningCode(str, Enum):
    """Non-fatal issue codes that never imply a failed mutation."""

    CART_EXPIRED = 'CART_EXPIRED'
    CART_RECREATED = 'CART_RECREATED'
    CART_ITEMS_UNAVAILABLE = 'CART_ITEMS_UNAVAILABLE'


MESSAGES = {
    ErrorCode.ORDER_SHOP_QUOTE_REQUIRED: 'Review the per-shop allocation and explicitly accept its terms before placing this order.',
    ErrorCode.ORDER_SHOP_QUOTE_CHANGED: 'The shop allocation or its terms changed. Reload the quote and review it again.',
    ErrorCode.ORDER_SHOP_ALLOCATION_REQUIRED: 'Choose the specific shop allocation for this operation.',
    ErrorCode.ORDER_SHOP_ALLOCATION_INVALID: 'The recorded shop allocations require review before money can move.',
    ErrorCode.GRADING_JOURNEY_STATE: 'The milestone is not available from the current card progress.',
    ErrorCode.GRADING_JOURNEY_SOURCE: 'The recorded source does not prove this grading milestone.',
    ErrorCode.GRADING_JOURNEY_LIMIT: 'This grading journey has reached its operational limit.',
    ErrorCode.GRADING_JOURNEY_REVIEW_REQUIRED: 'Resolve the outstanding inspection or support case before completing this journey.',
    ErrorCode.DIRECT_CONTACT_UNAVAILABLE: "This contact is currently unavailable for new messages.",
    ErrorCode.DIRECT_LIMIT: "Your message storage or conversation limit has been reached. Remove unused uploads or contact support.",
    ErrorCode.DIRECT_MEDIA_UNAVAILABLE: "This attachment is unavailable, expired or not ready to send.",
    ErrorCode.DIRECT_MESSAGE_REMOVED: "This message was removed and can no longer be edited.",
    ErrorCode.ORDER_CONSENT_REQUIRED: 'All affected order participants must agree before cancellation execution.',
    ErrorCode.ORDER_GOVERNANCE_STATE: 'The order, complaint or held-funds state does not allow this operation.',
    ErrorCode.ORDER_GOVERNANCE_LIMIT: 'The retained order case or event limit has been reached.',

    ErrorCode.REPORT_CONSENT_REQUIRED: 'Explicit consent to share the selected certificate details with authorized reviewers is required.',
    ErrorCode.REPORT_MESSAGE_CONSENT_REQUIRED: 'Explicit consent to share the selected private proposal with authorized reviewers is required.',
    ErrorCode.GRADING_LISTING_STATE: 'The source result, store or listing request does not allow this operation.',
    ErrorCode.GRADING_LISTING_LIMIT: 'The retained grading listing request limit has been reached.',
    ErrorCode.GRADING_LISTING_EXPIRED: 'Private grading listing request history has expired.',
    ErrorCode.CATALOG_CURRENCY_MISMATCH: 'The expected product currency does not match the configured Saleor channel.',
    ErrorCode.STORAGE_STATE: 'The holding, source result or extension does not allow this storage operation.',
    ErrorCode.STORAGE_LIMIT: 'The storage holding, extension or event limit has been reached.',
    ErrorCode.STORAGE_EXPIRED: 'Private storage history has expired.',
    ErrorCode.WORKFLOW_MODE: 'Use the workflow that matches the stored record provenance.',
    ErrorCode.OPERATION_ACK_REQUIRED: 'Explicit confirmation of actual operations is required.',
    ErrorCode.AUCTION_WITHDRAWAL_STATE: 'The local simulated bid or withdrawal request does not allow this action.',
    ErrorCode.AUCTION_WITHDRAWAL_LIMIT: 'The local bid-withdrawal request limit has been reached.',
    ErrorCode.AUCTION_WITHDRAWAL_POLICY: 'Explicit confirmation of a manual demo-policy review is required.',
    ErrorCode.AUCTION_SIMULATION_STATE: 'The local auction simulation does not allow this action or time window.',
    ErrorCode.AUCTION_SIMULATION_LIMIT: 'The local auction simulation capacity has been reached.',
    ErrorCode.AUCTION_SIMULATION_EXPIRED: 'The local auction simulation access period has expired.',
    ErrorCode.AUCTION_SIMULATION_TERMS: 'Explicit acceptance of the frozen simulation rules is required.',
    ErrorCode.AUCTION_DEMO_GUARANTEE: 'A sufficient confirmed simulated guarantee is required. No real funds are verified.',
    ErrorCode.AUCTION_BID_INVALID: 'The simulated bid must satisfy the minimum amount and exact increment.',
    ErrorCode.AUCTION_PREVIEW_ACK_REQUIRED: 'Explicit public-preview and demo acknowledgment is required.',
    ErrorCode.AUCTION_PREVIEW_STATE: 'The approved configuration cannot publish another demo preview.',
    ErrorCode.AUCTION_PREVIEW_SCAN_LIMIT: 'The visibility scan limit has been reached. Refine the search.',
    ErrorCode.AUCTION_FOLLOW_LIMIT: 'The active or retained demo-preview follow limit has been reached.',
    ErrorCode.AUCTION_FOLLOW_EXPIRED: 'The unfollowed preview record has expired.',
    ErrorCode.AUCTION_PLAN_STATE: 'The demo auction configuration does not allow this action.',
    ErrorCode.AUCTION_PLAN_PRODUCT: 'A current owned and publicly visible product variant is required.',
    ErrorCode.AUCTION_PLAN_LIMIT: 'The auction configuration or event limit has been reached.',
    ErrorCode.AUCTION_PLAN_EXPIRED: 'The terminal auction configuration access period has expired.',
    ErrorCode.AUCTION_PLAN_ACK_REQUIRED: 'Explicit acknowledgment of configuration-only demonstration is required.',
    ErrorCode.IDENTITY_EVIDENCE_FROZEN: 'This identity evidence reference is already reviewed or the image kind is already attached.',
    ErrorCode.IDENTITY_EVIDENCE_LIMIT: 'The private identity evidence image or byte limit has been reached.',
    ErrorCode.COMMENT_INTERACTION_UNAVAILABLE: 'This product-discussion interaction is unavailable.',
    ErrorCode.COMMENT_BLOCK_LIMIT: 'The active or retained comment-block limit has been reached.',
    ErrorCode.COMMENT_BLOCK_EXPIRED: 'The withdrawn comment block has expired.',
    ErrorCode.GRADING_RETURN_STATE: 'The demo return does not allow this transition.',
    ErrorCode.GRADING_RETURN_INELIGIBLE: 'An eligible confirmed whole-submission return decision is required.',
    ErrorCode.GRADING_RETURN_LIMIT: 'The demo return request or timeline limit has been reached.',
    ErrorCode.GRADING_RETURN_EXPIRED: 'The private demo return access period has expired.',
    ErrorCode.GRADING_RETURN_ACK_REQUIRED: 'Explicit demo acknowledgment and address confirmation are required.',
    ErrorCode.PHONE_DEMO_ACK_REQUIRED: 'Explicit acceptance of a simulated phone verification is required.',
    ErrorCode.PHONE_CONTACT_REQUIRED: 'A valid registered phone number is required for this demonstration.',
    ErrorCode.PHONE_DEMO_COOLDOWN: 'Wait for the resend cooldown before requesting another demo code.',
    ErrorCode.IDENTITY_STATE: 'The identity submission does not allow this action.',
    ErrorCode.IDENTITY_LIMIT: 'The identity submission or update limit has been reached.',
    ErrorCode.IDENTITY_EXPIRED: 'The identity submission retention period has expired.',
    ErrorCode.PHONE_DEMO_LIMIT: 'The retained demo challenge limit has been reached. Contact the local operator for cleanup.',
    ErrorCode.REPORT_SCAN_LIMIT: 'This report exceeds the cohort size limit. Choose a shorter date range.',
    ErrorCode.REPORT_DATA_UNAVAILABLE: 'The cached order data is not valid for an exact report. Refresh the affected orders or contact the operator.',
    ErrorCode.SELLER_ORDER_STATE: 'This order cannot move to that step from its current status.',
    ErrorCode.SELLER_ORDER_HOLD: 'This order needs a review before it can continue.',
    ErrorCode.SELLER_ORDER_MAPPING_CHANGED: 'Some items in this order changed. Refresh the order or contact support before continuing.',
    ErrorCode.SELLER_ORDER_DEMO_ACK_REQUIRED: 'Explicit acceptance of a local seller-processing demonstration is required.',
    ErrorCode.CANCELLATION_STATE: 'This order or cancellation inquiry is not eligible for this operation.',
    ErrorCode.COD_COLLECTION_STATE: 'This order or cash record is not eligible for the requested COD collection operation.',
    ErrorCode.COD_COLLECTION_LIMIT: 'This cash record has reached its retained correction limit.',
    ErrorCode.COD_NATIVE_POSTING_UNKNOWN: 'The native cash posting outcome is unresolved. Reconcile the existing order; do not submit another payment.',
    ErrorCode.CANCELLATION_OUTCOME_UNKNOWN: 'The native cancellation outcome is unresolved. Refresh the existing inquiry; do not submit another cancellation.',
    ErrorCode.CANCELLATION_LIMIT: 'The cancellation inquiry or administrative update limit has been reached.',
    ErrorCode.CANCELLATION_EXPIRED: 'This closed cancellation inquiry has expired. Do not automatically resubmit its reference.',
    ErrorCode.REVIEW_INELIGIBLE: 'A receipt-confirmed order with a proven seller mapping is required to review this store.',
    ErrorCode.REVIEW_STATE: 'This review or response cannot be changed in its current state.',
    ErrorCode.REVIEW_UPDATE_LIMIT: 'This review has reached its update limit. Withdrawal remains available.',
    ErrorCode.GRADING_RESULT_STATE: 'This submission is not eligible for a grading result operation.',
    ErrorCode.GRADING_RESULT_LIMIT: 'The grading result version limit has been reached.',
    ErrorCode.GRADING_RESULT_UNRESOLVED: 'Resolve missing-card or identity discrepancies before confirming this result.',
    ErrorCode.GRADING_RESULT_ACK_REQUIRED: 'Explicit acceptance of an operator-demo grading result is required.',
    ErrorCode.GRADING_RESULT_MODE: 'Demo and actual manual grading-result workflows must remain separate.',
    ErrorCode.GRADING_MANUAL_RESULT_ACK_REQUIRED: 'Explicit review of actual grading-result information is required.',
    ErrorCode.DEMO_SHIPMENT_STATE: 'This delivery update is not available from the current status.',
    ErrorCode.DEMO_SHIPMENT_LIMIT: 'This order has reached its delivery record limit. Contact support to continue.',
    ErrorCode.SANDBOX_ACK_REQUIRED: 'Explicit acceptance of a sandbox-only payment demonstration is required.',
    ErrorCode.SANDBOX_PAYMENT_UNSUPPORTED: 'This order amount, currency or state is not supported by the sandbox demonstration.',
    ErrorCode.SANDBOX_PAYMENT_LIMIT: 'The sandbox payment attempt limit has been reached.',
    ErrorCode.ORDER_RECEIPT_ACK_REQUIRED: 'Explicit confirmation that you received this order is required.',
    ErrorCode.ORDER_RECEIPT_NOT_READY: 'The order fulfillment information is not ready for receipt confirmation.',
    ErrorCode.ORDER_OUTCOME_UNKNOWN: 'Order placement may still be processing. Reconcile the existing reference; do not place another order.',
    ErrorCode.ORDER_REQUEST_NOT_SUBMITTED: 'No order request was recorded. Review the checkout details and place your order again.',
    ErrorCode.ORDER_TERMS_REQUIRED: 'Explicit acceptance of the current cash-on-delivery instructions is required.',
    ErrorCode.ORDER_CHECKOUT_INCOMPLETE: 'Complete the shipping checkout details before placing this order.',
    ErrorCode.ORDER_CHANNEL_UNSAFE: 'Order placement requires safe channel settings for confirmation, fulfillment and expiry.',
    ErrorCode.ORDER_PAYMENT_UNSUPPORTED: 'This checkout has payment or gift-card state that is not supported by the COD flow.',
    ErrorCode.ORDER_INTEGRATION_UNREADY: 'Configure a separate active order app with HANDLE_CHECKOUTS, MANAGE_ORDERS and MANAGE_CHANNELS.',

    ErrorCode.GRADING_CASE_CONTEXT_CONSENT_REQUIRED: 'Explicit consent to share the selected shipment context with support reviewers is required.',
    ErrorCode.GRADING_CASE_EXPIRED: 'This closed grading case has expired under the retention policy. Do not automatically resubmit it.',
    ErrorCode.GRADING_CASE_INELIGIBLE: 'A grading inquiry requires a confirmed physical receipt or a later grading stage.',
    ErrorCode.GRADING_CASE_ACTIVE: 'This submission already has an open grading inquiry. Read that case before opening another.',
    ErrorCode.GRADING_CASE_LIMIT: 'The account has reached its open grading inquiry limit.',
    ErrorCode.GRADING_CASE_UPDATE_LIMIT: 'This case has reached its update limit. Contact the operator; closing the inquiry is still available.',
    ErrorCode.GRADING_CASE_STATE: 'This case is closed. Further messages or decisions are not allowed.',

    ErrorCode.GRADING_BATCH_INELIGIBLE: 'The selected submissions are not compatible or no longer eligible for this outbound batch.',
    ErrorCode.GRADING_RETURN_BATCH_STATE: 'This action is not allowed in the current grading return parcel state.',
    ErrorCode.GRADING_RETURN_BATCH_INELIGIBLE: 'The outbound manifest is not eligible for a whole-manifest return parcel.',
    ErrorCode.GRADING_RETURN_BATCH_LIMIT: 'This return parcel has reached its nonterminal progress update limit.',
    ErrorCode.GRADING_BATCH_STATE: 'This action is not allowed in the current outbound batch state.',
    ErrorCode.GRADING_BATCH_LIMIT: 'This batch has reached its shipment proof count or byte limit.',
    ErrorCode.GRADING_RECEIPT_LIMIT: 'This submission has reached its evidence or receipt version limit. Contact the operator.',
    ErrorCode.GRADING_RECEIPT_UNRESOLVED: 'Resolve the receipt discrepancies and record at least one received card before confirmation.',
    ErrorCode.GRADING_INTAKE_POLICY_CHANGED: 'The intake terms or receiving instructions have changed. A new request with explicit acceptance is required.',
    ErrorCode.GRADING_TERMS_REQUIRED: 'Explicit acceptance of the current grading intake terms is required.',
    ErrorCode.GRADING_PACKAGE_CHANGED: 'The grading package has changed. Review the current package before submitting.',
    ErrorCode.GRADING_PACKAGE_INELIGIBLE: 'The declared cards do not meet the selected grading package conditions.',
    ErrorCode.GRADING_SUBMISSION_LIMIT: 'The open grading intake request limit has been reached.',
    ErrorCode.GRADING_SUBMISSION_STATE: 'This action is not allowed in the current grading intake state.',

    ErrorCode.GRADING_CURRENCY_MISMATCH: 'Choose grading packages with the same currency. Currency conversion is not supported.',
    ErrorCode.BUYING_REQUEST_LIMIT: 'Close an existing buying request before publishing another.',
    ErrorCode.CHECKOUT_REQUIRED: 'Add a product to an active cart before preparing checkout.',
    ErrorCode.CHECKOUT_ADDRESS_INVALID: 'Saleor rejected the address. Review the selected address and recipient names.',
    ErrorCode.CHECKOUT_DELIVERY_UNAVAILABLE: 'This delivery option is no longer available. Calculate options again.',
    ErrorCode.CHECKOUT_REJECTED: 'Saleor could not apply this checkout change. Refresh the checkout before retrying.',
    ErrorCode.METHOD_NOT_ALLOWED: 'This HTTP method is not supported for this endpoint.',
    ErrorCode.ACTIVITY_TYPE_DISABLED: 'This activity type is disabled.',
    ErrorCode.ACTIVITY_CONSENT_REQUIRED: 'Explicit consent for the current activity scope is required.',
    ErrorCode.ACTIVITY_STORAGE_BUSY: 'Activity storage is busy. Retry briefly with the same event ID.',
    ErrorCode.ACTIVITY_STORAGE_UNAVAILABLE: 'Activity storage is unavailable. Contact the operator.',
    ErrorCode.REPORT_EXPIRED: 'This report reference has expired under the retention policy. Do not automatically resubmit it.',
    ErrorCode.COMMENT_PRODUCT_UNAVAILABLE: 'Discussion requires a managed product in an active store with public channel visibility.',
    ErrorCode.COMMENT_REMOVED: 'This comment was removed and cannot be restored or recreated with the same reference.',
    ErrorCode.ACCOUNT_PROTECTED: 'Administrative and staff accounts cannot be suspended through this API.',
    ErrorCode.VALIDATION_REQUIRED: 'This field is required.',
    ErrorCode.VALIDATION_INVALID: 'The value does not satisfy the field rules.',
    ErrorCode.PARAMETER_UNKNOWN: 'This parameter is not supported.',
    ErrorCode.PARAMETER_TYPE: 'The parameter has an incorrect type.',
    WarningCode.CART_EXPIRED: 'The saved cart has expired. Add a product to start a new cart.',
    WarningCode.CART_RECREATED: 'The expired cart was replaced with a new cart.',
    WarningCode.CART_ITEMS_UNAVAILABLE: 'Some cart items are unavailable under the current marketplace rules. Reduce or remove them before placing an order.',
    ErrorCode.TUNNEL_HTTPS_REQUIRED: 'Use the configured HTTPS tunnel and preserve the original Host header.',
    ErrorCode.CSRF_FAILED: 'Refresh the CSRF token and retry the request.',
    ErrorCode.AUTH_REQUIRED: 'Sign in to continue.',
    ErrorCode.AUTH_INVALID_CREDENTIALS: 'The login details are incorrect.',
    ErrorCode.AUTH_FORBIDDEN: 'You do not have permission for this action.',
    ErrorCode.TOKEN_INVALID: 'This confirmation code is invalid or has expired. Request a new code and try again.',
    ErrorCode.NOT_FOUND: 'The requested resource was not found.',
    ErrorCode.CONFLICT: 'The value is unavailable or the resource has changed.',
    ErrorCode.RATE_LIMITED: 'You have made several attempts in a short time. Wait a little before trying again.',
    ErrorCode.PROVIDER_UNAVAILABLE: 'The external service is temporarily unavailable.',
    ErrorCode.UPSTREAM_NETWORK: 'The API could not connect to the external service.',
    ErrorCode.WALLET_INSUFFICIENT_FUNDS: 'Your available wallet balance is too low for this order. Top up or choose another payment method.',
    ErrorCode.WALLET_PAYMENT_REVIEW_REQUIRED: 'This wallet payment needs support review before it can continue. Your reserved credit has been kept.',
    ErrorCode.WALLET_ORDER_STATE: 'This wallet payment cannot continue from its current status.',
    ErrorCode.WALLET_RECIPIENT_LIMIT: 'The receiving wallet cannot accept this credit yet. Contact support; your reserved credit has been kept.',
    ErrorCode.INTERNAL_ERROR: 'The request could not be completed.',
    ErrorCode.CART_QUANTITY_EXCEEDED: 'The quantity is outside the allowed range.',
    ErrorCode.CART_PRODUCT_UNAVAILABLE: 'This variant is not available for purchase in this channel.',
    ErrorCode.CART_CHANNEL_UNAVAILABLE: 'The shopping channel is not available.',
    ErrorCode.CART_CHANNEL_MISMATCH: 'The saved cart belongs to another channel. Restore the original channel configuration.',
    ErrorCode.CART_LINE_LIMIT: 'The cart has reached its maximum number of lines. Remove a line first.',
    ErrorCode.CART_REJECTED: 'Saleor could not apply this cart change. Refresh the cart and check the selected variant.',
    ErrorCode.STOCK_INSUFFICIENT: 'The requested quantity exceeds available stock.',
    ErrorCode.FAVORITES_LIMIT: 'Your favorites list is full. Remove a product and try again.',
    ErrorCode.INTEGRATION_NOT_CONFIGURED: 'The Saleor integration token is not configured. Contact the platform operator.',
    ErrorCode.FEATURE_DISABLED: 'This feature is disabled by platform configuration.',
    ErrorCode.ACTIVITY_DATA_UNAVAILABLE: 'Activity collection is not enabled; no statistics are available.',
    ErrorCode.FEATURE_UNAVAILABLE: 'This operation is not enabled.',
}


class DomainError(Exception):
    """Expected safe failure with an optional input path and interpolation data."""

    def __init__(self, code, field=None, message=None, params=None):
        self.code = code
        self.field = field
        self.message = message or MESSAGES[code]
        self.params = params or {}
        super().__init__(self.message)

    def as_dict(self):
        """Return the public issue contract without exception internals."""
        return dict(code=self.code.value, field=self.field, message=self.message,
                    params=self.params, severity='ERROR')
