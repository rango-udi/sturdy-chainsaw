[Navigation](../../NAVIGATION.md)

# Order cancellation review and execution

`apps.commerce.cancellations` lưu yêu cầu hủy riêng tư, admin review và đối chiếu kết quả từ Saleor. `cancellation_execution` bổ sung lệnh hủy thực tế, được bật riêng, cho toàn bộ đơn COD chưa thanh toán của người mua hoặc yêu cầu người bán được chứng minh sở hữu toàn bộ đơn. Chỉ COMPLETED khi có native order CANCELED hợp lệ; admin acknowledgment không thay thế bằng chứng native. Không có refund, payment, fulfillment hoặc carrier mutation.

## Quyền và phạm vi

Caller active, cổng order_cancellations bật. Tạo yêu cầu và seller order discovery/refresh còn cần orders.history_enabled. Customer phải sở hữu order local CREATED/CREATED_REVIEW_REQUIRED. Seller phải role SELLER, có OrderSellerEntitlement được chứng minh từ historical checkout/native variant, đúng owner store hiện tại và store không bị suspended. Store đang tạm nghỉ vẫn được xử lý nghĩa vụ đơn cũ. Không suy seller từ SKU, metadata hoặc catalog hiện tại; đơn cũ thiếu mapping không tự được gán seller.

Admin active cần role ADMIN và permission `commerce.manage_order_cancellations`; role/is_staff hoặc quyền quản lý sản phẩm/vận chuyển không đủ. Cấm admin tự review inquiry mình gửi hoặc đơn mình mua. Owner/requester được đối chiếu native outcome của inquiry mình; đây là observation, không phải quyền tự phê duyệt.

Customer và seller chỉ xem inquiry do **chính mình gửi**, kể cả cùng order. Không xem inquiry/ghi chú của người gửi khác. Staff type có requesterId, event staff type có actorId/internalNote; requester type không khai báo các field đó. Native checkout/order/variant IDs, customer contacts/địa chỉ, số tiền và line thuộc store khác không trả qua API này.

## Điều kiện tạo

Server lấy native order ID từ mapping server, dùng app order đọc theo [ORDER_PLACEMENT](ORDER_PLACEMENT.md), kiểm tra checkout/channel/order binding trước lưu. Client gửi expectedOrderUpdatedAt từ snapshot vừa xem, phải khớp native timestamp mới đọc. Tài khoản/store/owner và policy được kiểm tra lại trong transaction sau network read.

Chỉ nhận native status UNCONFIRMED/UNFULFILLED, isPaid=false, chargeStatus=NONE, totalCharged=0 và chưa có customer receipt confirmation. Đơn đã giao/một phần/đã nhận/đã thanh toán không vào luồng pre-fulfillment này; không biến yêu cầu thành refund hoặc return. Nếu native thay đổi, CONFLICT yêu cầu refresh lại order rồi xem xét thao tác mới. UNKNOWN/PENDING placement không thể được hủy bằng cách xóa intent hoặc giải phóng giỏ qua module này.

## Query và seller discovery

| Query | Input | Kết quả |
| --- | --- | --- |
| `myOrderCancellations` | status/first/beforeId opt | Inquiry riêng của requester |
| `adminOrderCancellations` | status/first/beforeId opt | Hàng đợi của admin có permission |
| `myOrderCancellationHistory` | id: ID! req; first/beforeId opt | Event riêng, không actor/internal note |
| `adminOrderCancellationHistory` | id: ID! req; first/beforeId opt | Event có audit fields |
| `mySellerCancellationOrders` | first/beforeId opt | Order summary chỉ theo entitlement của seller |

Page trả items/hasNextPage/endId, mới nhất trước. first bỏ qua/null dùng page_size, 1..page_size; beforeId bỏ qua/null bắt đầu mới nhất, nếu có phải local ID dương signed-64-bit. status bỏ qua/null không lọc, nếu có nhận OPEN/IN_REVIEW/AWAITING_NATIVE_CANCELLATION/COMPLETED/REJECTED/WITHDRAWN. Không trả hồ sơ đã hết closed retention; active inquiries không tự hết hạn.

Seller summary trả id (entitlement local, dùng làm cursor), orderId/storeId/number/nativeStatus/orderUpdatedAt/observedAt/canRequest, source=CACHED_SALEOR_ORDER. Không customer/contact/totals/shared order lines. canRequest chỉ phản ánh điều kiện snapshot gần nhất, không bảo đảm yêu cầu mới được nhận. `refreshMySellerCancellationOrder(orderId:ID!, storeId:ID!)` là mutation query-native tường minh để cập nhật summary trước tạo yêu cầu; trả ok/order/errors. Không nhầm entitlement id với orderId.

Customer dùng myOrder/refreshMyOrder hiện có để lấy updatedAt. Queries list/history không tự gọi native. Nếu refresh lỗi, giữ snapshot và observedAt cũ; không trả trạng thái mới giả.

## Mutation

Tất cả mutation cần session/CSRF. Inquiry operations trả ok/changed/request/errors; request=null khi lỗi. ClientReference UUID dùng cho một operation/payload, giữ nguyên khi retry. req không có mặc định/null.

| Mutation | Input req | Input opt-def |
| --- | --- | --- |
| `requestMyOrderCancellation` | orderId:ID!, clientReference:UUID!, expectedOrderUpdatedAt:DateTime!, reason:String! | message:String, bỏ qua `""`, null sai |
| `requestMySellerOrderCancellation` | Như customer + storeId:ID! | message như trên; kind SELLER cố định phía server |
| `adminReviewOrderCancellation` | id:ID!, clientReference:UUID!, expectedRevision:Int!, status:String!, message:String! | internalNote:String, bỏ qua `""`, null sai |
| `withdrawMyOrderCancellation` | id:ID!, clientReference:UUID!, expectedRevision:Int! | Không có |
| `refreshMyOrderCancellation` | id:ID! | Không có; native query chỉ inquiry của requester |
| `adminRefreshOrderCancellation` | id:ID! | Không có; cần admin permission |

ID là local ID dương signed-64-bit. expectedRevision là số nguyên dương đúng revision inquiry hiện tại. DateTime cần timezone. Text trim, 0..message_max_length, cấm ASCII control/newline; admin message và OTHER reason cần text không rỗng. Message của inquiry/admin được requester đọc, internalNote chỉ staff; không nhập thông tin của khách/store khác vào message.

Reason CUSTOMER: CHANGED_MIND, ORDERED_BY_MISTAKE, WRONG_DETAILS, OTHER. Reason SELLER: OUT_OF_STOCK, UNAVAILABLE, OTHER. reason/kind/order/store/requester không thể sửa trên inquiry đã tạo. Một order chỉ có một inquiry CUSTOMER đang active và mỗi entitlement chỉ một inquiry SELLER active. Customer và seller có thể có inquiry độc lập cùng order; không broadcast giữa hai bên hoặc tự hợp nhất lý do.

## State và đối chiếu

| State | Ý nghĩa và thao tác |
| --- | --- |
| OPEN | Yêu cầu đã lưu, chưa phải đơn đã hủy |
| IN_REVIEW | Admin đã bắt đầu xem; chỉ từ OPEN |
| AWAITING_NATIVE_CANCELLATION | Admin ghi nhận chờ native; không gọi hủy hoặc hoàn tiền |
| REJECTED | Admin từ chối inquiry; không tuyên bố trạng thái order sẽ không đổi |
| WITHDRAWN | Requester rút inquiry ở OPEN/IN_REVIEW; không đảo native cancellation |
| COMPLETED | Native response/query đã xác nhận CANCELED cho inquiry đang active |

Admin có thể chuyển active inquiry sang REJECTED; OPEN/IN_REVIEW sang AWAITING_NATIVE_CANCELLATION khi local snapshot hiện biết vẫn eligible và khớp nativeUpdatedAt được quan sát. Đây là kiểm tra snapshot, **không native compare-and-swap hoặc lời đảm bảo khóa giao hàng/giá/thanh toán**. Nên refresh inquiry trước xem xét. Nếu local order đã biết CANCELED, phải refresh inquiry để đối chiếu, không tự gán status COMPLETED/REJECTED.

Nếu quản trị viên đã hủy trực tiếp trong Saleor, gọi refresh inquiry để xác nhận kết quả. Seller không có quyền hủy các line/store khác của multi-seller order: inquiry của seller không tự làm bất kỳ line nào bị hủy. Nếu native toàn order đã CANCELED, inquiry active chỉ ghi đúng kết quả quan sát; không khẳng định inquiry là nguyên nhân của native change hoặc đã hoàn tiền.

Refresh cập nhật nativeStatus/nativeUpdatedAt/observedAt/attentionReasons và cache order trong một transaction. Nếu còn active và native CANCELED, tăng revision, đóng COMPLETED và ghi event source SALEOR_READ. Không thay checkout link, placement intent, entitlement, receipt, demo shipment hoặc sandbox payment. Native state khác giữ workflow đang active để admin xem xét, đồng thời có attention reason ORDER_NOT_PRE_FULFILLMENT/PAYMENT_REQUIRES_SEPARATE_REVIEW/BUYER_RECEIPT_ALREADY_CONFIRMED khi phù hợp.

Refresh terminal inquiry không sửa outcome lịch sử: REJECTED/WITHDRAWN vẫn giữ nguyên dù native sau đó CANCELED; nativeStatus riêng hiển thị điều mới quan sát. Rút inquiry không bảo đảm ngăn thao tác đã thực hiện ngoài cxtra. AWAITING_NATIVE_CANCELLATION không cho requester tự rút để tránh hứa dừng tác nghiệp đang xử lý.

Request projection trả id/orderId/requesterKind/storeId nullable, status/revision/reason/message/context, nativeStatus/nativeUpdatedAt/observedAt/attentionReasons, source=CANCELLATION_INQUIRY, executionState, nativeWritePerformed, createdAt/updatedAt/closedAt nullable. nativeWritePerformed chỉ true khi chính response của lệnh hủy được xác thực; đối chiếu đọc sau timeout không khẳng định nguồn gây ra thay đổi. Context bất biến chỉ gồm order_number/order_status/order_updated_at lúc tạo, không PII. Event trả id/status/reason/source/message/revision/createdAt; source CXTRA_LOCAL, SALEOR_READ hoặc SALEOR_WRITE.

## Thực thi hủy toàn bộ đơn chưa có native payment

`adminExecuteOrderCancellation(id, clientReference: UUID!, expectedRevision: Int!, expectedOrderUpdatedAt: DateTime!, message: String!, internalNote: String)` dùng local inquiry ID, trả CancellationResult như review. Các tham số khác đều bắt buộc, internalNote mặc định rỗng. Admin active cần **cả** `commerce.manage_order_cancellations` và `commerce.execute_order_cancellations`, cổng chung và `POLICY_ORDER_CANCELLATIONS_EXECUTION_ENABLED=true`. Quyền mới không tự cấp. Cấm tự duyệt inquiry/đơn mua của mình. Template tắt cổng thực thi cho đến khi operator kiểm tra cấu hình native.

Inquiry đã AWAITING_NATIVE_CANCELLATION, không attention reason, placement CREATED đã chứng minh entitlement, revision và timestamp đúng bản đã review. CUSTOMER inquiry có thể hủy toàn bộ đơn của chính người mua. SELLER inquiry còn cần các điều kiện sở hữu toàn bộ đơn dưới đây. Trước gửi lệnh, query native mới phải xác thực identity/checkout/channel, metadata `cxtra.payment_method` khớp COD hoặc HELD_TRANSFER đã lưu, trạng thái UNCONFIRMED/UNFULFILLED, isPaid=false, chargeStatus/authorizeStatus=NONE, totalCharged/totalAuthorized=0, và các danh sách transactions/payments/giftCards/fulfillments đều rỗng. Thiếu dữ liệu cũng từ chối. Không có customer receipt, seller HANDED_OVER hay lịch sử pickup/progress shipment, kể cả shipment về sau đã CANCELED. Customer hold chặn cả legacy shipment không có entitlement; tạo/progress shipment vẫn khóa order như execution.

### Yêu cầu hủy của người bán

Seller tiếp tục dùng `requestMySellerOrderCancellation`, admin review rồi gọi cùng `adminExecuteOrderCancellation`; không cấp quyền native trực tiếp cho seller. Ngoài hai quyền chung, admin cần `commerce.execute_seller_order_cancellations` và `POLICY_ORDER_CANCELLATIONS_SELLER_EXECUTION_ENABLED=true`. Cả hai cổng execution phải bật. Quyền thực thi customer cũ không tự mở rộng sang seller. Template tắt cổng seller; `devctl init` bổ sung biến mới, migration 0011 tạo permission, operator tự cấp cho admin phù hợp.

Với legacy chưa có allocation, server chứng minh **toàn bộ** native lines bằng snapshot store/seller/product/variant/quantity lúc checkout. Mọi snapshot line phải thuộc chính store và requester của inquiry; Counter product/variant/quantity phải bằng toàn bộ native order, tổng quantity bằng entitlement, và không có entitlement khác của order. Extra line chưa gán shop, nhiều shop/người bán, thiếu snapshot, biến thể bị xóa/thay thế hoặc quantity lệch đều bị từ chối với SELLER_ORDER_MAPPING_CHANGED. Không suy quyền từ SKU, tổng tiền giống nhau hay catalog hiện tại. Xóa/sửa catalog sau bán không làm mất bằng chứng lịch sử đã hợp lệ.

Seller phải còn active, role SELLER và đúng owner store không suspended; store tạm nghỉ vẫn giải quyết nghĩa vụ cũ. Kiểm tra scope sau native preflight và lặp lại dưới transaction durable, khóa các User liên quan theo ID tăng dần trước order/inquiry rồi khóa Store. Điều này tuần tự hóa local account/store status changes; không tạo distributed lock ở Saleor. Revocation quyền/cổng được kiểm tra cả khi retry. Nếu SUBMITTING/UNKNOWN đã tồn tại, hold áp dụng toàn order, kể cả legacy shipment không có entitlement, và vẫn có hiệu lực khi tắt API execution.

Đơn có allocation nhiều shop được hủy toàn đơn khi mọi bên đồng ý, đủ fresh proof và chưa bàn giao/giải ngân theo [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md). Legacy nhiều shop và đơn có native payment vẫn chỉ nhận inquiry/review; không có native line cancellation, refund hoặc tự thay thế bằng hủy toàn bộ đơn. Seller chỉ đọc inquiry/history của mình, không customer PII hoặc inquiry của shop/người mua khác. Native cancellation làm thay đổi trạng thái order chung, không broadcast nội dung inquiry riêng tư.

Trình tự: kiểm tra quyền và nonce → native preflight chỉ đọc → transaction **durable** khóa identities/order/inquiry (thêm store với seller), kiểm tra lại trạng thái/scope và lưu execution SUBMITTING + audit/revision → commit → gửi đúng một `orderCancel(id)` → xác thực response/cache và audit. Bao ngoài bằng ATOMIC_REQUESTS hoặc GraphQL atomic mutation bị từ chối trước native write. Không được đổi service sang transaction bao ngoài khiến intent có thể rollback sau khi native đã thực thi.

| executionState | Ý nghĩa và xử lý |
| --- | --- |
| NOT_REQUESTED | Chưa đặt ý định thực thi cho inquiry này |
| SUBMITTING | Ý định đã commit; có thể tiến trình chưa gửi hoặc đã gửi nhưng chưa lưu kết quả |
| UNKNOWN | Lỗi mạng, payload không rõ hoặc lỗi lưu sau native write; giữ inquiry/hold |
| CONFIRMED | Response hợp lệ hoặc native read thấy đúng order CANCELED |
| REJECTED | Native chỉ trả lỗi validation CANNOT_CANCEL_ORDER, không trả order; admin có thể đóng inquiry REJECTED |

Replay đúng actor/UUID/payload chỉ đọc kết quả hiện tại; thay payload bị CONFLICT. Mỗi placement giữ **một latch lâu dài**, kể cả lỗi validation: UUID mới, inquiry mới hoặc cleanup lịch sử không tạo lần gửi thứ hai. UNKNOWN/SUBMITTING không cho admin reject để bỏ hold. Chỉ dùng refresh inquiry để đối chiếu; native chưa CANCELED vẫn unresolved, không có auto-retry/force reset. Nếu không lưu nổi UNKNOWN, API trả CANCELLATION_OUTCOME_UNKNOWN; SUBMITTING đã commit vẫn bảo vệ lần gửi. Khi không xác định được kết quả, operator điều tra Saleor thay vì xóa latch. Cleanup xóa inquiry/events hết hạn và đặt execution.request=null, giữ latch tối thiểu gồm placement/actor/nonce/digest/state/time, không lưu message, PII hoặc raw native response.

**Giới hạn native:** SDL Saleor 3.23.44 của repo và [API orderCancel](https://docs.saleor.io/api-reference/orders/mutations/order-cancel) chỉ nhận id, không có idempotency key hay expected-version. Preflight không khóa được thao tác Saleor/payment/fulfillment từ hệ thống khác. Chỉ bật trong quy trình COD đã kiểm soát các writer/automation đó; không coi snapshot guard là native compare-and-swap, bảo đảm refund hay bảo đảm exactly-once toàn hệ thống. Dịch vụ chỉ gửi orderCancel, không gửi lệnh tài chính nào. Chưa kiểm chứng môi trường Saleor/PostgreSQL thật hoặc hành vi payment plugin; không mở rộng sang đơn có thanh toán dựa trên kiểm thử adapter.

```graphql
mutation ExecuteCancellation($updated: DateTime!) {
  adminExecuteOrderCancellation(
    id: "3", expectedRevision: 2, expectedOrderUpdatedAt: $updated
    clientReference: "a1a4da19-72e8-4123-a9b4-177b0619f3de"
    message: "Cancel the whole unpaid COD order."
    internalNote: "Reviewed the COD-only execution conditions."
  ) {
    ok changed request { id status revision executionState nativeWritePerformed }
    errors { code field message }
  }
}
```

## Retry, transaction và retention

Cùng actor/UUID/payload replay trả inquiry hiện tại, changed=false, không tạo event hoặc gọi native lại khi có bản ghi trước đó. Thay payload/kind/order/store của nonce bị CONFLICT. expectedRevision không buộc khớp cho replay đã commit. Cổng/quyền/active account và input validation vẫn kiểm tra; closed inquiry hết hạn trả CANCELLATION_EXPIRED khi retry key còn được giữ, không tự mở lại.

Lifecycle state/revision và event commit chung; lỗi event rollback cả inquiry/order cache. Native observation không đổi workflow revision nếu không đóng COMPLETED; cached eligibility được kiểm tra lại dưới order lock khi admin chuyển chờ native. Stale native timestamp không ghi lùi order hoặc observation. Network read ở ngoài row locks, identity/scope được kiểm tra lại trước persist.

Thứ tự inquiry write có liên quan order: actor → order → inquiry. Cache observation chỉ khóa/update order, không lấy thêm lock của customer khác, không gây đảo thứ tự customer-lock/order-lock của order service. Withdrawal chỉ actor → inquiry. Đây là local concurrency control, không distributed transaction; SQLite tests không chứng minh PostgreSQL locking.

Active inquiries không tự expire. Terminal inquiry hết closed_retention_days bị ẩn khỏi cả requester/staff API; command `python manage.py prune_order_cancellations` xóa một batch expired terminal requests và events, giữ order/entitlement/active requests. Operator chạy theo lịch vận hành riêng hoặc lặp command đến khi hết; module không tự đăng ký scheduler. Sau purge, retry keys của inquiry/event mất: client không được replay UUID cũ. Riêng execution giữ nonce/digest và per-order latch tối thiểu lâu dài để không cho gửi hủy lần nữa; retry execution đã purge inquiry trả CANCELLATION_EXPIRED. Không xóa nguyên order để dọn inquiry.

## Ví dụ

```graphql
mutation RequestCancellation($updated: DateTime!) {
  requestMyOrderCancellation(
    orderId: "12"
    clientReference: "9e61153c-c15b-44fd-8a58-67c2bc187786"
    expectedOrderUpdatedAt: $updated
    reason: "CHANGED_MIND"
    message: "Please review my cancellation request."
  ) {
    ok changed request { id status revision nativeStatus nativeWritePerformed }
    errors { code field message }
  }
}
```

```graphql
mutation {
  adminReviewOrderCancellation(
    id: "3", expectedRevision: 1
    clientReference: "b5604745-e36d-4644-9d90-bbdc87969b11"
    status: "IN_REVIEW"
    message: "Reviewing this cancellation inquiry."
    internalNote: "Private operator note."
  ) { ok changed request { id status revision } errors { code field message } }
}
```

```graphql
mutation {
  refreshMyOrderCancellation(id: "3") {
    ok changed request { status nativeStatus observedAt attentionReasons }
    errors { code field message }
  }
}
```

COMPLETED chỉ xuất hiện nếu native response/query thực sự trả CANCELED; không có endpoint public fake-success. Demo shipping/vnpay không kích hoạt hủy tự động, không có refund/return API trong module này.

## Cấu hình và lỗi

`.env.template` → `backend/config/modules/order_cancellations.toml` → validated policy. `devctl init` merge biến mới, giữ secrets/data; `devctl up` áp dụng commerce migrations đến 0011. Permission mới không tự gán cho account cũ. Native query/mutation dùng SALEOR_ORDERS_APP_TOKEN đã có với MANAGE_ORDERS, không đưa token cho client.

| Biến POLICY_ORDER_CANCELLATIONS_* | Mặc định template | Giới hạn |
| --- | --- | --- |
| ENABLED | true | boolean |
| EXECUTION_ENABLED | false | boolean, explicit native COD execution |
| SELLER_EXECUTION_ENABLED | false | boolean, additional opt-in for proven whole-order seller inquiries |
| PAGE_SIZE | 20 | 1..100 |
| MESSAGE_MAX_LENGTH | 1000 | 1..3000 |
| MAX_OPEN_REQUESTS | 10 | 1..100 / requester |
| MAX_REQUESTS_PER_ORDER | 5 | 1..20 / requester/order trong access retention |
| MAX_ADMIN_UPDATES | 30 | 1..100 / inquiry; không chặn withdrawal/native completion |
| CLOSED_RETENTION_DAYS | 30 | 1..365 |
| CLEANUP_BATCH_SIZE | 200 | 1..1000 |

Các biến policy phải có, không rỗng/null. publicConfig.orderCancellations xuất enabled/pageSize/messageMaxLength/maxOpenRequests/closedRetentionDays. Tắt cổng không thay data nhưng chặn API; cleanup vẫn dùng retention để dọn terminal data.

CANCELLATION_STATE: order/inquiry chưa đủ điều kiện hoặc transition không hợp lệ. CANCELLATION_LIMIT: active/per-order/admin quota. CANCELLATION_EXPIRED: retry closed request đã hết access retention. CONFLICT: stale quote/revision/UUID/active duplicate; NOT_FOUND không tiết lộ scope của requester khác. Provider/network failure giữ inquiry/cache; lỗi không có nghĩa native đã hủy. Các lỗi auth/input/gate theo registry chung.

## Preparation holds

[SELLER_ORDERS](SELLER_ORDERS.md) kiểm tra active inquiry dưới order lock trước chuyển bước/bàn giao demo. Customer inquiry giữ mọi slice, seller inquiry chỉ giữ entitlement tương ứng; không tiết lộ chi tiết inquiry khác. Đối chiếu native cancellation vẫn độc lập, không tạo cancel/refund từ workflow demo.

## Counterparty agreement and held transfers

`myOrderCancellations` và requester history giữ riêng tư như mô tả trên; `myOrderCancellationAgreements`
là projection riêng cho affected customer/sellers, chỉ chia sẻ reason enum/state/counts cần để quyết định. Private message cũ không được công bố;
requester có thể nhập counterpartyMessage và shareWithCounterparties=true để chia sẻ text riêng cho counterparties.
Requester đồng ý qua request; từng counterparty dùng decideMyOrderCancellation một lần trên request đó.
Rejection đóng request; đủ agreement không tự gửi lệnh hủy. Mỗi native execution đều kiểm đủ consent và không
OPEN complaint dưới order lock; admin không bỏ qua được bước này. Seller request của đơn legacy nhiều shop không thực thi whole-order cancel; đơn có allocation chỉ thực thi sau mọi-party consent và cùng các guard trước bàn giao/giải ngân. Chi tiết ở [ORDER_GOVERNANCE](ORDER_GOVERNANCE.md).

Native cancellation HELD_TRANSFER cần thêm `commerce.execute_held_transfer_cancellations`; không tự cấp quyền này.
Native cancellation nhận COD hoặc HELD_TRANSFER server-bound chưa có payment/fulfillment, metadata phải
khớp paymentMethod đã lưu. Với HELD_TRANSFER, tiền custody không được tự chuyển/hoàn bằng native cancel;
[HELD_TRANSFERS](HELD_TRANSFERS.md) yêu cầu native CANCELED, completed inquiry/consent và operator kiểm tra
riêng trước refund disposition. Cleanup không xóa inquiry/consent trong lúc ledger HELD/RELEASE_READY/REFUND_READY.

## Lưu trọn lịch sử và dọn yêu cầu trên PostgreSQL

OrderCancellationEvent.reason lưu mã hành động nội bộ tối đa 64 ký tự, bao gồm ADMIN_AWAITING_NATIVE_CANCELLATION. Đây là mã server ghi vào lịch sử, khác với reason người dùng chọn khi tạo inquiry. Không cắt mã để vừa một cột ngắn hơn hoặc đổi trạng thái chỉ để ghi được event. Review và event vẫn cùng transaction; local review không tự thực hiện native cancellation.

Migration commerce 0022 mở rộng cột từ 32 lên 64 và giữ nguyên dữ liệu. Người vận hành áp dụng bằng quy trình migrate backend thông thường sau khi sao lưu theo quy trình triển khai; sửa source không tự thay schema của deployment đang dùng. Reverse migration kiểm dữ liệu trước khi thu hẹp: nếu còn reason dài hơn 32, lệnh dừng để bảo toàn audit. Có thể giữ schema mở rộng khi quay code về phiên tương thích; không xóa/cắt lịch sử để ép hạ migration.

Lệnh dọn yêu cầu hết hạn khóa các hàng OrderCancellationRequest được chọn, không khóa phía nullable của phép nối held_funds. Bộ lọc vẫn giữ inquiry có nghĩa vụ HELD/RELEASE_READY/REFUND_READY; event/terminal inquiry trong batch mới bị xóa. Order, financial ledger và latch native cancellation vẫn được giữ theo hợp đồng retention bên trên. Đây là thao tác dọn dữ liệu, không phải quyền gửi lại lệnh hủy hoặc hoàn tiền.

## Mua hàng bằng credit fuzcake

FUZCAKE_WALLET dùng cùng inquiry, party consent và native execution. Operator còn cần commerce.manage_wallet_payments. Admin fuzcake có quyền này được review/execute hồ sơ credit của mình, nhưng vẫn phải có toàn bộ consent và native proof; COD/HELD_TRANSFER giữ guard trước đó. Ledger hoàn credit độc lập: native CONFIRMED không tự báo ví đã hoàn. [WALLET_ORDER_PAYMENTS](WALLET_ORDER_PAYMENTS.md) dùng execution latch vĩnh viễn để giữ bằng chứng hoàn khi inquiry hết retention.

[Navigation](../../NAVIGATION.md)
