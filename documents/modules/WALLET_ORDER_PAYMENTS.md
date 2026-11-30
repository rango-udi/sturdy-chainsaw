[Navigation](../../NAVIGATION.md)

# Mua hàng bằng credit trong ví fuzcake

## Phạm vi và nguồn tiền

Luồng này phục vụ đơn một shop hoặc nhiều shop với báo giá phân bổ đã đồng ý, trả bằng credit VND đã có trong ví fuzcake. Buyer và seller phải có ví được cấp trong namespace persona fuzcake; không tự mở ví, tạo số dư hoặc ký điều khoản cho tài khoản chưa có ví. Backend bootstrap và fuzcake dùng chung source; bootstrap mặc định tắt chức năng credit này. Các module chuyển khoản do operator ghi nhận và COD vẫn độc lập.

`paymentMethod=FUZCAKE_WALLET`, `source=FUZCAKE_WALLET`, `testCredit=true` và `nativePaymentCreated=false` cho biết đây là credit thử nghiệm. Không gọi ngân hàng, PSP hoặc Saleor transactionCreate; không đặt native isPaid=true. Native order được tạo qua Saleor với metadata phương thức riêng, theo cùng ràng buộc checkout/channel/product/quantity. Một native order chưa paid không có nghĩa credit fuzcake chưa được giữ hoặc chưa được chuyển; đọc nguồn wallet riêng trong payment overview.

Chỉ hỗ trợ tổng đơn VND nguyên, lớn hơn 0, trong giới hạn cấu hình và mọi dòng đều có mapping shop đầy đủ. Không mua từ shop của chính mình. Đơn nhiều shop dùng [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md), với khoản giữ/receipt/giải ngân riêng cho từng shop. Hoàn một phần, đổi trả sau bàn giao, hoa hồng và ví/provider thực tế có hợp đồng riêng; không tự gộp các khoản đó vào số dư credit. Phí carrier ngoài checkout vẫn trả theo phương án giao hàng đã thống nhất, không trừ thêm vào ví bằng một input phí tùy ý.

## Từ đặt đơn đến giữ credit

1. Buyer đọc điều khoản và thời hạn qua publicConfig.walletPayments, kiểm số dư khả dụng và lấy ownerScope từ ví của chính mình. OwnerScope chỉ xác nhận form thuộc đúng tài khoản, không cấp quyền truy cập ví khác.
2. Gửi placeMyWalletOrder với clientReference mới, timestamp checkout đang xem, tổng tiền/currency, phiên bản điều khoản và acceptedTerms=true. walletScope và walletTermsDigest là bắt buộc. walletTermsDigest lấy nguyên giá trị termsDigest của publicConfig.walletPayments đã hiển thị cùng điều khoản; không tự tính từ chữ trên giao diện. Không dùng placeMyCodOrder để ngầm đổi phương thức.
3. Backend kiểm lại checkout, giá, địa chỉ, native payment hiện có, toàn bộ product/variant/quantity và seller/shop lịch sử. Cả buyer và seller phải có ví hợp lệ; seller đang hoạt động, có role Seller/Admin và còn sở hữu shop. Thiếu tiền khả dụng thì từ chối trước native create.
4. Trong transaction durable, lưu OrderPlacement SUBMITTING và WalletOrderPayment RESERVED, tăng held_balance của buyer. balance chưa giảm. Credit này không còn khả dụng cho đơn hoặc nghĩa vụ khác. Transaction phải commit trước gửi native create.
5. Native order khớp và phần đơn đã được chứng minh thì payment chuyển HELD. Nếu optional proof chưa có hoặc lần ghi audit bị lỗi, giữ mapping native đã chứng minh và credit đang giữ; buyer dùng refreshMyOrder để kiểm lại. Seller không được chuẩn bị tiếp như một đơn đã đủ điều kiện thanh toán khi payment còn RESERVED.

Kết quả native UNKNOWN/SUBMITTING giữ nguyên clientReference và khoản giữ. reconcileMyOrderPlacement chỉ đọc/tìm/link, không gửi create lần hai. Không tìm thấy order hoặc timeout không phải bằng chứng được giải tỏa credit. Khi native từ chối bằng một lỗi nghiệp vụ đã phân loại, intent chuyển REJECTED và payment VOIDED; khoản giữ được giải tỏa cùng audit, balance không tăng thêm. Ghi audit lỗi phải rollback cả thay đổi khoản giữ.

Các điều kiện checkout ban đầu, phiên bản điều khoản wallet và releaseDays được chụp theo đơn. Sửa cấu hình sau đó không đổi nghĩa vụ đã chấp nhận. Máy chủ đối chiếu dấu kiểm nội dung điều khoản trước giữ credit. Nếu instructions hoặc releaseDays thay đổi khi checkout còn mở, yêu cầu cũ bị từ chối để buyer tải và đọc lại. Một TERMS_VERSION chỉ được gắn với một nội dung: lần sử dụng đầu lưu WalletPaymentTermsVersion; đổi nội dung hoặc thời hạn phải tăng phiên bản, không ghi đè bản đã dùng. Replay đúng của đơn đã tồn tại vẫn đọc kết quả cũ. Giá mua lấy từ native checkout/order snapshot, không lấy catalog hiện tại để bù.

## Nhận hàng và giải ngân

Seller dùng luồng MANUAL chuẩn bị/bàn giao; carrier hoặc Admin ghi nhận parcel DELIVERED. Trạng thái này không tự tạo một xác nhận nhận hàng của buyer. Khi buyer gọi completeMyWalletOrder với received=true, backend kiểm lại đúng chủ đơn, revision payment, native facts và vận đơn đã giao. Nếu không có hồ sơ đang mở, backend ghi receipt do chính buyer xác nhận và chuyển credit trong cùng transaction.

Khi chuyển, buyer.balance và buyer.held_balance cùng giảm đúng số tiền đơn. Đơn thường credit toàn bộ khoản này cho seller. Đơn đấu giá tách phí đã công bố cho tài khoản credit nền tảng, seller nhận phần còn lại. Tạo một WalletEntry âm ở ví buyer và một entry dương ở ví seller, gắn payment cố định. Phí đấu giá có ledger AuctionPlatformFee riêng. Tổng debit bằng credit Seller cộng phí, không chuyển phí vào ví Admin. Không có amount hoặc wallet đích do client chọn. Nếu ví nhận vượt giới hạn, trạng thái, tiền và receipt mới đều rollback; credit vẫn được giữ để xử lý.

Nếu buyer chưa xác nhận, chức năng tự giải ngân có thể chuyển sau số ngày đã công bố và không có tranh chấp. Mặc định là 7 ngày, độc lập với hạn review 14 ngày. Mốc tính là thời điểm hệ thống ghi nhận lần DELIVERED đầu trong chuỗi trạng thái đã giao hiện tại, không phải occurredAt có thể nhập lùi. Sửa phí hoặc ghi thêm DELIVERED liên tiếp không kéo lại mốc; nếu trạng thái đã giao bị sửa về bước khác rồi xác nhận giao lại, dùng mốc ghi nhận giao mới.

Tự giải ngân không tạo buyer receipt. Buyer vẫn có thể xác nhận nhận hàng sau khi payment RELEASED; hành động này chỉ thêm receipt và audit BUYER_RECEIPT, không trừ/chuyển credit lần nữa. Hạn review bắt đầu từ receipt thật sự đó. Nếu receipt đã có, gửi lại đúng request trả kết quả cũ; request mới không tạo thêm receipt.

Admin có quyền quản lý payment dùng RELEASE để thực hiện quyết định giải ngân đủ điều kiện. Cần operationsConfirmed=true, native proof đúng và không có hồ sơ mở; phải có buyer receipt đã lưu hoặc đã đến hạn của đơn. Không có nút bỏ qua xác nhận buyer để tạo receipt thay họ. Seller tự xem trạng thái được hưởng nhưng không tự chuyển khoản đang giữ sang ví mình.

## Khiếu nại và quyết định sau xử lý

Khi mở complaint của đơn đang RESERVED/HELD, backend đặt releaseReviewRequired=true, tăng payment revision và ghi DISPUTE_OPENED trong cùng transaction với complaint. Các form cũ phải tải lại; trạng thái này không mất khi tắt chức năng tạo mới.

Complaint còn OPEN hoặc cancellation inquiry còn chờ sẽ chặn giải ngân. Đóng hoặc rút complaint không tự xóa releaseReviewRequired. Sau khi đóng hồ sơ, cần buyer chủ động xác nhận lại bằng completeMyWalletOrder, hoặc Admin dùng RELEASE đủ điều kiện để ra quyết định mới. Worker không được tự tiếp tục chuyển tiền chỉ vì không còn case OPEN. Cờ này được giữ riêng nên việc dọn nội dung hồ sơ trong tương lai không làm mất chốt xem xét.

Admin fuzcake có dedicated permission có thể xử lý nội dung support/cancellation của đơn credit mà mình là một bên, theo phạm vi quyền nền tảng đã cấp. Ngoại lệ này chỉ thuộc FUZCAKE_WALLET khi profile fuzcake bật; các luồng COD/chuyển khoản giữ quy tắc độc lập trước đó. Admin vẫn không ký thay consent hủy hoặc buyer receipt. Seller/Admin chỉ quyết định cancellation với tư cách counterparty khi có đúng entitlement và còn sở hữu shop.

Sau RELEASED, một complaint mới không tự đảo các entry hoặc trừ lại ví seller. Việc đổi trả/thu hồi sau giải ngân cần quy trình riêng, không giả là một full-order refund từ số credit vẫn đang giữ.

## Hủy và hoàn credit

Hủy đơn dùng [ORDER_CANCELLATIONS](ORDER_CANCELLATIONS.md) và [ORDER_GOVERNANCE](ORDER_GOVERNANCE.md), gồm đồng thuận buyer/seller và explicit native execution trước bàn giao. Operator thực thi đơn wallet cần thêm commerce.manage_wallet_payments bên cạnh quyền native cancellation hiện hành. Native metadata phải khớp FUZCAKE_WALLET; native charge, authorization, gift card, payment hoặc thông tin không đủ sẽ chặn xử lý.

Sau native cancellation CONFIRMED, buyer dùng refundMyCanceledWalletOrder hoặc Admin dùng REFUND. Backend đọc lại native CANCELED và kiểm bản ghi OrderCancellationExecution vĩnh viễn của chính đơn đó. Bản ghi này chỉ được tạo sau kiểm đồng thuận và giữ riêng khi inquiry đã hết retention; xóa nội dung trao đổi không làm mất bằng chứng để trả credit. Chỉ có inquiry, Admin approval hoặc native CANCELED quan sát từ bên ngoài mà không có execution được xác nhận không đủ để tự hoàn.

Hoàn chỉ giải tỏa đúng khoản giữ về khả dụng của ví buyer ban đầu. balance không cộng lần hai, không có tiền trừ/chuyển vào ví seller, không có ngân hàng được gọi. REFUNDED không đảo sang RELEASED bằng một sửa trạng thái; RELEASED cũng không được biến thành REFUNDED để báo hoàn thành công khi credit đã chuyển. Credit kết quả chưa rõ hoặc dữ liệu mâu thuẫn được giữ để support đối chiếu, không giải phóng theo timeout.

## Trạng thái, dữ liệu và quyền

| Trạng thái | Ý nghĩa |
|---|---|
| RESERVED | Đã dành credit, native placement hoặc seller proof chưa đủ kết luận. |
| HELD | Đã có đơn và mapping đúng, credit còn trong phần giữ của buyer. |
| VOIDED | Native từ chối đã phân loại; đã giải tỏa khoản giữ. |
| REFUNDED | Native hủy đã được xác nhận; đã trả khả dụng cho buyer. |
| RELEASED | Đã ghi debit buyer/credit seller; receipt muộn không chuyển lần nữa. |

Buyer chỉ đọc payment của ví mình; seller Seller/Admin chỉ đọc payment có đúng ví nhận lịch sử và shop hiện vẫn thuộc mình. Admin xem cần role ADMIN cộng commerce.view_wallet_payments hoặc manage_wallet_payments; ghi cần manage_wallet_payments. Role/is_staff đơn lẻ không đủ. Actor/password/sessionVersion/profile được kiểm lại sau native read trước ghi.

Payment trả id/orderId/storeName/amount {amount,currency}/status/revision, releaseDays/releaseAt, hasOpenCase/releaseReviewRequired, terms, source/testCredit/nativePaymentCreated và các thời điểm. Lịch sử có revision/status/kind/displayName/createdAt; hành động hệ thống ghi actor=null trong database và hiển thị Platform settlement, không giả một người đã thao tác.

Không trả wallet ID, số dư toàn ví của người khác, native capability, email hoặc evidence nội bộ. Các số dư kiểm toán trong event chỉ nằm trong database. Wallet statement phân loại entry mới bằng liên kết debit/credit thật, không đoán từ prefix của reference cũ. Native paid flag, COD cash và wallet credit là các nguồn riêng; myOrderPaymentOverview.walletCredit cho đọc đúng nguồn này. Các bộ lọc/báo cáo có nhãn native payment tiếp tục phản ánh native, không tự gọi credit thử nghiệm là doanh thu ngân hàng.

## API, phiên bản và gửi lại

| Operation | Input và kết quả |
|---|---|
| placeMyWalletOrder | clientReference: UUID!, expectedUpdatedAt: DateTime!, expectedTotal: Decimal!, currency: String!, termsVersion: String!, acceptedTerms: Boolean!, walletScope: String!, walletTermsDigest: String!. Trả PlaceOrderResult hiện hành với placement/id/status/paymentMethod/order/errors. Chỉ chấp nhận VND nguyên và policy version đang công bố cho lần tạo mới. |
| myWalletOrderPayment | orderId: ID!; buyer sở hữu đơn. Trả payment hoặc null nếu đơn không dùng ví. Cần orders history; không nhận native order ID. |
| myWalletPayment, adminWalletPayment | id: ID! của payment; scope buyer hoặc Admin có quyền. |
| myWalletPayments, mySellerWalletPayments, adminWalletPayments | first tùy chọn 1..page_size, beforeId tùy chọn, status và releaseReviewRequired tùy chọn. Trả items/totalCount/hasNextPage/endId; mới nhất trước, count trước cursor. |
| completeMyWalletOrder | id: ID!, expectedRevision: Int!, clientReference: UUID!, received: Boolean!; chính buyer xác nhận. |
| refundMyCanceledWalletOrder | id: ID!, expectedRevision: Int!, clientReference: UUID!, confirmed: Boolean!; hoàn đủ khoản giữ về buyer sau hủy đủ căn cứ. |
| settleAdminWalletOrder | id: ID!, expectedRevision: Int!, clientReference: UUID!, action: RELEASE hoặc REFUND, operationsConfirmed: Boolean!. |

Các mutation thao tác payment trả ok/recorded/payment/errors; place trả Result đặt đơn hiện hành. Bỏ qua hoặc null input bắt buộc bị từ chối. first bỏ qua/null dùng page_size; cursor/status/filter bỏ qua/null nghĩa là không áp giới hạn đó. Boolean xác nhận phải là true, không dùng giá trị mặc định hoặc chuỗi thay thế. Không nhận amount, buyer/seller, ngày nhận hoặc wallet đích trong mutation giải ngân/hoàn.

Mỗi thao tác mới dùng UUID mới. Mất phản hồi thì giữ UUID/nội dung và đọc kết quả trước khi quyết định tiếp. Nonce cùng nội dung trả trạng thái hiện tại, recorded=false; khác hành động/revision/nội dung bị CONFLICT. Replay không chuyển credit hoặc tạo receipt/event lần hai. expectedRevision phải là số nguyên dương và khớp lần đang xem đối với thao tác mới; complaint mới cũng làm revision tăng.

Các writer khóa actor/participants theo ID trước order/payment và wallet theo ID; không khóa User sau Order để sửa lỗi đồng thời. Ledger entry, số dư, trạng thái, receipt, audit và notification outbox được ghi cùng transaction. Đây là tính nhất quán local; native read có thể thay đổi sau lúc quan sát, không được gọi là native CAS hoặc transaction xuyên Saleor.

## Worker và vận hành

Task apps.core.tasks.settle_fuzcake_wallet_orders chạy trong queue cxtra theo lịch 60 giây. Một lượt quét tối đa batch_size; cursor có mốc cuối của lượt để đơn mới đến liên tục không khiến các khoản cũ bị bỏ qua. Khoản chưa giao hoặc cần xem xét không chặn việc quét các khoản sau. Không có thông báo thành công khi một khoản còn bị chặn.

Có thể gọi một batch bằng management command settle_fuzcake_wallet_orders trong backend đã cấu hình, ví dụ `python manage.py settle_fuzcake_wallet_orders` từ thư mục backend. Command trả số scanned/released/blocked, không in tài khoản, balance hoặc nội dung riêng. Không chạy lệnh này trên deployment để thử một thay đổi source; dùng database thử riêng.

AUTO_RELEASE_ENABLED=false tắt quét tự động. ENABLED=false chặn checkout wallet mới, nhưng không bỏ khoản giữ hoặc chặn owner/Admin hoàn tất khoản cũ đủ điều kiện; read/replay vẫn dùng được khi profile fuzcake còn bật. FUZCAKE_ENABLED=false tắt dịch vụ credit fuzcake và chặn persona theo quy tắc danh tính; dữ liệu được giữ để đối soát khi bật lại, không đổi thành bank funds hoặc xóa số dư.

Thông báo ORDERS cùng transaction báo giữ/giải tỏa/chuyển/hoàn hoặc tạm dừng giải ngân cho đúng buyer và seller lịch sử còn sở hữu shop, loại actor và tôn trọng preference. Seller không nhận thông tin ý định RESERVED trước khi có đơn đã chứng minh. Không sao chép số dư toàn ví hoặc contact vào body. Worker notification hiện hành giao outbox; không gửi email/Slack hoặc tạo activity từ query của module này.

## Cấu hình

| Key, cùng tiền tố POLICY_WALLET_PAYMENTS_ | Mặc định | Điều kiện |
|---|---|---|
| ENABLED | false; fuzcake setup bật true | Chỉ true/false; dịch vụ credit còn yêu cầu profile fuzcake. |
| AUTO_RELEASE_ENABLED | false; fuzcake setup bật true | Tắt riêng worker, không tự giải tỏa các khoản cũ. |
| RELEASE_DAYS | 7 | 1..30; chụp theo đơn, khác review window 14 ngày. |
| MAX_AMOUNT_VND | 100000000 | 1..999999999999999999, VND nguyên; chỉ giới hạn checkout mới. |
| PAGE_SIZE | 20 | 1..100; giới hạn trang và first phía server. |
| BATCH_SIZE | 20 | 1..100; số payment quét mỗi batch. |
| TERMS_VERSION | 5.0.0 | Phiên bản ba số, tối đa 64 ký tự; không đổi bản đã chụp trong đơn cũ. |
| INSTRUCTIONS | Văn bản trong template | Không rỗng khi bật, tối đa 4000 ký tự; công bố trước acceptedTerms. |

Root .env.template là cấu hình backend; .env.fuzcake.template có flag và các override tùy chọn. Configurator chỉ áp giới hạn/điều khoản có khai báo trong profile, giữ giá trị runtime còn lại. Sai boolean, bounds hoặc phiên bản bị từ chối trước atomic replacement; không xoay credential hoặc seed tiền/giao dịch. Khi bật cần checkout, orders history, seller_orders và order_governance. PublicConfig.walletPayments trả đúng gate theo profile cùng các giới hạn/điều khoản và termsDigest. Dấu kiểm bao gồm phương thức, VND, phiên bản, instructions và releaseDays; đổi giới hạn số tiền không tự đổi điều khoản của đơn đã chấp nhận.

Hai profile vẫn dùng cùng backend và migration. Module này không sửa hợp đồng start/stop/up/down/destroy hoặc launcher frontend. Muốn vận hành thực tế với provider/ngân hàng/currency khác cần adapter và quy trình tài chính tương ứng; bật credit fuzcake không phải cách triển khai tiền thật.

## Nâng cấp, khôi phục và lỗi

Sao lưu database/cấu hình, dừng writer cũ, chạy init để thêm key thiếu, migrate commerce.0026_wallet_order_payments, cấp permission theo nhu cầu rồi khởi động writer cùng phiên bản. Không destroy/reset hoặc seed lại để nâng cấp. Migration giữ nguyên wallet balance/held_balance, entry/top-up, order COD/HELD_TRANSFER và receipt cũ; không tạo payment, consent hoặc event quá khứ. Payment mới dùng ledger riêng, không chuyển nhãn dữ liệu builtin/demo thành credit đã thanh toán.

Reverse guard từ chối hạ schema khi có WalletOrderPayment, WalletPaymentTermsVersion đã dùng hoặc order phương thức mới. Muốn quay bản cũ phải giữ schema tương thích hoặc khôi phục bản sao lưu phối hợp đã đối soát; không fake migration hoặc xóa nghĩa vụ để qua guard. Người mua có kết quả chưa rõ phải giữ reference và dùng reconcile/refresh đúng trường hợp, không tạo UUID mới để thử lại native create.

WALLET_INSUFFICIENT_FUNDS: nạp thêm hoặc chọn phương thức khác. WALLET_ORDER_STATE: trạng thái không cho thao tác. WALLET_PAYMENT_REVIEW_REQUIRED: dữ liệu/tiền/native proof cần xem xét; giữ khoản đang giữ. WALLET_RECIPIENT_LIMIT: ví nhận chưa đủ khả năng nhận, chưa chuyển tiền. CONFLICT: tải lại revision hoặc kiểm kết quả reference cũ. ORDER_RECEIPT_NOT_READY: chưa đủ điều kiện giao/nhận hoặc chưa đến hạn. Các lỗi auth/permission/native network theo registry chung; lỗi mạng không chứng minh chưa có native order hoặc chưa có ledger commit.

Các trường hợp native tạo với tổng/tiền tệ/trạng thái bất thường, đã có thanh toán bên ngoài hoặc không đủ binding không được tự giải ngân. Không tự đoán kết quả, giải phóng UNKNOWN theo thời gian, đổi receiver hoặc chuyển thêm credit để che một sai lệch cần đối soát. Phạm vi hoàn sau bàn giao, hoàn một phần, commission và bảo đảm đấu giá/SCO không được coi hoàn tất từ luồng full-order này.


## Đơn từ offer đấu giá

placeMyWalletOrder nhận auctionOfferId tùy chọn. Bỏ qua dùng giỏ thường. Có ID thì chỉ dùng checkout đã chuẩn bị của offer thuộc Buyer. Backend yêu cầu chính xác variant, một sản phẩm, giá và điều khoản đã chấp thuận. Giỏ thường và đồng thuận giao hàng của nó được giữ riêng.

Trong durable intent, phần bảo đảm đấu giá chuyển sang khoản giữ của đơn. Nếu chưa rõ kết quả native, phần dư hạn mức tiếp tục được bảo toàn. Khi từ chối đã biết, khôi phục đúng bảo đảm cũ. Khi đã chứng minh order và seller slice, giải tỏa phần dư, giữ tổng tiền đơn. Kết quả không được suy từ timeout hoặc paid flag chung.

Projection payment có platformFee và sellerAmount mô tả số tiền đã thỏa thuận, đều là Money có currency. platformFeeCollected chỉ true khi ledger đã ghi thu phí tại quyết toán. Đơn thường có platformFee=0. Hoàn toàn bộ đơn đấu giá đã hủy không thu phí chưa quyết toán. Tranh chấp từ offer còn chặn giải ngân sau khi order được tìm lại. Xem [đấu giá và SCO](MARKETPLACE_AUCTIONS.md) về policy, bằng chứng, consent và đối chiếu native stock.

[WALLET_STATEMENT](WALLET_STATEMENT.md) cung cấp lịch sử credit và các khoản giữ theo ví, gồm liên kết order/auction/offer/SCO và đối soát local chỉ đọc; quyền xem sổ tiền không cấp quyền quản lý shop hoặc thực hiện quyết định thanh toán.

[Navigation](../../NAVIGATION.md)
