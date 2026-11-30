[🧭 Navigation](../NAVIGATION.md)

# Domain error code registry

Stable machine codes are separate from translatable messages. ERROR rejects the operation; handle WARNING according to its module. A lost network response may contain no JSON error; keep the UUID and reconcile. GraphQL errors appear in errors[].extensions; domain mutation errors appear in the operation payload errors[].

| Code | Default message |
|---|---|
| `ACCOUNT_PROTECTED` | Administrative and staff accounts cannot be suspended through this API. |
| `ACTIVITY_CONSENT_REQUIRED` | Explicit consent for the current activity scope is required. |
| `ACTIVITY_DATA_UNAVAILABLE` | Activity collection is not enabled; no statistics are available. |
| `ACTIVITY_STORAGE_BUSY` | Activity storage is busy. Retry briefly with the same event ID. |
| `ACTIVITY_STORAGE_UNAVAILABLE` | Activity storage is unavailable. Contact the operator. |
| `ACTIVITY_TYPE_DISABLED` | This activity type is disabled. |
| `AUCTION_BID_INVALID` | The simulated bid must satisfy the minimum amount and exact increment. |
| `AUCTION_DEMO_GUARANTEE` | A sufficient confirmed simulated guarantee is required. No real funds are verified. |
| `AUCTION_FOLLOW_EXPIRED` | The unfollowed preview record has expired. |
| `AUCTION_FOLLOW_LIMIT` | The active or retained demo-preview follow limit has been reached. |
| `AUCTION_PLAN_ACK_REQUIRED` | Explicit acknowledgment of configuration-only demonstration is required. |
| `AUCTION_PLAN_EXPIRED` | The terminal auction configuration access period has expired. |
| `AUCTION_PLAN_LIMIT` | The auction configuration or event limit has been reached. |
| `AUCTION_PLAN_PRODUCT` | A current owned and publicly visible product variant is required. |
| `AUCTION_PLAN_STATE` | The demo auction configuration does not allow this action. |
| `AUCTION_PREVIEW_ACK_REQUIRED` | Explicit public-preview and demo acknowledgment is required. |
| `AUCTION_PREVIEW_SCAN_LIMIT` | The visibility scan limit has been reached. Refine the search. |
| `AUCTION_PREVIEW_STATE` | The approved configuration cannot publish another demo preview. |
| `AUCTION_SIMULATION_EXPIRED` | The local auction simulation access period has expired. |
| `AUCTION_SIMULATION_LIMIT` | The local auction simulation capacity has been reached. |
| `AUCTION_SIMULATION_STATE` | The local auction simulation does not allow this action or time window. |
| `AUCTION_SIMULATION_TERMS` | Explicit acceptance of the frozen simulation rules is required. |
| `AUCTION_WITHDRAWAL_LIMIT` | The local bid-withdrawal request limit has been reached. |
| `AUCTION_WITHDRAWAL_POLICY` | Explicit confirmation of a manual demo-policy review is required. |
| `AUCTION_WITHDRAWAL_STATE` | The local simulated bid or withdrawal request does not allow this action. |
| `AUTH_FORBIDDEN` | You do not have permission for this action. |
| `AUTH_INVALID_CREDENTIALS` | The login details are incorrect. |
| `AUTH_REQUIRED` | Sign in to continue. |
| `BUYING_REQUEST_LIMIT` | Close an existing buying request before publishing another. |
| `CANCELLATION_EXPIRED` | This closed cancellation inquiry has expired. Do not automatically resubmit its reference. |
| `CANCELLATION_LIMIT` | The cancellation inquiry or administrative update limit has been reached. |
| `CANCELLATION_OUTCOME_UNKNOWN` | The native cancellation outcome is unresolved. Refresh the existing inquiry; do not submit another cancellation. |
| `CANCELLATION_STATE` | This order or cancellation inquiry is not eligible for this operation. |
| `CART_CHANNEL_MISMATCH` | The saved cart belongs to another channel. Restore the original channel configuration. |
| `CART_CHANNEL_UNAVAILABLE` | The shopping channel is not available. |
| `CART_EXPIRED` | The saved cart has expired. Add a product to start a new cart. |
| `CART_ITEMS_UNAVAILABLE` | Some cart items are unavailable under the current marketplace rules. Reduce or remove them before placing an order. |
| `CART_LINE_LIMIT` | The cart has reached its maximum number of lines. Remove a line first. |
| `CART_PRODUCT_UNAVAILABLE` | This variant is not available for purchase in this channel. |
| `CART_QUANTITY_EXCEEDED` | The quantity is outside the allowed range. |
| `CART_RECREATED` | The expired cart was replaced with a new cart. |
| `CART_REJECTED` | Saleor could not apply this cart change. Refresh the cart and check the selected variant. |
| `CATALOG_CURRENCY_MISMATCH` | The expected product currency does not match the configured Saleor channel. |
| `CHECKOUT_ADDRESS_INVALID` | Saleor rejected the address. Review the selected address and recipient names. |
| `CHECKOUT_DELIVERY_UNAVAILABLE` | This delivery option is no longer available. Calculate options again. |
| `CHECKOUT_REJECTED` | Saleor could not apply this checkout change. Refresh the checkout before retrying. |
| `CHECKOUT_REQUIRED` | Add a product to an active cart before preparing checkout. |
| `COD_COLLECTION_LIMIT` | This cash record has reached its retained correction limit. |
| `COD_COLLECTION_STATE` | This order or cash record is not eligible for the requested COD collection operation. |
| `COD_NATIVE_POSTING_UNKNOWN` | The native cash posting outcome is unresolved. Reconcile the existing order; do not submit another payment. |
| `COMMENT_BLOCK_EXPIRED` | The withdrawn comment block has expired. |
| `COMMENT_BLOCK_LIMIT` | The active or retained comment-block limit has been reached. |
| `COMMENT_INTERACTION_UNAVAILABLE` | This product-discussion interaction is unavailable. |
| `COMMENT_PRODUCT_UNAVAILABLE` | Discussion requires a managed product in an active store with public channel visibility. |
| `COMMENT_REMOVED` | This comment was removed and cannot be restored or recreated with the same reference. |
| `CONFLICT` | The value is unavailable or the resource has changed. |
| `CSRF_FAILED` | Refresh the CSRF token and retry the request. |
| `DEMO_SHIPMENT_LIMIT` | This order has reached its delivery record limit. Contact support to continue. |
| `DEMO_SHIPMENT_STATE` | This delivery update is not available from the current status. |
| `DIRECT_CONTACT_UNAVAILABLE` | This contact is currently unavailable for new messages. |
| `DIRECT_LIMIT` | Your message storage or conversation limit has been reached. Remove unused uploads or contact support. |
| `DIRECT_MEDIA_UNAVAILABLE` | This attachment is unavailable, expired or not ready to send. |
| `DIRECT_MESSAGE_REMOVED` | This message was removed and can no longer be edited. |
| `FAVORITES_LIMIT` | Your favorites list is full. Remove a product and try again. |
| `FEATURE_DISABLED` | This feature is disabled by platform configuration. |
| `FEATURE_UNAVAILABLE` | This operation is not enabled. |
| `GRADING_BATCH_INELIGIBLE` | The selected submissions are not compatible or no longer eligible for this outbound batch. |
| `GRADING_BATCH_LIMIT` | This batch has reached its shipment proof count or byte limit. |
| `GRADING_BATCH_STATE` | This action is not allowed in the current outbound batch state. |
| `GRADING_CASE_ACTIVE` | This submission already has an open grading inquiry. Read that case before opening another. |
| `GRADING_CASE_CONTEXT_CONSENT_REQUIRED` | Explicit consent to share the selected shipment context with support reviewers is required. |
| `GRADING_CASE_EXPIRED` | This closed grading case has expired under the retention policy. Do not automatically resubmit it. |
| `GRADING_CASE_INELIGIBLE` | A grading inquiry requires a confirmed physical receipt or a later grading stage. |
| `GRADING_CASE_LIMIT` | The account has reached its open grading inquiry limit. |
| `GRADING_CASE_STATE` | This case is closed. Further messages or decisions are not allowed. |
| `GRADING_CASE_UPDATE_LIMIT` | This case has reached its update limit. Contact the operator; closing the inquiry is still available. |
| `GRADING_CURRENCY_MISMATCH` | Choose grading packages with the same currency. Currency conversion is not supported. |
| `GRADING_INTAKE_POLICY_CHANGED` | The intake terms or receiving instructions have changed. A new request with explicit acceptance is required. |
| `GRADING_JOURNEY_LIMIT` | This grading journey has reached its operational limit. |
| `GRADING_JOURNEY_REVIEW_REQUIRED` | Resolve the outstanding inspection or support case before completing this journey. |
| `GRADING_JOURNEY_SOURCE` | The recorded source does not prove this grading milestone. |
| `GRADING_JOURNEY_STATE` | The milestone is not available from the current card progress. |
| `GRADING_LISTING_EXPIRED` | Private grading listing request history has expired. |
| `GRADING_LISTING_LIMIT` | The retained grading listing request limit has been reached. |
| `GRADING_LISTING_STATE` | The source result, store or listing request does not allow this operation. |
| `GRADING_MANUAL_RESULT_ACK_REQUIRED` | Explicit review of actual grading-result information is required. |
| `GRADING_PACKAGE_CHANGED` | The grading package has changed. Review the current package before submitting. |
| `GRADING_PACKAGE_INELIGIBLE` | The declared cards do not meet the selected grading package conditions. |
| `GRADING_RECEIPT_LIMIT` | This submission has reached its evidence or receipt version limit. Contact the operator. |
| `GRADING_RECEIPT_UNRESOLVED` | Resolve the receipt discrepancies and record at least one received card before confirmation. |
| `GRADING_RESULT_ACK_REQUIRED` | Explicit acceptance of an operator-demo grading result is required. |
| `GRADING_RESULT_LIMIT` | The grading result version limit has been reached. |
| `GRADING_RESULT_MODE` | Demo and actual manual grading-result workflows must remain separate. |
| `GRADING_RESULT_STATE` | This submission is not eligible for a grading result operation. |
| `GRADING_RESULT_UNRESOLVED` | Resolve missing-card or identity discrepancies before confirming this result. |
| `GRADING_RETURN_ACK_REQUIRED` | Explicit demo acknowledgment and address confirmation are required. |
| `GRADING_RETURN_BATCH_INELIGIBLE` | The outbound manifest is not eligible for a whole-manifest return parcel. |
| `GRADING_RETURN_BATCH_LIMIT` | This return parcel has reached its nonterminal progress update limit. |
| `GRADING_RETURN_BATCH_STATE` | This action is not allowed in the current grading return parcel state. |
| `GRADING_RETURN_EXPIRED` | The private demo return access period has expired. |
| `GRADING_RETURN_INELIGIBLE` | An eligible confirmed whole-submission return decision is required. |
| `GRADING_RETURN_LIMIT` | The demo return request or timeline limit has been reached. |
| `GRADING_RETURN_STATE` | The demo return does not allow this transition. |
| `GRADING_SUBMISSION_LIMIT` | The open grading intake request limit has been reached. |
| `GRADING_SUBMISSION_STATE` | This action is not allowed in the current grading intake state. |
| `GRADING_TERMS_REQUIRED` | Explicit acceptance of the current grading intake terms is required. |
| `IDENTITY_EVIDENCE_FROZEN` | This identity evidence reference is already reviewed or the image kind is already attached. |
| `IDENTITY_EVIDENCE_LIMIT` | The private identity evidence image or byte limit has been reached. |
| `IDENTITY_EXPIRED` | The identity submission retention period has expired. |
| `IDENTITY_LIMIT` | The identity submission or update limit has been reached. |
| `IDENTITY_STATE` | The identity submission does not allow this action. |
| `INTEGRATION_NOT_CONFIGURED` | The Saleor integration token is not configured. Contact the platform operator. |
| `INTERNAL_ERROR` | The request could not be completed. |
| `METHOD_NOT_ALLOWED` | This HTTP method is not supported for this endpoint. |
| `NOT_FOUND` | The requested resource was not found. |
| `OPERATION_ACK_REQUIRED` | Explicit confirmation of actual operations is required. |
| `ORDER_CHANNEL_UNSAFE` | Order placement requires safe channel settings for confirmation, fulfillment and expiry. |
| `ORDER_CHECKOUT_INCOMPLETE` | Complete the shipping checkout details before placing this order. |
| `ORDER_CONSENT_REQUIRED` | All affected order participants must agree before cancellation execution. |
| `ORDER_GOVERNANCE_LIMIT` | The retained order case or event limit has been reached. |
| `ORDER_GOVERNANCE_STATE` | The order, complaint or held-funds state does not allow this operation. |
| `ORDER_INTEGRATION_UNREADY` | Configure a separate active order app with HANDLE_CHECKOUTS, MANAGE_ORDERS and MANAGE_CHANNELS. |
| `ORDER_OUTCOME_UNKNOWN` | Order placement may still be processing. Reconcile the existing reference; do not place another order. |
| `ORDER_PAYMENT_UNSUPPORTED` | This checkout has payment or gift-card state that is not supported by the COD flow. |
| `ORDER_RECEIPT_ACK_REQUIRED` | Explicit confirmation that you received this order is required. |
| `ORDER_RECEIPT_NOT_READY` | The order fulfillment information is not ready for receipt confirmation. |
| `ORDER_REQUEST_NOT_SUBMITTED` | No order request was recorded. Review the checkout details and place your order again. |
| `ORDER_SHOP_ALLOCATION_INVALID` | The recorded shop allocations require review before money can move. |
| `ORDER_SHOP_ALLOCATION_REQUIRED` | Choose the specific shop allocation for this operation. |
| `ORDER_SHOP_QUOTE_CHANGED` | The shop allocation or its terms changed. Reload the quote and review it again. |
| `ORDER_SHOP_QUOTE_REQUIRED` | Review the per-shop allocation and explicitly accept its terms before placing this order. |
| `ORDER_TERMS_REQUIRED` | Explicit acceptance of the current cash-on-delivery instructions is required. |
| `PARAMETER_TYPE` | The parameter has an incorrect type. |
| `PARAMETER_UNKNOWN` | This parameter is not supported. |
| `PHONE_CONTACT_REQUIRED` | A valid registered phone number is required for this demonstration. |
| `PHONE_DEMO_ACK_REQUIRED` | Explicit acceptance of a simulated phone verification is required. |
| `PHONE_DEMO_COOLDOWN` | Wait for the resend cooldown before requesting another demo code. |
| `PHONE_DEMO_LIMIT` | The retained demo challenge limit has been reached. Contact the local operator for cleanup. |
| `PROVIDER_UNAVAILABLE` | The external service is temporarily unavailable. |
| `RATE_LIMITED` | You have made several attempts in a short time. Wait a little before trying again. |
| `REPORT_CONSENT_REQUIRED` | Explicit consent to share the selected certificate details with authorized reviewers is required. |
| `REPORT_DATA_UNAVAILABLE` | The cached order data is not valid for an exact report. Refresh the affected orders or contact the operator. |
| `REPORT_EXPIRED` | This report reference has expired under the retention policy. Do not automatically resubmit it. |
| `REPORT_MESSAGE_CONSENT_REQUIRED` | Explicit consent to share the selected private proposal with authorized reviewers is required. |
| `REPORT_SCAN_LIMIT` | This report exceeds the cohort size limit. Choose a shorter date range. |
| `REVIEW_INELIGIBLE` | A receipt-confirmed order with a proven seller mapping is required to review this store. |
| `REVIEW_STATE` | This review or response cannot be changed in its current state. |
| `REVIEW_UPDATE_LIMIT` | This review has reached its update limit. Withdrawal remains available. |
| `SANDBOX_ACK_REQUIRED` | Explicit acceptance of a sandbox-only payment demonstration is required. |
| `SANDBOX_PAYMENT_LIMIT` | The sandbox payment attempt limit has been reached. |
| `SANDBOX_PAYMENT_UNSUPPORTED` | This order amount, currency or state is not supported by the sandbox demonstration. |
| `SELLER_ORDER_DEMO_ACK_REQUIRED` | Explicit acceptance of a local seller-processing demonstration is required. |
| `SELLER_ORDER_HOLD` | This order needs a review before it can continue. |
| `SELLER_ORDER_MAPPING_CHANGED` | Some items in this order changed. Refresh the order or contact support before continuing. |
| `SELLER_ORDER_STATE` | This order cannot move to that step from its current status. |
| `STOCK_INSUFFICIENT` | The requested quantity exceeds available stock. |
| `STORAGE_EXPIRED` | Private storage history has expired. |
| `STORAGE_LIMIT` | The storage holding, extension or event limit has been reached. |
| `STORAGE_STATE` | The holding, source result or extension does not allow this storage operation. |
| `TOKEN_INVALID` | This confirmation code is invalid or has expired. Request a new code and try again. |
| `TUNNEL_HTTPS_REQUIRED` | Use the configured HTTPS tunnel and preserve the original Host header. |
| `UPSTREAM_NETWORK` | The API could not connect to the external service. |
| `VALIDATION_INVALID` | The value does not satisfy the field rules. |
| `VALIDATION_REQUIRED` | This field is required. |
| `WALLET_INSUFFICIENT_FUNDS` | Your available wallet balance is too low for this order. Top up or choose another payment method. |
| `WALLET_ORDER_STATE` | This wallet payment cannot continue from its current status. |
| `WALLET_PAYMENT_REVIEW_REQUIRED` | This wallet payment needs support review before it can continue. Your reserved credit has been kept. |
| `WALLET_RECIPIENT_LIMIT` | The receiving wallet cannot accept this credit yet. Contact support; your reserved credit has been kept. |
| `WORKFLOW_MODE` | Use the workflow that matches the stored record provenance. |

[🧭 Navigation](../NAVIGATION.md)
