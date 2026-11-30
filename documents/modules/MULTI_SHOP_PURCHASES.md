[Navigation](../../NAVIGATION.md)

# Mua hàng nhiều shop

Backend tạo một đơn Saleor từ giỏ của người mua và lưu phân bổ bất biến cho từng shop. Saleor quyết định sản phẩm, giá, thuế, giảm giá, phí vận chuyển native và tồn kho. Backend marketplace quyết định quyền của các bên, điều kiện giao hàng đã đồng ý, khoản tiền từng shop, xác nhận nhận hàng và đối soát. Việc một shop hoàn tất không hoàn tất giao hàng hoặc giải ngân của shop khác.

## Báo giá và đồng ý

Bật `POLICY_MULTI_SHOP_ENABLED` cùng checkout, lịch sử đơn, seller delivery, seller orders, manual operations, shipment và governance. Cổng này mặc định tắt; profile fuzcake chỉ áp giá trị khai trong `.env.fuzcake` khi chạy setup có xác nhận. Lệnh chạy frontend không đổi policy hoặc seed dữ liệu. Chọn giao hàng cho mọi shop trước khi lấy báo giá. Không hỗ trợ mua từ shop của chính mình hoặc dòng thiếu mapping product/variant/quantity.

`myMultiShopQuote(paymentMethod: String = "COD")` dành cho chủ giỏ đang đăng nhập. `paymentMethod` nhận COD, HELD_TRANSFER hoặc FUZCAKE_WALLET; phương thức phải được bật và đủ điều kiện riêng. `multiShopPolicy` công khai cổng, giới hạn, TTL, phiên bản, nội dung điều khoản, currency và cách phân bổ. Báo giá có 2–100 shop theo cấu hình; không áp cho checkout đấu giá/SCO chuyên biệt.

Response gồm `paymentMethod`, `expectedUpdatedAt`, `currency`, `total { amount currency }`, `termsVersion`, `instructions`, `allocationMethod`, `quoteDigest`, `expiresAt` và `shops`. Mỗi shop có `storeId`, `storeName`, `quantity`, các Money `amount`, `merchandise`, `originalGross`, `adjustment`, `nativeShipping`, cùng `deliveryName`, `feePayer`. `adjustment` có thể âm vì giảm giá; các phần tiền phải trả không âm. Không có native checkout capability, địa chỉ, seller account ID hoặc chứng từ riêng trong token/projection. `termsSnapshot.multi_shop` của placement cũng chỉ trả giá/điều khoản đã chấp nhận theo projection buyer; manifest nội bộ vẫn riêng tư và bất biến trong database.

Phân bổ dùng `NATIVE_GROSS_PROPORTIONAL_V1`: lấy tổng gross native trừ shipping gross để được phần hàng sau giảm giá; phân bổ phần hàng và shipping theo trọng số gross của các dòng từng shop. Nếu mọi gross bằng 0, dùng số lượng. Làm tròn theo đơn vị tiền nhỏ nhất bằng phần dư lớn nhất, hòa thì theo store ID tăng dần. VND dùng 0 chữ số, USD/EUR dùng 2; tổng các phần luôn bằng tổng native. Không tự tạo FX, hoa hồng hoặc phí carrier ngoài checkout. Carrier recipient-paid vẫn thu bên ngoài theo thỏa thuận đã chọn.

Gửi thêm hai argument vào `placeMyCodOrder`, `placeMyHeldTransferOrder` hoặc `placeMyWalletOrder`:

| Argument | Type | Quy tắc |
|---|---|---|
| multiShopDigest | String opt | Bỏ qua/null chỉ dành cho đường tương thích không dùng quote; khi dùng phải có token nguyên văn, tối đa 1.024 ký tự |
| multiShopAccepted | Boolean opt | Phải true khi chấp nhận quote; thiếu, null hoặc false không là đồng ý |

Các trường nonce, timestamp, total/currency và điều khoản phương thức vẫn bắt buộc như hợp đồng đặt đơn. Wallet vẫn cần `walletScope`, `walletTermsDigest` và wallet terms version; multi-shop consent không thay consent ví. Phương thức, giá, mapping, điều kiện giao hàng, phiên bản hoặc nội dung thay đổi thì lấy báo giá mới và đồng ý lại. Token chụp hạn cố định, kiểm theo thời gian server; tăng TTL cấu hình không kéo dài token đã cấp. Một phiên bản điều khoản đã dùng không được thay nội dung; phải công bố phiên bản mới.

## Nghĩa vụ trước khi tạo đơn

`OrderPlacement`, `OrderShopAllocation` và mọi nghĩa vụ thanh toán được commit trước một lần native create. Mỗi allocation chụp shop/seller lịch sử, tên, currency, số tiền, dòng hàng và điều kiện đã đồng ý. Shop có phần tiền bằng 0 vẫn có tiến trình/receipt nhưng không có khoản giữ hoặc giao dịch giả.

- Wallet giữ tổng tiền đúng một lần trong `buyer.held_balance`, tạo một `WalletOrderPayment` cho mỗi shop có số tiền dương. Chỉ chuyển HELD khi proof đủ toàn đơn và giá từng shop khớp. Mỗi lần giải ngân chỉ debit buyer và credit seller lịch sử đúng phần đó, cùng receipt/audit/outbox trong transaction. Đây là credit thử nghiệm fuzcake, không là tiền ngân hàng hoặc native paid.
- HELD_TRANSFER tạo một `OrderFunds(AWAITING_PAYMENT)` cho mỗi phần tiền dương. Operator ghi nhận custody thực tế theo từng phần; shop chỉ chuẩn bị khi phần của mình HELD. Không gọi ngân hàng/PSP. Disposition giữ nguyên kiểm chứng, consent và operator thứ hai.
- COD không tạo wallet payment hoặc custody giả. Thu và posting COD tiếp tục theo hợp đồng riêng của toàn đơn; không suy rằng một allocation đã được thu vì có bản ghi phân bổ.

UNKNOWN/SUBMITTING giữ tất cả khoản dành và nonce; reconcile chỉ tìm/đọc/link, không gửi create lại. Native từ chối bằng lỗi nghiệp vụ đã phân loại thì giải tỏa toàn bộ khoản RESERVED cùng audit, không ghi thêm credit vào balance. Native order đã tạo nhưng proof chưa đủ vẫn giữ mapping và nghĩa vụ; dùng refresh/reconcile, không đặt lại. Giá chuyển giữa hai shop dù tổng không đổi sẽ chặn chuẩn bị/giải ngân để đối soát.

## Đọc tiến trình và nhận hàng riêng

| API | Args | Quyền và kết quả |
|---|---|---|
| myOrderShopPurchases | orderId:ID! | Buyer toàn đơn; seller lịch sử còn sở hữu chỉ phần shop mình; tối đa 100 phần |
| adminOrderShopPurchases | orderId:ID! | ADMIN với manage_platform_orders; tiền ví/custody còn cần quyền riêng |
| myOrderShopReceipt | entitlementId:ID! | Chỉ buyer của entitlement; không có owner selector |
| confirmMyOrderShopReceipt | entitlementId:ID!, clientReference:UUID!, expectedShipmentRevision:Int!, received:Boolean! | Buyer tự xác nhận, received=true, revision dương đúng kiện MANUAL DELIVERED của shop đó |

Purchase có local allocation/entitlement IDs, store/name, amount/currency, phương thức, trạng thái placement/preparation/delivery, shipment revision, receipt và wallet/custody trong quyền. Không lộ private native ID, actor, địa chỉ hoặc chứng từ. Legacy chưa có allocation trả amount=null và `LEGACY_NO_SHOP_ALLOCATION`; không dựng giá phân bổ từ catalog hiện tại.

Receipt liên kết đúng entitlement/kiện MANUAL đã bàn giao và event DELIVERED hiện hành. API kiểm fresh native binding, tổng/giá, trạng thái, case và cancellation hold dưới khóa. Gửi lại đúng nonce/revision trả receipt hiện có; nonce khác hoặc dùng nonce cho shop khác bị từ chối. Native refresh hoặc worker không xác nhận thay buyer.

Wallet receipt và chuyển credit cùng transaction. Worker hết thời hạn công bố chỉ giải ngân shop đủ điều kiện, không tạo buyer receipt. Buyer xác nhận sau RELEASED chỉ thêm receipt/audit, không chuyển lần hai. Hạn đánh giá được chụp theo receipt thật của từng shop; sản phẩm shop chưa nhận chưa được đánh giá. Eligibility trả deadline/expired riêng từng sản phẩm, ngoài các aggregate fields tương thích.

## Custody và xử lý hồ sơ

`myHeldOrderFundAllocations`/`adminHeldOrderFundAllocations(orderId:ID!)` trả các khoản đúng quyền. Singular funds/history và `actOnHeldOrderFunds` nhận thêm `allocationId:ID opt`. Nếu có nhiều khoản trong phạm vi thì phải chọn ID allocation; server không lấy khoản đầu. Seller không chọn được allocation shop khác. ID không hợp lệ/ngoài phạm vi trả NOT_FOUND.

Số tiền staff gửi phải khớp phần đã chọn, native total phải khớp toàn đơn. SELLER_COMPLETE chỉ ghi nghĩa vụ shop mình; BUYER_COMPLETE chỉ nhận hàng shop đã chọn. Receipt qua `confirmMyOrderShopReceipt` cũng là căn cứ buyer completion cho phần tương ứng. AUTHORIZE_RELEASE cần receipt thật và seller completion của phần đó. RECORD_PAYOUT/RECORD_REFUND cần operator khác người RECORD_HELD. Mỗi phần có revision và history/evidence scope riêng; nonce đã dùng không được đổi allocation/action/payload.

Complaint của một entitlement giữ phần shop đó; buyer cancellation inquiry và execution UNKNOWN giữ toàn đơn. Đóng complaint không tự bỏ release-review latch của ví. Hủy native vẫn là hủy **toàn đơn**: cần mọi buyer/seller liên quan đồng ý, fresh proof, chưa bàn giao và chưa có khoản đã giải ngân. Seller yêu cầu hủy không được tự hủy riêng dòng bằng native mutation. Canonical cancellation đã xác nhận mới là căn cứ hoàn khoản giữ; mỗi phần hoàn tối đa một lần, không tạo khoản credit giả khi balance chưa bị debit.

Hoàn một phần sau trả hàng, đổi/trả vật lý sau bàn giao, hoa hồng marketplace tổng quát và provider payout/settlement có hợp đồng tài chính riêng. Allocation không tự thực thi các tác vụ đó hoặc thay đổi tồn kho native ngoài luồng đặt/hủy đơn đã kiểm.

## Cấu hình, nâng cấp và lỗi

| Biến | Mặc định | Giới hạn |
|---|---|---|
| POLICY_MULTI_SHOP_ENABLED | false | true/false; tắt chặn quote/purchase mới, giữ đọc và hoàn tất nghĩa vụ đã có |
| POLICY_MULTI_SHOP_MAX_SHOPS | 20 | 2–100 |
| POLICY_MULTI_SHOP_QUOTE_MINUTES | 15 | 1–60 |
| POLICY_MULTI_SHOP_TERMS_VERSION | 11.0.0 | Ba số, tối đa 64 ký tự; nội dung đã dùng bất biến |
| POLICY_MULTI_SHOP_INSTRUCTIONS | Nội dung template | 1–4.000 ký tự, công khai |

Áp migrations commerce 0028 và fuzcake 0009 qua quy trình init/upgrade, có backup database/media/activity phối hợp. Migration giữ ID, amount, digest, status và history cũ; không backfill allocation, receipt hoặc đồng ý. Quan hệ payment/funds với placement chuyển sang nhiều bản ghi; client nhiều shop dùng API danh sách. `myWalletOrderPayment` trả null khi có nhiều khoản; payment overview có `walletAllocations`, singular `walletCredit` chỉ khi đúng một khoản.

Reverse bị chặn khi đã có allocation/terms/receipt hoặc review nguồn shop. Không xóa nghĩa vụ để hạ schema; phục hồi bộ source/database/media/activity tương thích từ backup. Các số phiên bản điều khoản cũ giữ nội dung đã dùng, không thay bằng VERSION phần mềm.

`ORDER_SHOP_QUOTE_REQUIRED` yêu cầu đọc và chấp nhận báo giá; `ORDER_SHOP_QUOTE_CHANGED` yêu cầu tải lại vì hết hạn hoặc binding/terms thay đổi; `ORDER_SHOP_ALLOCATION_REQUIRED` yêu cầu chọn phần shop cụ thể; `ORDER_SHOP_ALLOCATION_INVALID` chặn khi thiếu hoặc lệch căn cứ. Các lỗi permission, revision, insufficient funds, native outcome và consent riêng vẫn giữ nguyên.

[Navigation](../../NAVIGATION.md)
