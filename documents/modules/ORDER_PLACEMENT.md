[🧭 Điều hướng tài liệu](../../NAVIGATION.md)

# COD order placement and customer history

Module `apps.commerce.orders` nối [CHECKOUT_PREPARATION](CHECKOUT_PREPARATION.md) với tạo đơn thực trong Saleor và lịch sử đơn của người mua. Luồng này ghi nhận ý định COD (thanh toán khi nhận hàng), tạo đơn **chưa thanh toán, chờ nhân viên xác nhận**; không gọi payment mutation, đánh dấu đã thu tiền, xác nhận giao hàng, tự fulfillment hoặc hoàn tiền. Thu/đối soát tiền COD và seller fulfilment là nghiệp vụ riêng.

Backend dùng `orderCreateFromCheckout` bằng app server riêng, không `checkoutComplete`, không tạo order bằng ORM Saleor và không dùng quyền catalog để ghi đơn. [Tài liệu Saleor](https://docs.saleor.io/api-reference/orders/mutations/order-create-from-checkout) mô tả operation app này; [API walkthrough](https://docs.saleor.io/quickstart/api) minh họa tạo order bỏ qua bước payment. Tài liệu online có thể khác patch; operation/variables của module theo [SDL Saleor 3.23.44 được pin](../../backend/apps/catalog/tests/fixtures/saleor-3.23.44.graphql).

Mua nhiều shop dùng [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md): báo giá được đồng ý, khoản thanh toán và receipt theo từng shop; một shop giao xong không xác nhận thay toàn đơn.

## Điều kiện và ranh giới

Caller dùng session fuzzy-pancake đang hoạt động; owner và checkout ID lấy từ CartLink, không từ input. Phải có giỏ còn hiệu lực, có sản phẩm, cần shipping, email, shipping/billing address, delivery option và không có preparation issue. `detailsComplete` vẫn không thay native validation: Saleor kiểm tra stock/địa chỉ/shipping/thuế lúc tạo đơn.

Client phải vừa đọc checkout và gửi lại updatedAt, tổng gross, currency, phiên bản hướng dẫn COD và acceptedTerms=true. Server so sánh snapshot trước gửi, không nhận giá/stock tùy ý. Native giá có thể đổi giữa read/create; đây không phải native CAS hoặc khóa giá xuyên hệ thống. Nếu đơn được tạo với tổng khác, đã trả tiền bất ngờ hoặc không còn UNCONFIRMED, local state là CREATED_REVIEW_REQUIRED. **Order đã tồn tại**, không được tự đặt lại. attentionReasons là chẩn đoán lúc đặt, không phải một lệnh khóa fulfillment của Saleor.

Sản phẩm có registry ManagedProduct phải READY, desiredPublished và store/owner còn hoạt động, shop không đình chỉ. Đây là kiểm tra trước gửi; không đồng bộ publication xuyên hệ thống. Sản phẩm native Saleor không có local owner vẫn theo catalog native. Store pause ở đây không chặn API Saleor ngoài cxtra và không thay thế việc kiểm tra ở fulfilment.

COD không hỗ trợ checkout có authorize/charge status khác NONE, gift cards hoặc totalBalance khác số âm của tổng gross; không chuyển từ một flow đã thanh toán sang COD. Module không tạo payment/gateway data. Operator phải đối soát các webhook/automation bên Saleor cho channel COD; các webhook native có thể gửi thông báo order tới khách/staff theo cấu hình Saleor.

Saleor 3.23.44 tính `totalBalance = tổng đã charge − tổng checkout`; checkout chưa thanh toán có balance âm. Adapter chỉ cho phép số âm ở field này, vẫn yêu cầu đúng currency, authorize/charge status NONE và không gift cards. Các amount khác (giá, tổng, tiền đã charge) vẫn không âm. Cách tính được đối chiếu với `saleor/graphql/checkout/types.py::Checkout.resolve_total_balance` của tag 3.23.44, không suy diễn balance là số tiền còn phải thu.

## Cấu hình Saleor và app riêng

1. Chuẩn bị catalog, channel, stock và shipping như các hướng dẫn hiện có. Không destroy dữ liệu hoặc xoay token catalog.
2. Trong Saleor Dashboard, operator tạo app order riêng, chỉ dùng ở server, với **HANDLE_CHECKOUTS, MANAGE_ORDERS, MANAGE_CHANNELS**. Giữ nguyên app/token local do builtin-setup quản lý; không thêm quyền này vào bộ quyền catalog đang được script kiểm tra chặt.
3. Đặt token mới vào `.env`: `SALEOR_ORDERS_APP_TOKEN`. Không gửi token cho browser, seller hoặc GraphQL client của ứng dụng. Token này không được publicConfig trả về.
4. Channel đang dùng phải active, currency khớp giỏ; `automaticallyConfirmAllNewOrders=false` và `automaticallyFulfillNonShippableGiftCard=false`. Module chỉ kiểm tra, không tự sửa channel. Đơn mới phải chờ nhân viên xem và xác nhận trong Saleor.

Có thể kiểm tra trong GraphQL client **native Saleor** bằng app/staff phù hợp, không qua `/graphql/` schema fuzzy-pancake:

```graphql
query {
  app { id isActive permissions { code } }
  channel(slug: "cxtra-demo-vnd") {
    id slug isActive currencyCode
    orderSettings { automaticallyConfirmAllNewOrders automaticallyFulfillNonShippableGiftCard }
  }
}
```

Nếu cần sửa, operator dùng Dashboard hoặc native mutation sau với đúng channel ID; cấu hình này ảnh hưởng đơn mới của channel đó, không phải một toggle riêng cho customer:

```graphql
mutation Configure($id: ID!) {
  channelUpdate(id: $id, input: {orderSettings: {
    automaticallyConfirmAllNewOrders: false
    automaticallyFulfillNonShippableGiftCard: false
  }}) {
    errors { code field }
    channel { id slug }
  }
}
```

Không cần bật allowUnpaidOrders cho operation app này; cờ đó được tài liệu mô tả cho checkoutComplete. Không tự đổi SALEOR_CHANNEL khi còn CartLink đang dùng channel khác. Bật tính năng chỉ sau khi merchant đã công bố và có khả năng xử lý COD; thu/đối soát tiền có contract riêng COD_COLLECTIONS/COD_NATIVE_POSTING; module placement không chia fulfillment theo seller.

## Cấu hình fuzzy-pancake và nâng cấp

Giữ env và dữ liệu, cập nhật source rồi chạy:

```powershell
.\scripts\devctl.cmd init
.\scripts\devctl.cmd up
```

Manifest duy nhất: `backend/config/modules/orders.toml`, giá trị từ `.env`. Mặc định tạo đơn COD tắt, history bật nhưng chỉ có các record đã được module này liên kết:

```dotenv
SALEOR_ORDERS_APP_TOKEN=
POLICY_ORDERS_COD_ENABLED=false
POLICY_ORDERS_HISTORY_ENABLED=true
POLICY_ORDERS_PAGE_SIZE=20
POLICY_ORDERS_MAX_ORDER_LINES=100
POLICY_ORDERS_TERMS_VERSION=cod-v1
POLICY_ORDERS_COD_INSTRUCTIONS=
```

Điền token riêng và hướng dẫn COD thực tế trước khi bật COD_ENABLED=true; không dùng secret hoặc dữ liệu riêng của một customer trong hướng dẫn công khai. Tăng termsVersion khi đổi điều kiện. Khởi động sẽ từ chối COD bật nhưng thiếu hướng dẫn hoặc tắt history. Chạy up sau khi sửa env. Đọc publicConfig.orders để lấy codEnabled/historyEnabled/pageSize/maxOrderLines/termsVersion/codInstructions; không override policy qua input.

| Biến | Giới hạn |
|---|---|
| COD_ENABLED / HISTORY_ENABLED | true/false; tắt tạo mới không ngăn đọc/đối chiếu nếu history vẫn bật |
| PAGE_SIZE | 1–100, mặc định/tối đa một trang |
| MAX_ORDER_LINES | 1–100, bound provider response trước khi công bố |
| TERMS_VERSION | 1–64 ASCII chữ/số/._- |
| COD_INSTRUCTIONS | Tối đa 3000 ký tự; khi bật COD phải có nội dung |

App preflight kiểm tra active app và đủ ba quyền; kiểm tra channel, payment state và quyền query orders đều diễn ra trước khi tạo intent. Không phải đổi token 64 ký tự, seed hay sửa channel tự động. ORDER_INTEGRATION_UNREADY/INTEGRATION_NOT_CONFIGURED cần operator kiểm tra app riêng, không chạy repair token catalog để giải quyết.

## Operation và ownership

| API fuzzy-pancake tại POST /graphql/ | Ý nghĩa |
|---|---|
| placeMyCodOrder | Lưu intent bền vững rồi gửi **một** native create request |
| myPendingOrderPlacement | Đọc intent chưa rõ kết quả của owner sau reload, trả cả clientReference riêng tư; null nếu không có |
| myOrderPlacement(clientReference) | Đọc kết quả intent của chính caller, kể cả chưa biết order có tồn tại không |
| reconcileMyOrderPlacement(clientReference) | Chỉ query native bằng checkout token/channel server-bound, không tạo order lần nữa |
| myOrders(first, beforeId, after, filter, order) | Lịch sử riêng của người mua, có tìm kiếm, lọc, tổng số kết quả và phân trang từ dữ liệu đơn đã lưu |
| myOrder(id) | Đọc snapshot local của đúng owner |
| refreshMyOrder(id) | Native query order server-bound, kiểm tra checkout/channel/ID, cập nhật snapshot |

Không nhận native checkout/order ID, ownerId, channel, query, token hoặc redirect URL từ customer. Native ID có tính chất capability nên không xuất hiện trong output. `id` order cxtra là ID OrderPlacement nội bộ; order number là số hiển thị do Saleor cấp. Ownership không dựa vào email, metadata Saleor hoặc role ADMIN. Query owner không mở rộng scope cho admin; điều hành order native dùng công cụ/quyền Saleor riêng.

History chỉ bao gồm đơn được module này tạo/đối chiếu và liên kết với account, không tự nhận đơn Saleor khác có cùng email và không import mọi order native. Account cxtra và customer identity Saleor vẫn độc lập; module không tự attach người dùng vào identity Saleor.

## Input

`req`: bắt buộc, không null; `def`: mặc định khi bỏ qua; `opt`: có thể bỏ qua/null theo bảng.

| Trường | Kiểu / chế độ | Quy tắc / ví dụ |
|---|---|---|
| clientReference | UUID / req khi place/reconcile/read intent | UUID mới cho một lần mua, giữ nguyên khi retry; không dùng UUID mới để xử lý kết quả chưa rõ |
| expectedUpdatedAt | DateTime / req khi place | Có timezone, bằng cart.updatedAt vừa đọc |
| expectedTotal | Decimal / req khi place | Tổng gross vừa xem, gửi chuỗi ví dụ `"100.00"`; không âm, tối đa 14 chữ số nguyên và 6 chữ số lẻ; không exponent/NaN/Infinity |
| currency | String / req khi place | Ba chữ hoa ASCII, bằng currency của native tổng tiền; ví dụ `VND` |
| termsVersion | String / req khi place | Phiên bản hướng dẫn COD hiện tại, tối đa 64 ký tự |
| acceptedTerms | Boolean / req khi place | Phải true sau khi customer chủ động đọc và đồng ý |
| id | ID / req khi đọc/refresh order | ID nội bộ dương signed 64-bit, không phải UUID hoặc native ID |
| first | Int / def khi list | Bỏ qua/null dùng pageSize; giá trị gửi từ 1–pageSize |
| beforeId | ID / opt khi list | Null/bỏ qua là trang đầu; dùng endId trang trước |

Không có mutation nhận số tiền đã thu hoặc payment data. Consent COD độc lập với consent activity. Mọi số tiền giữ Decimal/exact JSON parsing, không tính giá/thuế lại bằng float hoặc dùng giá local làm nguồn thật.

## Kết quả và trạng thái intent

place/reconcile có `ok, placement, errors`; HTTP 200 không đủ xác nhận đặt hàng. Placement gồm id, clientReference (UUID của client, không phải native capability), status, paymentMethod=COD, failureCode nullable, order nullable, termsSnapshot, createdAt, updatedAt. termsSnapshot giữ version/instructions/accepted_at lúc đặt, không tự đổi theo env.

| Placement status | Ý nghĩa |
|---|---|
| SUBMITTING | Intent đã commit; native request có thể chưa gửi/đang xử lý. order=null, ok=false, ORDER_OUTCOME_UNKNOWN |
| UNKNOWN | Có lỗi mạng/response/lưu local sau native call, chưa xác định kết quả. Không khẳng định thất bại hay thành công |
| REJECTED | Có native validation error rõ ràng, order=null. failureCode là mã lỗi của ứng dụng đã ánh xạ an toàn |
| CREATED | Đã xác minh native order đúng checkout/channel; ok=true và order có dữ liệu |
| CREATED_REVIEW_REQUIRED | Order tồn tại nhưng kết quả khác kỳ vọng; ok=true, xem attentionReasons, không đặt lại |

attentionReasons gồm TOTAL_CHANGED, UNEXPECTED_PAYMENT, ORDER_NOT_UNCONFIRMED. Khi gặp, nhân viên phải kiểm tra và làm rõ với customer trước xác nhận/fulfillment. Đây là chẩn đoán của lần tạo, không tự mất đi khi refresh và không tự hủy/giữ hàng trong Saleor. Native auto-confirm được chặn bằng cấu hình trước gửi nhưng không phải CAS của channel; automation hoặc operator ngoài cxtra vẫn có thể tác động hệ thống native.

Order detail gồm id/number/status, created/updatedAt từ Saleor, observedAt lúc snapshot được đọc, isPaid/chargeStatus/totalCharged thực từ native, email, shipping/billing addresses, shipping method, subtotal/shippingPrice/total và lines. Không tự trả isPaid=true vì customer chọn COD. Summary không có địa chỉ/email/line details. Snapshot là dữ liệu nghiệp vụ, không phải activity; render mọi text như plain text và escape HTML.

myOrders/myOrder là **snapshot đã lưu**, không đảm bảo trạng thái mới nhất khi nhân viên thao tác trong Saleor. Dùng refreshMyOrder khi cần cập nhật rõ ràng; lỗi upstream trả lỗi, không giả status mới hoặc biến thành danh sách rỗng. Refresh không gọi order/payment mutation. Snapshot cũ hơn updatedAt đã lưu không ghi đè bản mới. OrderStatus như FULFILLED không tự đồng nghĩa customer đã nhận hàng; API xác nhận nhận hàng và hủy đơn nằm ở ORDER_DELIVERY/ORDER_CANCELLATIONS, tách khỏi luồng placement.

## Ví dụ luồng mua

Sau đăng nhập và hoàn thiện checkout như tài liệu chuẩn bị, đọc lại tổng/updatedAt và hướng dẫn COD:

```graphql
query {
  myCheckout {
    ok checkout {
      detailsComplete missingFields preparationIssues
      cart { updatedAt totalPrice { gross { amount currency } } }
    }
    errors { code field }
  }
  publicConfig { orders { codEnabled termsVersion codInstructions } }
}
```

Hiển thị các dòng hàng, tổng tiền và điều kiện rồi customer chủ động đồng ý. Client tạo UUID và dùng **giá trị vừa đọc**, không copy số tiền/timestamp minh họa cố định:

```graphql
mutation Place($ref: UUID!, $at: DateTime!, $total: Decimal!, $currency: String!, $terms: String!) {
  placeMyCodOrder(
    clientReference: $ref, expectedUpdatedAt: $at, expectedTotal: $total,
    currency: $currency, termsVersion: $terms, acceptedTerms: true
  ) {
    ok placement {
      id status paymentMethod
      order { id number status isPaid attentionReasons total { gross { amount currency } } observedAt }
    }
    errors { code field message }
  }
}
```

Nếu created, native checkout bị xóa theo removeCheckout=true và link local chỉ được xóa khi còn trỏ đúng checkout đó. Lần thêm hàng tiếp theo tạo cart mới; không dùng lại reference của lần mua trước. Không có thành công giả khi chỉ tạo record local.

Nếu mất phản hồi hoặc UNKNOWN/SUBMITTING, giữ UUID; nếu browser đã mất state, gọi `myPendingOrderPlacement { clientReference status }` để lấy lại reference của chính owner. Sau đó đọc intent và đối chiếu:

```graphql
query Intent($ref: UUID!) {
  myOrderPlacement(clientReference: $ref) { id status order { id number status } }
}
```

```graphql
mutation Reconcile($ref: UUID!) {
  reconcileMyOrderPlacement(clientReference: $ref) {
    ok placement { id status order { id number status } }
    errors { code message }
  }
}
```

Reconcile dùng query orders theo đúng checkout UUID + channel đã lưu; chỉ một kết quả đúng checkout/channel mới được liên kết. Không lấy order bằng email/number hoặc tin native ID caller gửi. Nếu có hơn một match hoặc shape/identity sai, trả provider error và giữ khóa.

```graphql
query History($id: ID!) {
  myOrders(first: 10) {
    items { id number status isPaid total { gross { amount currency } } attentionReasons observedAt }
    hasNextPage endId
  }
  myOrder(id: $id) {
    id number status email shippingAddress { streetAddress1 city country }
    lines { productName variantName sku quantity unitPrice { gross { amount currency } } }
    totalCharged { amount currency } observedAt
  }
}
```

```graphql
mutation Refresh($id: ID!) {
  refreshMyOrder(id: $id) {
    ok order { id status isPaid totalCharged { amount currency } observedAt }
    errors { code message }
  }
}
```

## Durable intent, khóa giỏ và trường hợp chưa rõ kết quả

Intent được commit trong outer durable transaction **trước** khi gửi lệnh native. Caller không được bọc place trong ATOMIC_REQUESTS/ATOMIC_MUTATIONS hoặc transaction ngoài; Django sẽ từ chối durable nesting trước native call.

Không có HTTP retry cho native create. Gửi lại place với cùng owner/reference/payload chỉ đọc intent, kể cả đã UNKNOWN/REJECTED/CREATED; không gọi mutation lần nữa. Digest gồm updatedAt, expectedTotal chuẩn hóa, currency và termsVersion; khác payload cùng UUID trả CONFLICT. Code dùng một active intent/checkout và khóa account để ngăn client dùng UUID mới gửi lại checkout đang chưa rõ kết quả.

Trong SUBMITTING/UNKNOWN, setCartLine và mọi mutation chuẩn bị checkout (kể cả calculate shipping) bị chặn bởi cùng guard, không phụ thuộc COD còn bật. Read cart/intent vẫn có thể dùng; không tự clear link vì native checkout đọc null hoặc mạng lỗi. Khi chứng minh order tồn tại, finalize mapping/snapshot/link cùng transaction local và giải phóng guard. Nếu ghi local thất bại sau Saleor commit, intent vẫn tồn tại để đối chiếu; không rollback order native.

**Nếu reconcile không tìm thấy order, khóa vẫn giữ.** Có thể request gốc chưa tới server, vẫn chạy, hoặc đọc chưa thấy kết quả; API không đủ bằng chứng để retry create hay bỏ checkout. Có thể đọc lại sau, nhưng module chưa có workflow tự mở khóa intent UNKNOWN khi không có native order, hoặc sửa/di chuyển intent đó sang checkout khác. Operator phải điều tra request/Saleor trước khi có quyết định phục hồi riêng; không tự reset state, sửa checkout ID, destroy DB hoặc tạo UUID mới để né khóa. Đây là giới hạn vận hành có chủ đích để tránh mua trùng.

Chỉ một native validation error thuộc mapping an toàn (ví dụ thiếu stock/address/shipping) với order=null mới thành REJECTED. Lỗi parse/permission/HTTP/không rõ hoặc error đi cùng order đều UNKNOWN. Sau REJECTED đã rõ, customer sửa/đọc lại cart rồi chủ động tạo reference mới cho lần thử mới; retry reference cũ vẫn trả kết quả cũ. Native kiểm tra tồn/thuế cuối cùng, không có giao dịch phân tán hoặc cam kết exactly-once toàn hệ thống.

History/reconcile vẫn hoạt động khi chỉ COD tắt; cần giữ HISTORY_ENABLED=true để xử lý pending và phục vụ lịch sử. Không tắt history để giải phóng khóa. User khác, kể cả ADMIN, không đọc/đối chiếu intent qua owner API. Pending intent không xuất hiện như order thành công trong myOrders.

Quyền của phiên được đọc lại sau thời gian chờ native trước khi trả kết quả riêng tư. Nếu tài khoản bị thu hồi trong lúc Saleor tạo đơn hoặc khi đang đối chiếu, liên kết đơn đã xác minh vẫn được lưu để không tạo trùng, còn response bị AUTH_REQUIRED. Lỗi đăng nhập không tự xóa intent, hoàn tiền hoặc cho phép gửi một lần tạo mới. Refresh kiểm lại owner đang hoạt động dưới khóa tài khoản trước khi cập nhật snapshot.

## Lưu trữ và giới hạn

Chi tiết tìm kiếm, bộ lọc, cursor và nâng cấp dữ liệu nằm trong [BUYER_ORDER_HISTORY](BUYER_ORDER_HISTORY.md). Danh sách vẫn dùng dữ liệu đã lưu; truy vấn không tự gọi Saleor hoặc cập nhật trạng thái đơn.

OrderPlacement thuộc database nghiệp vụ fuzzy-pancake, chứa checkout/native order capabilities private, snapshot contact/order và điều kiện đã xác nhận. Saleor vẫn là nguồn thật về order/stock/thuế/payment; snapshot local không tự trở thành quyền sửa native. Không ForeignKey sang Saleor, không ghi activity vào SQLite. Giá trị PII ở snapshot cần cho chi tiết đơn, không đưa vào summary/publicConfig/log.

Backup phải giữ cả database của ứng dụng và Saleor nhất quán; restore/migrate một bên riêng có thể làm mất liên kết. Không tự xóa lịch sử khi native order hết hạn/đã xóa; refresh sẽ báo lỗi nếu không đọc được native. Module chưa có workflow retention/xóa order/intent tự động; cần chính sách vận hành phối hợp với Saleor và backup. Account FK PROTECT giữ liên kết người mua. Không lưu dữ liệu thẻ thanh toán, payment source, raw confirmation data hoặc app token vào intent.

Người vận hành phải cấu hình quyền app, native country/tax/shipping hooks, stock, notification/automation và phương thức thanh toán phù hợp với deployment. Tạo order không tự thu tiền hoặc ghi native COD settlement; [COD_COLLECTIONS](COD_COLLECTIONS.md) cung cấp sổ admin ghi nhận thu tiền mặt riêng. Seller preparation, customer cancellation, cash collection và receive confirmation là các workflow riêng, không được suy ra từ việc order đã tạo.

## Lỗi

| Code | Ý nghĩa / xử lý |
|---|---|
| AUTH_REQUIRED / NOT_FOUND | Đăng nhập đúng owner; không dò order/intent người khác |
| FEATURE_DISABLED | Bật đúng COD/history/checkout gate |
| ORDER_TERMS_REQUIRED | Customer phải đọc và đồng ý hướng dẫn hiện tại |
| ORDER_CHECKOUT_INCOMPLETE | Hoàn thiện checkout cần shipping trước khi đặt |
| ORDER_CHANNEL_UNSAFE | Tắt auto-confirm và auto-fulfill gift card đúng channel |
| ORDER_PAYMENT_UNSUPPORTED | Không dùng flow COD cho checkout có tiền/gift card không phù hợp |
| ORDER_INTEGRATION_UNREADY / INTEGRATION_NOT_CONFIGURED | Kiểm tra app order riêng, token và bộ quyền |
| ORDER_OUTCOME_UNKNOWN | Đối chiếu intent hiện tại; không đặt lại hoặc sửa giỏ |
| CONFLICT | UUID khác payload, updatedAt/tổng/currency cũ hoặc native order đã tồn tại cho cart |
| CART_CHANNEL_* / CART_PRODUCT_UNAVAILABLE | Kiểm tra channel hoặc local store/product và native availability |
| STOCK_INSUFFICIENT / CHECKOUT_ADDRESS_INVALID / CHECKOUT_DELIVERY_UNAVAILABLE / CHECKOUT_REJECTED | Native business validation; đọc lại cart trước lần thử mới |
| PROVIDER_UNAVAILABLE / UPSTREAM_NETWORK | Read/preflight/refresh lỗi; sau native write thì xử lý như UNKNOWN |
| VALIDATION_INVALID / PARAMETER_* / VALIDATION_REQUIRED | Sửa hợp đồng/kiểu/giới hạn input |
| INTERNAL_ERROR | Đọc lại intent theo UUID trước mọi lần thử khác |

Không echo native messages/checkout IDs/token trong issue. Không trả warning giả cho thao tác chưa lưu. Registry chung ở [ERRORS](../ERRORS.md).

## Shipment visibility

[ORDER_DELIVERY](ORDER_DELIVERY.md) cung cấp explicit fulfillment refresh và lời xác nhận nhận đủ hàng của customer, dùng local order mapping tại đây. Không tạo/sửa native shipment hoặc trạng thái thanh toán.

## Payment demonstration

[VNPAY_SANDBOX](VNPAY_SANDBOX.md) cho thử URL/IPN trên order đã liên kết. Kết quả sandbox không thanh toán/đổi paymentMethod của COD order tại đây và không ghi Saleor transaction.

## Reputation entitlement snapshot

Native order-line selection thêm variant/product IDs chỉ ở server để chứng minh historical seller snapshot được capture trước native create. Không trả seller_snapshot/native IDs cho client, không backfill theo SKU/current catalog. Nếu mapping thiếu/sai/variant bị xóa, order vẫn tồn tại nhưng không tự có entitlement đánh giá. Xem [SELLER_REVIEWS](SELLER_REVIEWS.md).

## Cancellation inquiries

[ORDER_CANCELLATIONS](ORDER_CANCELLATIONS.md) thêm customer/seller inquiries, native read-only reconciliation và lệnh hủy COD chưa thanh toán, có quyền/cổng thực thi tách biệt và durable one-attempt latch. Không xóa pending/UNKNOWN placement intent, giải phóng giỏ hoặc gọi refund. Seller discovery chỉ dùng historical entitlement, không trả customer PII; seller inquiry cần quyền/cổng seller bổ sung. Legacy yêu cầu toàn đơn thuộc đúng shop; đơn có phân bổ nhiều shop chỉ hủy toàn đơn sau mọi bên đồng ý theo [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md).

## Reporting observations

Native-proven entitlements giữ thêm nullable current line facts theo updatedAt để aggregate own-store values, không đổi historical seller/quantity binding. Nếu mapping native thay đổi, current line facts bị vô hiệu hóa; không xóa quyền sở hữu lịch sử hoặc tự thu tiền. [ORDER_REPORTING](ORDER_REPORTING.md) dùng cohort thời điểm tạo intent local, không thời điểm cash collection.

## Predicate availability dùng chung

[CART_AVAILABILITY](CART_AVAILABILITY.md) mô tả shared local guard trước order intent: READY, desired publication, store active/unsuspended và owner active. Checkout có issue local chưa sẵn sàng; order preparation trả CART_PRODUCT_UNAVAILABLE trước tạo intent/native write. Mở lại shop không bỏ native stock/channel validation hoặc thay đơn đã tạo.

[PAYMENT_OVERVIEW](PAYMENT_OVERVIEW.md) thêm owner view trạng thái native/cash/sandbox riêng, freshness, metadata và cờ đối chiếu. Chỉ mutation refresh tường minh đọc native; không tính balance hoặc tạo payment.

[COD_NATIVE_POSTING](COD_NATIVE_POSTING.md) đưa cash record thực tế đã được reviewer thứ hai xác nhận vào native transaction với số thực thu cố định, durable one-attempt intent và đối chiếu mã giao dịch riêng. Không thực hiện bank settlement hoặc seller payout.

## Held-transfer placement and payment method

`placeMyHeldTransferOrder` dùng cùng req arguments với placeMyCodOrder, nhưng paymentMethod=HELD_TRANSFER,
metadata tương ứng và instructions từ order_governance policy. Một shop hoặc nhiều shop với quote/consent và full historical line mapping theo [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md);
intent và AWAITING_PAYMENT ledger lưu trước native create. COD digest/retry giữ tương thích.
BuyerOrder/BuyerOrderSummary có paymentMethod. Không dùng lựa chọn phương thức làm bằng chứng đã thanh toán.
Contract [HELD_TRANSFERS](HELD_TRANSFERS.md), [COD_COLLECTIONS](COD_COLLECTIONS.md),
[COD_NATIVE_POSTING](COD_NATIVE_POSTING.md) và [ORDER_GOVERNANCE](ORDER_GOVERNANCE.md) chịu trách nhiệm
về thu/ghi nhận/cancellation và obligations, khác luồng placement.


## Khôi phục pending và chẩn đoán order

Core create/find/read chỉ chọn các field cần xác minh đơn, giá, địa chỉ và checkout/channel binding. Các field variant/product dùng để chứng minh seller entitlement được đọc riêng theo native order ID đã xác minh. Lỗi resolver hoặc lỗi lưu phần proof bổ sung không được rollback order mapping đã chứng minh; entitlement/line proof tiếp tục fail closed cho tới khi xác minh được. Không thay proof bằng email/SKU hoặc tự suy ra lịch sử seller.

Reconcile vẫn chỉ đọc native, không gửi lại orderCreateFromCheckout. Với clientReference chưa có record của caller, server khóa account cùng cơ chế prepare và kiểm tra không còn pending khác trước khi trả ORDER_REQUEST_NOT_SUBMITTED. Client chỉ xóa nonce trình duyệt khi nhận mã này, một kết quả REJECTED đã ghi nhận hoặc order đã tạo thành công. Không xóa pending UNKNOWN/SUBMITTING dựa trên lỗi mạng, một danh sách native rỗng hay chỉ vì chờ lâu. Reference của người khác được xử lý giống reference không tồn tại; không lộ order của account khác.

Màn hình giữ nút Check order status cả khi native checkout đã bị consume, hoặc checkout/delivery read đang lỗi nhưng pending vẫn đọc được từ server. Known TAX_ERROR từ mutation trả order=null được phân loại REJECTED; CHECKOUT_NOT_FOUND, GRAPHQL_ERROR hoặc lỗi không rõ vẫn cần đối soát. Một error array pha trộn known/unknown không được kết luận đã từ chối an toàn.

Log API ghi local placement ID, loại lỗi và operation/status hoặc allowlisted GraphQL code/field path. Không ghi response body, upstream message/stacktrace, token, checkout capability, email hay địa chỉ. Khi lỗi còn tiếp diễn, lấy log bằng `scripts\devctl.cmd logs api` và giữ nguyên clientReference để operator đối soát. Diagnostics không tự retry hoặc ghi nhận đã thanh toán.

[🧭 Điều hướng tài liệu](../../NAVIGATION.md)
