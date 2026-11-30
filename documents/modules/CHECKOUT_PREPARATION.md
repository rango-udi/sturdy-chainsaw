[🧭 Điều hướng](../../NAVIGATION.md)

# Checkout contact, address and delivery preparation

Module commerce bổ sung bước chuẩn bị checkout sau [SHOPPING_CART](SHOPPING_CART.md): email nhận thông tin, địa chỉ nhận hàng/hóa đơn và lựa chọn giao hàng. Saleor giữ giá, thuế, khả dụng và địa chỉ checkout. API này **không tạo đơn, không charge/thanh toán, không xác nhận COD hoặc giữ hàng bằng cơ chế local**. detailsComplete chỉ là trạng thái hoàn thiện thông tin theo snapshot, không phải quyền hoàn tất đơn.

Mua nhiều shop dùng [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md): báo giá được đồng ý, khoản thanh toán và receipt theo từng shop; một shop giao xong không xác nhận thay toàn đơn.

## Khởi tạo và điều kiện

Giữ env/data hiện có, cập nhật source rồi chạy `devctl init` và `devctl up`. init thêm khóa policy thiếu, không xoay credential. Không có migration/model checkout mới: tái sử dụng CartLink riêng của tài khoản và Address trong sổ địa chỉ. Không nhận checkoutId, token, userId, channel hoặc native address ID từ client.

Caller phải có session active. Tất cả thao tác chỉ tác động checkout do server liên kết với chủ session; role ADMIN không được chọn checkout người khác qua các endpoint này. Token app/staff Saleor không được gửi vào browser và các operation checkout dùng transport không có Authorization header. Không cần thêm permission cho app catalog hoặc chạy repair token để dùng bước chuẩn bị checkout.

Money JSON dạng số thập phân được đọc bằng Decimal; số nguyên hoặc chuỗi decimal cũng được serialize đúng kiểu API, không thực hiện phép tính tiền bằng float local.

Trước hết thêm variant bằng setCartLine. Query không tự tạo checkout; mutation chuẩn bị cần cart còn tồn tại và có ít nhất một line. Channel của CartLink phải khớp SALEOR_CHANNEL. Nếu remote checkout hết hạn, myCheckout trả checkout=null cùng warning CART_EXPIRED; không tạo thay thế hoặc gửi lại PII bằng query. Mutation trả CHECKOUT_REQUIRED; user thêm sản phẩm theo cart flow để có checkout mới.

## Cấu hình

Manifest `backend/config/modules/checkout.toml` ánh xạ env, client không được override:

| Biến | Kiểu / mức | Template | Giới hạn / tác dụng |
|---|---|---|---|
| POLICY_CHECKOUT_ENABLED | Boolean / def | true | Bật/tắt toàn bộ API chuẩn bị; tắt không xóa cart và không khóa setCartLine |
| POLICY_CHECKOUT_EMAIL_MAX_LENGTH | Int / def | 254 | 1..254 ký tự input trước trim; kiểm tra Django email validator |
| POLICY_CHECKOUT_NAME_MAX_LENGTH | Int / def | 150 | 1..150 code point cho từng firstName/lastName; raw và sau NFC/trim |
| POLICY_CHECKOUT_MAX_DELIVERY_OPTIONS | Int / def | 50 | 1..100 native delivery rows trước lọc; vượt ngưỡng trả provider error, không cắt danh sách âm thầm |

`publicConfig.checkoutPreparation` trả enabled, emailMaxLength, nameMaxLength, maxDeliveryOptions để client hướng dẫn nhập liệu. Tắt collection activity hoặc bật checkout không liên quan nhau. Checkout API không gọi collector; không tự ghi lịch sử, PII hoặc thời lượng vào SQLite activity.

## Query snapshot

```graphql
query CheckoutState {
  myCheckout {
    ok
    checkout {
      email shippingRequired detailsComplete missingFields preparationIssues
      shippingAddress { firstName lastName streetAddress1 city country countryArea postalCode phone }
      billingAddress { firstName lastName streetAddress1 city country countryArea postalCode }
      selectedOptionId selectedOptionName
      cart { updatedAt lines { variantId quantity } shippingPrice { gross { amount currency } } totalPrice { gross { amount currency } } }
    }
    errors { code field params }
    warnings { code }
  }
}
```

| Snapshot field | Kiểu / null / mức | Ý nghĩa |
|---|---|---|
| cart | Cart! / server | Cùng public cart projection; giá và updatedAt trực tiếp từ Saleor |
| email | String / nullable / server | Email checkout riêng, không phải xác thực hoặc thay email account |
| shippingRequired | Boolean! / server | Do Saleor quyết định từ line/variant |
| shippingAddress, billingAddress | CheckoutAddress / nullable / server | Địa chỉ đã lưu trong native checkout, không phải liên kết tự đồng bộ tới AddressBook |
| selectedOptionId | ID / nullable / server | HMAC handle cho delivery hiện tại; không lộ native ID/capability |
| selectedOptionName | String / nullable / server | Tên shipping method được chọn; null nếu chưa chọn hoặc dạng delivery không hỗ trợ |
| detailsComplete | Boolean! / server | Có line/email/billing, có shipping/delivery nếu cần và không có problem trong snapshot |
| missingFields | List<String!>! / server | CART_LINES, EMAIL, BILLING_ADDRESS, SHIPPING_ADDRESS, DELIVERY_OPTION khi thiếu |
| preparationIssues | List<String!>! / server | DELIVERY_STALE, DELIVERY_INVALID, INSUFFICIENT_STOCK, VARIANT_UNAVAILABLE, DELIVERY_UNSUPPORTED, LOCAL_ITEMS_UNAVAILABLE |

CheckoutAddress có firstName, lastName, companyName, streetAddress1, streetAddress2, city, cityArea, postalCode, country, countryArea (String không null), phone (nullable). country là code 2 ký tự. Native address ID, private metadata, checkout ID/token, line ID và provider error message không được expose. Query này chỉ gửi native query đọc snapshot; không gọi mutation tính delivery, đổi email/address hoặc tạo event activity.

detailsComplete không kiểm tra thanh toán, tạo order, đồng ý điều khoản hoặc mọi điều kiện checkoutComplete. Với địa chỉ đã có từ trước, boolean thể hiện có object địa chỉ và không có problem được Saleor trả về; không thay thế việc Saleor kiểm tra đầy đủ country rules khi cập nhật/hoàn tất checkout. Giá và stock có thể đổi sau snapshot; không dùng giá local hoặc boolean này làm bằng chứng giao dịch.

## Mutation và điều kiện cập nhật

Mỗi mutation đổi dữ liệu nhận expectedUpdatedAt bắt buộc DateTime có timezone, lấy từ checkout.cart.updatedAt gần nhất. Không null. Timestamp khác snapshot live trả CONFLICT, yêu cầu đọc lại. User row được khóa như cart API để serialize các mutation local của cùng chủ tài khoản. Saleor không cung cấp compare-and-swap native qua các operation này: thao tác admin/app bên ngoài có thể thay đổi checkout giữa các request. Không hứa distributed transaction hoặc loại bỏ mọi race upstream.

| Operation | Input req / opt | Hành vi |
|---|---|---|
| setMyCheckoutEmail | email!, expectedUpdatedAt! | Chuẩn hóa trim/lowercase, kiểm tra format/control/max; native checkoutEmailUpdate khi khác giá trị hiện tại |
| setMyCheckoutAddress | kind!, addressId!, firstName!, lastName!, expectedUpdatedAt! | kind SHIPPING hoặc BILLING; addressId là ID sổ địa chỉ local thuộc session; chỉ cập nhật một loại mỗi lần |
| calculateMyCheckoutDeliveryOptions | Không | Mutation tính lại delivery options native; không tự chọn option; có thể kích hoạt shipping webhook native |
| selectMyCheckoutDelivery | optionId!, expectedUpdatedAt! | Tính lại options, tìm handle còn hợp lệ, kiểm tra timestamp lần nữa rồi native deliveryMethodUpdate |

Payload mutation thông tin có ok, checkout nullable, errors không null và warnings không null. ok=true xác nhận provider đã nhận thay đổi hoặc email đã đúng; không xác nhận đặt hàng. Payload calculation có ok, options nullable, errors không null. options=[] với ok=true là danh sách hợp lệ không có shipping option được hỗ trợ; lỗi upstream trả ok=false, options=null, không giả trang rỗng.

### Email và tên người nhận

Email phải có format hợp lệ; null/rỗng, quá giới hạn hoặc control character bị từ chối. Không tự lấy email account, đổi contact verification hay gắn native Saleor user. Đây là thông tin user chủ động cung cấp cho checkout.

firstName/lastName là chuỗi bắt buộc do người dùng xác nhận khi checkout. firstName không rỗng; lastName được phép chuỗi rỗng để không tự áp quy tắc họ tên cho mọi quốc gia, nhưng native country validation vẫn có thể yêu cầu. Cả hai từ chối null/control/surrogate và vượt giới hạn, dùng NFC/trim. Không tự tách Address.recipient theo khoảng trắng hoặc đổi tên người dùng. Giá trị này chỉ lưu vào checkout, không sửa sổ địa chỉ.

### Mapping địa chỉ và dữ liệu riêng tư

Mọi kiểm tra addressId thuộc chủ session và tên/country được thực hiện trước request Saleor. ID không có/ngoài scope trả cùng NOT_FOUND; không gửi dữ liệu address của user khác ra upstream.

| AddressBook source | Native AddressInput |
|---|---|
| firstName/lastName do caller cung cấp | firstName/lastName |
| company | companyName |
| streetLine1/streetLine2 | streetAddress1/streetAddress2 |
| city/district | city/cityArea |
| region | countryArea |
| postalCode/country/phoneNumber | postalCode/country/phone |
| label, recipient, deliveryNote, isDefault | Không tự sao chép vào checkout hoặc metadata |

Country phải thuộc enum CountryCode của Saleor pin; code khác bị từ chối trước gửi address. Country/region/postal/phone đầy đủ vẫn do Saleor validate và chuẩn hóa. Không nhận skipValidation hoặc validationRules từ client. Native mutations luôn saveAddress=false: không thêm bản sao sang sổ địa chỉ user Saleor khi hoàn tất checkout. Local AddressBook vẫn riêng; sửa/xóa AddressBook sau đó không tự sửa địa chỉ đã gửi vào native checkout.

```graphql
mutation SetEmail($email: String!, $updated: DateTime!) {
  setMyCheckoutEmail(email: $email, expectedUpdatedAt: $updated) {
    ok checkout { email cart { updatedAt } } errors { code field }
  }
}
```

```graphql
mutation ShippingAddress($address: ID!, $first: String!, $last: String!, $updated: DateTime!) {
  setMyCheckoutAddress(
    kind: "SHIPPING", addressId: $address,
    firstName: $first, lastName: $last, expectedUpdatedAt: $updated
  ) {
    ok checkout { shippingAddress { firstName lastName country } cart { updatedAt } }
    errors { code field params }
  }
}
```

Đổi kind thành BILLING để đặt địa chỉ hóa đơn, dùng updatedAt mới. Có thể chọn cùng addressId cho hai loại nhưng mỗi thao tác là request/commit riêng. Nếu lần cập nhật thứ hai thất bại, thay đổi thứ nhất vẫn có thể đã lưu ở Saleor; không báo rollback toàn bộ hoặc retry write tự động. Địa chỉ nguồn và payload có PII: không log variables/body, không chia sẻ cookie hoặc capability checkout. Transport chặn redirect để không forward PII/capability sang đích khác.

## Delivery options

Sử dụng deliveryOptionsCalculate và Checkout.delivery của Saleor 3.23.44, không dùng ShippingMethod ID deprecated cho selection. Chỉ hỗ trợ shipping delivery có shippingMethod active; pickup/collection-point không thuộc luồng này. Digital cart không cần shipping trả [] mà không gọi delivery calculation. Physical cart cần shipping address trước khi tính.

```graphql
mutation DeliveryOptions {
  calculateMyCheckoutDeliveryOptions {
    ok
    options { optionId name quotedPrice { amount currency } minimumDeliveryDays maximumDeliveryDays }
    errors { code field }
  }
}
```

Option fields: optionId ID không null (HMAC 64 hex), name String không null, quotedPrice Money không null, minimumDeliveryDays/maximumDeliveryDays Int nullable do native trả về. Quoted amount phải hữu hạn, không âm và currency khớp checkout; estimate không âm. Danh sách native thiếu/malformed, trùng ID hoặc vượt cap trả PROVIDER_UNAVAILABLE. Method inactive/dạng không hỗ trợ được lọc, không tự đổi thành option giả.

Handle gắn với user, checkout capability, native delivery và giá/currency báo về. Handle của checkout/user khác, method đã biến mất hoặc giá đã đổi trả CHECKOUT_DELIVERY_UNAVAILABLE; cần tính lại, hiển thị lại rồi người dùng chọn. Secret backend đổi cũng làm handle cũ mất hiệu lực; không cần lưu mapping option ở database local. Handle không phải token truy cập native và không giải mã ra checkout ID.

```graphql
mutation ChooseDelivery($option: ID!, $updated: DateTime!) {
  selectMyCheckoutDelivery(optionId: $option, expectedUpdatedAt: $updated) {
    ok
    checkout {
      selectedOptionId selectedOptionName detailsComplete
      cart { updatedAt shippingPrice { gross { amount currency } } totalPrice { gross { amount currency } } }
    }
    errors { code field }
  }
}
```

quotedPrice là báo giá method từ native response; phí sau thuế/discount và tổng thanh toán phải đọc lại từ cart.shippingPrice/totalPrice sau lựa chọn. Snapshot không khóa giá cho một order chưa tạo. Thay địa chỉ, line, stock hoặc cấu hình shipping có thể làm lựa chọn cũ stale/invalid; preparationIssues thể hiện problem được native trả về. Tính lại và chọn lại có chủ đích, không tự chọn rẻ nhất hoặc tự đánh dấu complete.

Nếu mất response sau native write, user có thể nhận UPSTREAM_NETWORK dù thay đổi đã được commit. Đọc myCheckout, đối chiếu trạng thái và lấy timestamp mới trước khi quyết định retry. Không increment quantity, tạo checkout mới hoặc đặt lại giá trị cũ để đoán kết quả.

## Thiết lập shipping cho môi trường mẫu

100 sản phẩm sample không tự tạo shipping zone, method, warehouse coverage hoặc giả phí giao hàng. Không thêm MANAGE_SHIPPING cho app catalog đang có chỉ để tính/chọn option: shopper operations dùng capability của cart, còn cấu hình merchant là công việc quản trị riêng.

Operator đăng nhập Saleor Dashboard bằng staff, kiểm tra channel active/currency đúng; tạo shipping zone bao gồm quốc gia địa chỉ, liên kết channel/warehouse phù hợp, thêm shipping method và channel price đúng currency. Kiểm tra điều kiện min/max giá/weight và provider/app shipping nếu dùng. Dùng địa chỉ đúng format country/region/postal native; countryArea là giá trị hợp lệ theo quy tắc quốc gia, không luôn là tên hiển thị tự do.

Sau đó dùng setCartLine → myCheckout → email → SHIPPING address nếu cần → BILLING address → calculate options → select option → đọc lại snapshot/tổng tiền. Không có option có thể do merchant chưa cấu hình hoặc không khớp điều kiện; đây không phải lỗi token catalog hoặc lý do destroy database. Đặt đơn COD và customer history ở [ORDER_PLACEMENT](ORDER_PLACEMENT.md); shipment tracking/thu tiền vẫn là nghiệp vụ riêng. Khi có intent SUBMITTING/UNKNOWN, guard chung chặn mutation checkout cho đến khi đối chiếu được kết quả.

## Mã lỗi

| Code | Ý nghĩa / xử lý |
|---|---|
| AUTH_REQUIRED | Cần session active |
| FEATURE_DISABLED | Policy checkout tắt |
| CHECKOUT_REQUIRED | Chưa có cart active/có line; thêm sản phẩm trước |
| NOT_FOUND | AddressBook entry thiếu hoặc ngoài scope |
| CART_CHANNEL_MISMATCH | Cart thuộc channel cũ; không tự chuyển cart |
| VALIDATION_INVALID / PARAMETER_TYPE / PARAMETER_UNKNOWN | Sửa email/name/ID/timestamp/input theo contract |
| CONFLICT | updatedAt đã đổi; đọc lại trước retry |
| CHECKOUT_ADDRESS_INVALID | Native từ chối address hoặc thiếu shipping address; params.addressField chỉ có field allowlist khi native cung cấp |
| CHECKOUT_DELIVERY_UNAVAILABLE | Option cũ/ngoài scope/thay giá hoặc native không còn chấp nhận |
| CHECKOUT_REJECTED | Native business rejection chưa có mapping riêng; không echo thông báo gốc |
| STOCK_INSUFFICIENT / CART_CHANNEL_UNAVAILABLE | Native báo stock/channel không đáp ứng |
| PROVIDER_UNAVAILABLE / UPSTREAM_NETWORK | Response/schema/transport không đáp ứng; write có thể đã commit trước lỗi mạng |

Read cart hết hạn dùng WARNING CART_EXPIRED và checkout=null; không giả có dữ liệu. Các response riêng dùng no-store theo GraphQL/session policy. Source docs: [checkoutShippingAddressUpdate](https://docs.saleor.io/api-reference/checkout/mutations/checkout-shipping-address-update), [checkoutDeliveryMethodUpdate](https://docs.saleor.io/api-reference/checkout/mutations/checkout-delivery-method-update), SDL pin trong apps/catalog/tests/fixtures/saleor-3.23.44.graphql là hợp đồng operation của code.

## Kiểm tra marketplace local

Cart line trả localPurchaseAllowed=true/false/null. LOCAL_ITEMS_UNAVAILABLE trong preparationIssues làm detailsComplete=false khi có dòng local bị chặn; vẫn giữ missingFields/native problems. Xem [CART_AVAILABILITY](CART_AVAILABILITY.md) cho nguồn dữ liệu, warning ở cart và giới hạn variant chưa map local.


## Tự điền và bước xem lại trên builtin frontend

Với tài khoản đã đăng nhập, khi mở checkout có sản phẩm, frontend tự lưu email đăng ký nếu checkout chưa có email. Sau đó, nếu có địa chỉ isDefault trong sổ địa chỉ, frontend dùng địa chỉ đó cho billing còn thiếu và shipping còn thiếu khi shippingRequired=true. Recipient được tách thành firstName và lastName; lastName có thể rỗng theo contract backend. Mỗi lần ghi đều dùng expectedUpdatedAt từ snapshot đọc lại ngay trước đó; không gửi song song các cập nhật phụ thuộc revision. Không tự chọn phương thức giao hàng hoặc thanh toán.

Email/địa chỉ đã lưu cho checkout được giữ nguyên, không bị thay khi tài khoản đổi default. Không chạy tự điền khi có placement đang chờ đối soát. Frontend chỉ tự khởi tạo một lần trong phiên mở trang, không tự lặp mutation sau lỗi. Nếu default bị Saleor từ chối hoặc response không chắc chắn, frontend đọc lại snapshot và hiển thị lỗi cùng các form chỉnh sửa để người mua xử lý.

Bước Review your order hiển thị sản phẩm, biến thể, ảnh thu nhỏ, số lượng, đơn giá, tổng từng dòng, địa chỉ, email, phương thức thanh toán và thỏa thuận vận chuyển của từng gian hàng. Tổng tiền, checkbox đồng ý và Place order nằm cùng bố cục review trên desktop, xếp dưới trên mobile. Khi chuyển sang review, trang cuộn về đầu; quay lại hoặc đổi payment yêu cầu đồng ý lại. Đặt hàng vẫn dùng API placement với clientReference, revision, expectedTotal/currency và termsVersion của snapshot; không đánh dấu đã thu tiền và không tự retry khi kết quả chưa rõ.


## Điều kiện mở nút Place order

Đủ email/địa chỉ không đồng nghĩa có phương thức thanh toán đang được bật. Builtin frontend dùng cùng tập điều kiện cho disabled và kiểm tra lúc submit: đã review/đồng ý terms, không busy/pending, có sản phẩm, detailsComplete, thỏa thuận seller delivery hoàn tất và phương thức thanh toán được bật. COD yêu cầu publicConfig.orders.codEnabled=true; held transfer yêu cầu cả orderGovernancePolicy.enabled và heldTransferEnabled=true. Phương thức mặc định được chọn từ các phương thức khả dụng, không mặc định hiển thị COD khi bị tắt.

Nếu không có payment method, giao diện giải thích đặt hàng hiện chưa khả dụng và đề nghị liên hệ operator; không tự bật policy từ tài khoản customer. Các điều kiện thiếu khác có thông báo cạnh action summary. Builtin-setup đã được xác nhận bật COD/history cùng hướng dẫn cần thiết; template triển khai chung vẫn tắt COD mặc định và standalone frontend không sửa policy.


Khi có pending order, nút Check order status vẫn hiển thị nếu checkout không còn hoặc Saleor đang lỗi đọc checkout. Client chỉ bỏ reference lưu ở trình duyệt sau xác nhận server ORDER_REQUEST_NOT_SUBMITTED, REJECTED hoặc CREATED có order ID. Network/provider failure không mở khóa yêu cầu chưa rõ kết quả. Xem [ORDER_PLACEMENT](ORDER_PLACEMENT.md) về signed totalBalance và quy trình đối soát.

## Checkout của offer đấu giá

Các operation đọc, email, địa chỉ, tính/chọn delivery nhận auctionOfferId tùy chọn. Khi có ID, capability được lấy từ offer PAYMENT_DUE thuộc Buyer và có consent giá READY. Không nhận checkout ID native. Khi bỏ qua, giữ nguyên CartLink thường. Buyer chuẩn bị offer qua prepareMarketplaceCheckout trước khi dùng các operation này. Kết quả chưa rõ dùng reconcileMarketplaceCheckout, không tự gửi lại lệnh sửa native. Xem [đấu giá và SCO](MARKETPLACE_AUCTIONS.md).

[🧭 Điều hướng](../../NAVIGATION.md)
