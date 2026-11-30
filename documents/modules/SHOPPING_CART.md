[Navigation](../../NAVIGATION.md)

# Shopping cart

Giỏ hàng dùng Saleor Checkout làm nguồn dữ liệu cho dòng hàng, giá, thuế, phí và validation tồn kho. Backend giữ liên kết riêng giữa tài khoản đang đăng nhập và checkout Saleor; không sao chép cơ chế tính tiền vào database local. Tài khoản đăng nhập bằng email hoặc điện thoại đều có thể dùng giỏ; không gửi email/số điện thoại vào Saleor chỉ để giữ giỏ.

Mua nhiều shop dùng [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md): báo giá được đồng ý, khoản thanh toán và receipt theo từng shop; một shop giao xong không xác nhận thay toàn đơn.

## Đối tượng và thuộc tính

`req` là bắt buộc; `def` do server sinh hoặc áp mặc định; `opt` có thể bỏ qua hoặc null theo bảng. Những field non-null đảm bảo định danh, tính toàn vẹn và khả năng đọc đúng tổng tiền từ upstream.

| Đối tượng / thuộc tính | Kiểu | Mức | Null / mặc định | Ý nghĩa và quyền |
|---|---|---|---|---|
| CartLink.user | OneToOne<User> | def | Không; chủ session | Nội bộ, không nhận từ client |
| CartLink.checkout_id | String ≤255 | def | Chuỗi rỗng trước khi tạo | Capability bí mật; không trả API/log |
| CartLink.channel_slug | String ≤255 | def | Rỗng trước khi tạo | Channel của checkout; dùng chặn đổi channel âm thầm |
| CartLink.created_at/updated_at | DateTime | def | Server cấp | Thời gian local; updated_at ghi khi liên kết thay đổi |
| CartResult.ok | Boolean | req | Không | Thao tác được xử lý thành công hay lỗi nghiệp vụ |
| CartResult.cart | Cart | opt | Null nếu chưa có/đã hết hạn/lỗi | Snapshot hiện tại của chủ session |
| CartResult.context | CartContext | opt / server | Có khi ok=true; null khi bị từ chối | Chủ tài khoản đang đọc, giới hạn giỏ và trạng thái chặn sửa |
| CartContext.ownerScope | String, HMAC SHA-256 64 ký tự hex | def | Không | Ranh giới tài khoản của giỏ đang hiển thị; không phải token hoặc cách chọn một chủ giỏ |
| CartContext.displayName | String | def | Không | Display name của chủ session; không thêm email hoặc username |
| CartContext.maxQuantityPerLine/maxLines | Int | def | Số nguyên dương theo policy | Giới hạn nhập của giỏ, không phải số tồn kho |
| CartContext.writesBlocked | Boolean | def | Không | Có order intent SUBMITTING/UNKNOWN; không cho thay giỏ trước khi xác nhận kết quả |
| CartResult.errors/warnings | List<Issue> | def | Danh sách rỗng | `ERROR` làm ok=false; `WARNING` không làm thất bại |
| Cart.lines | List<CartLine> | req | Không; có thể rỗng | Dòng hàng Saleor |
| Cart.subtotalPrice/shippingPrice/totalPrice | TaxedAmount | req | Không | Giá do Saleor tính, không phải cam kết số tiền cuối cùng |
| Cart.updatedAt | DateTime | req | Không | Thời gian cập nhật Saleor, có timezone |
| CartLine.variantId | ID | req | Không | Mục tiêu mutation; không phải productId |
| CartLine.quantity | Int | req | Không; số dương trên dòng đã lưu | Số lượng hiện tại |
| CartLine.name | String | req | Không; có thể rỗng | Tên biến thể |
| CartLine.sku | String | opt | Có thể null | SKU Saleor |
| CartLine.localPurchaseAllowed | Boolean | opt / server | null cho native merchant chưa map local | true/false cho điều kiện marketplace local; không bảo đảm stock |
| CartLine.quantityAvailable | Int | opt | Có thể null | Gợi ý tồn khả dụng Saleor, không phải bảo đảm giữ hàng |
| CartLine.productId/productName/productSlug | ID/String | req | Không | Định danh và nhãn sản phẩm |
| CartLine.thumbnailUrl | String | opt | Null khi không có ảnh | URL ảnh Saleor |
| CartLine.unitPrice/totalPrice | TaxedAmount | req | Không | Giá đơn vị/tổng dòng sau tính toán Saleor |
| TaxedAmount.net/gross | Money | req | Không | Giá trước/sau thuế |
| Money.amount/currency | Decimal/String | req | Không | Số tiền chính xác và mã tiền tệ; không tính tiền bằng float |

Giới hạn identifier của input lấy từ `POLICY_CART_IDENTIFIER_MAX_LENGTH` và không vượt 255. Tài khoản có tối đa một liên kết giỏ. Xóa tài khoản xóa liên kết local theo Django CASCADE, không xóa checkout Saleor từ xa; vòng đời checkout phía Saleor thuộc cấu hình Saleor.

## API

Lấy `variantId` từ `products.edges.node.variants.id`, không dùng `products.edges.node.id`.

```graphql
query {
  publicConfig { cart { maxLines maxQuantityPerLine } }
  myCart {
    ok
    context { ownerScope displayName maxQuantityPerLine maxLines writesBlocked }
    cart {
      updatedAt
      lines {
        variantId quantity productId productName localPurchaseAllowed
        unitPrice { net { amount currency } gross { amount currency } }
        totalPrice { gross { amount currency } }
      }
      subtotalPrice { gross { amount currency } }
      shippingPrice { gross { amount currency } }
      totalPrice { gross { amount currency } }
    }
    errors { code field message params severity }
    warnings { code field message severity }
  }
}
```

| Operation / tham số | Kiểu | Mức | Validation / tác dụng |
|---|---|---|---|
| myCart | Query | req session | Chỉ đọc giỏ của chủ session |
| setCartLine.variantId | ID | req | Không null, không rỗng, trong giới hạn độ dài |
| setCartLine.quantity | Int | req | Không null; 0 đến max_quantity_per_line |
| setCartLine.expectedOwnerScope | String | opt để tương thích; client mới luôn gửi | Phải khớp ownerScope của chủ session và gửi cùng expectedUpdatedAt |
| setCartLine.expectedUpdatedAt | DateTime | opt để tương thích; client mới luôn gửi | Timestamp của giỏ đã hiển thị; gửi null tường minh khi cart=null |

## Cập nhật từ giỏ đang hiển thị

Client mới đọc context và cart trong cùng myCart, sau đó gửi cả expectedOwnerScope và expectedUpdatedAt khi thêm, sửa hoặc xóa. ownerScope được tạo từ danh tính nội bộ và dấu xác thực mật khẩu bằng HMAC; không chứa ID giải mã được, email hoặc checkout capability. Đổi mật khẩu làm scope cũ không còn khớp. Scope chỉ giúp từ chối form cũ; server vẫn lấy chủ giỏ từ session, không tìm một account theo scope được gửi lên.

```graphql
mutation ChangeDisplayedBag($variant: ID!, $quantity: Int!, $owner: String!, $updated: DateTime) {
  setCartLine(
    variantId: $variant, quantity: $quantity,
    expectedOwnerScope: $owner, expectedUpdatedAt: $updated
  ) {
    ok context { ownerScope displayName maxQuantityPerLine maxLines writesBlocked }
    cart { updatedAt lines { variantId quantity } totalPrice { gross { amount currency } } }
    errors { code field params }
    warnings { code }
  }
}
```

Với giỏ có dữ liệu, dùng đúng updatedAt của snapshot đã hiển thị. Với cart=null do chưa có hoặc đã hết hạn, truyền biến updated=null tường minh. Bỏ hẳn expectedUpdatedAt trong khi có expectedOwnerScope bị từ chối; gửi timestamp mà không có scope cũng bị từ chối. Hai tham số vẫn là optional trong schema để client cũ dùng setCartLine không bị thay hợp đồng đột ngột. Client không gửi cặp này vẫn chỉ sửa giỏ của session, nhưng không có biện pháp từ chối form khác tài khoản/khác phiên bản của client mới.

Trong transaction, server khóa account rồi so scope trước khi tạo CartLink hoặc gọi Saleor. Scope khác trả CONFLICT, field expectedOwnerScope, params.accountChanged=true; không trả context của người vừa đăng nhập trong kết quả lỗi đó. Sau khi đọc checkout hiện tại, timestamp khác trả CONFLICT tại expectedUpdatedAt và không gửi mutation native. Checkout đã mất nhưng form còn timestamp cũ cũng phải được đọc lại, không tự tạo giỏ khác theo form đó. Timestamp sai định dạng từ provider bị từ chối.

Khóa account tuần tự hóa những thao tác đi qua backend này. Đây không phải khóa giữa nhiều hệ thống: Saleor không cung cấp điều kiện so sánh timestamp nguyên tử cho các mutation đang dùng. App/staff khác có thể thay checkout ở phía Saleor ngoài khóa local. Native validation và bước kiểm lại trước đặt đơn vẫn giữ nguyên.

context.writesBlocked mô tả order intent đã lưu; nó không gọi reconcile, không tạo đơn hoặc mở khóa theo timeout. Query giỏ không ghi activity, tạo checkout hoặc đổi số lượng. [Giao diện giỏ mới](../frontend/SHOPPING_BAG.md) giải thích các bước đọc, lưu và kiểm tra sau gián đoạn.

`quantity` là **số lượng mong muốn**, không phải số lượng cộng thêm. Gọi hai lần với `quantity:2` giữ hai sản phẩm. Đặt `quantity:0` xóa dòng; xóa dòng chưa có vẫn thành công và không tạo checkout rỗng. Không có tham số userId, checkoutId, giá, thuế hoặc channel để client tự thay đổi.

## Luồng xử lý và transaction

1. Xác minh session active; kiểm tra ID và giới hạn quantity trước khi gọi Saleor.
2. Khóa hàng tài khoản bằng `select_for_update` trong transaction để tuần tự hóa các mutation cùng chủ sở hữu trên PostgreSQL. Tạo hoặc lấy CartLink bằng ORM.
3. Nếu chưa có checkout, chỉ `quantity>0` tạo checkout với dòng đầu tiên trong `SALEOR_CHANNEL`. Nếu có, đọc trạng thái mới nhất và kiểm tra channel.
4. Dòng đã có dùng `checkoutLinesUpdate` với lineId được tìm phía server; dòng mới dùng `checkoutLinesAdd`; quantity=0 dùng `checkoutLinesDelete`. Giới hạn tổng dòng được kiểm tra trước khi thêm dòng mới.
5. Saleor xác minh khả năng mua/tồn kho/giới hạn biến thể và tính tiền. Trả snapshot đã chuẩn hóa; capability checkout và line ID nội bộ bị loại khỏi response.

`myCart` không tạo hoặc thay đổi liên kết. Không có liên kết trả `ok=true, cart=null`. Saleor xác nhận checkout không còn tồn tại trả cảnh báo `CART_EXPIRED`; lần thêm sản phẩm sau tạo lại và trả `CART_RECREATED`. Lỗi mạng không được diễn giải là giỏ hết hạn.

Transaction Django không bao phủ mutation từ xa. Nếu Saleor đã ghi nhưng response mất, client đọc lại giỏ trước khi gửi lại số lượng tuyệt đối. Riêng lần tạo checkout đầu tiên, mất phản hồi có thể để lại checkout anonymous chưa được liên kết; không có thanh toán hoặc đơn hàng được tạo bởi operation này. Không tự retry mutation khi mất kết nối.

Thay đổi `SALEOR_CHANNEL` trong khi có giỏ không tự di chuyển hoặc xóa giỏ; trả `CART_CHANNEL_MISMATCH`. Khôi phục cấu hình channel đúng để tiếp tục. Nếu upstream có nhiều dòng cùng một variant do thay đổi ngoài nền tảng, mutation từ chối bằng `CART_REJECTED` thay vì đoán cách cộng gộp.

## Cấu hình và mã lỗi

Manifest `backend/config/modules/cart.toml` tham chiếu các biến trong `.env`:

| Cấu hình | Kiểu | Mặc định template | Áp dụng |
|---|---|---|---|
| POLICY_CART_MAX_LINES | Int dương | 100 | Số dòng tối đa khi thêm dòng mới |
| POLICY_CART_MAX_QUANTITY_PER_LINE | Int dương | 99 | Quantity tối đa mỗi dòng; 0 là xóa |
| POLICY_CART_IDENTIFIER_MAX_LENGTH | Int 1–255 | 255 | Độ dài variantId input |
| SALEOR_CHANNEL | String | cxtra-demo-vnd | Channel do server chọn |
| SALEOR_TIMEOUT_SECONDS | Int dương | 10 | Timeout từng request Saleor |
| SALEOR_RESPONSE_MAX_BYTES | Int dương | 2097152 | Giới hạn response upstream |

`publicConfig.cart` chỉ trả `maxLines`, `maxQuantityPerLine` để client hiển thị hướng dẫn. Backend vẫn kiểm tra mọi request; client không được chỉnh giới hạn này qua API. Module không yêu cầu preset ký tự cho ID opaque; ID phải do Saleor cung cấp.

| Code | Field / tình huống | Cách xử lý |
|---|---|---|
| AUTH_REQUIRED | Session thiếu/hết hạn/không active | Đăng nhập |
| VALIDATION_REQUIRED / PARAMETER_TYPE / PARAMETER_UNKNOWN | Lớp GraphQL | Cung cấp tham số đúng schema |
| VALIDATION_INVALID | variantId rỗng/quá dài hoặc Saleor từ chối định dạng | Sửa input |
| CART_QUANTITY_EXCEEDED | quantity | Chọn số nguyên trong giới hạn |
| CART_LINE_LIMIT | variantId | Xóa bớt dòng |
| STOCK_INSUFFICIENT | quantity | Giảm số lượng, đọc lại tồn |
| CART_PRODUCT_UNAVAILABLE | variantId | Chọn biến thể có thể mua trong channel |
| NOT_FOUND | variantId | Kiểm tra biến thể tồn tại |
| CART_CHANNEL_UNAVAILABLE | variantId | Kiểm tra channel Saleor |
| CART_CHANNEL_MISMATCH | Giỏ khác channel đang cấu hình | Khôi phục cấu hình channel |
| CART_REJECTED | variantId | Đọc lại giỏ, kiểm tra dữ liệu và cấu hình Saleor |
| UPSTREAM_NETWORK | Kết nối API → Saleor thất bại | Đọc lại giỏ trước khi gửi lại |
| PROVIDER_UNAVAILABLE | HTTP/schema/response upstream không hợp lệ | Kiểm tra dịch vụ và phiên bản pin |
| CART_EXPIRED | WARNING | Giỏ cũ hết hạn; thêm sản phẩm để tạo giỏ |
| CART_RECREATED | WARNING | Giỏ hết hạn được tạo lại bằng dòng vừa thêm |

Lỗi nghiệp vụ query/mutation trong module dùng cùng envelope `CartResult`; lỗi parse/type GraphQL hoặc lỗi thực thi ngoài dự kiến vẫn ở `errors` cấp cao nhất. Error mapping nằm trong `apps/commerce/services.py`, đối chiếu `CheckoutErrorCode` của snapshot Saleor 3.23.44; không dùng message upstream để ra quyết định.

## Tiền, tồn kho và phạm vi

Số lượng khả dụng có thể null; không coi null là hết hàng hay vô hạn. Có hàng ở thời điểm sửa giỏ không đồng nghĩa đã giữ hàng. Phí vận chuyển có thể là 0 khi chưa chọn địa chỉ/phương thức giao; tổng tiền có thể thay đổi khi xác định vận chuyển, thuế, khuyến mãi hoặc hoàn tất checkout. API giỏ không tạo đơn, xác nhận thanh toán hoặc gán địa chỉ nhận hàng.

Tất cả request dùng cookie/CSRF như [API_GUIDE](../API_GUIDE.md). Chỉ expose API fuzzy-pancake khi test qua [NGROK_GUIDE](../NGROK_GUIDE.md); không đưa token ứng dụng Saleor hoặc checkout capability vào client. Adapter giỏ không gửi `SALEOR_APP_TOKEN`.

Tham khảo [Saleor checkout](https://docs.saleor.io/developer/checkout/overview), [checkoutLinesUpdate](https://docs.saleor.io/api-reference/checkout/mutations/checkout-lines-update) và schema snapshot được ghi nguồn trong [NOTICE](../../NOTICE.md).

## Chuẩn bị bước checkout

Sau khi có cart/line, dùng [CHECKOUT_PREPARATION](CHECKOUT_PREPARATION.md) để nhập email, chọn địa chỉ local cho shipping/billing, tính và chọn delivery. myCart giữ projection gọn như trước; myCheckout trả thêm dữ liệu private của cùng owner. Chưa có order/payment completion trong các API chuẩn bị; không suy ra shippingPrice bằng 0 trước lựa chọn nghĩa là được miễn phí. Thay line có thể đổi timestamp/totals/khả dụng; đọc lại trước bước tiếp theo.

## Pending order guard

Khi đã lưu intent đặt đơn SUBMITTING/UNKNOWN, setCartLine bị chặn để không sửa/đổi checkout trong lúc native có thể đang tạo đơn. Đọc intent và reconcile theo [ORDER_PLACEMENT](ORDER_PLACEMENT.md); không tự clear checkout hoặc dùng UUID mới để đặt lại.

## Shop tạm nghỉ và availability local

[CART_AVAILABILITY](CART_AVAILABILITY.md) mô tả CartLine.localPurchaseAllowed:Boolean nullable và WARNING CART_ITEMS_UNAVAILABLE. Variant local bị chặn không được thêm/tăng; giữ nguyên quantity chỉ đọc, giảm/xóa vẫn được phép theo native validation và cart outcome guard. Không tự xóa dòng hoặc đổi giá/tồn kho.

[Navigation](../../NAVIGATION.md)
