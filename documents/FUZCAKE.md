[Điều hướng tài liệu](../NAVIGATION.md)

# Dữ liệu fuzcake và giao diện có phiên bản

## Phạm vi

fuzzy-pancake là tên mã nguồn. `PLATFORM_NAME` đặt tên nền tảng mà người mua nhìn thấy; việc đổi tên không đổi tài khoản, database hoặc volume cũ. fuzcake là bản dựng sẵn cho lĩnh vực sưu tầm, gồm profile cấu hình, dữ liệu hư cấu và frontend theo phiên bản. Bản dựng này sử dụng backend chung của fuzzy-pancake. Các tên nội bộ `CXTRA_*`, `BUILTIN_*` và một số service/volume cũ được giữ để không làm mất kết nối dữ liệu hiện có.

Các chức năng đang có: chọn frontend theo phiên bản; khung giao diện Customer/Seller/Admin; tạo 200 tài khoản, địa chỉ, gian hàng và ví test; nhập catalog và ảnh nguồn qua Saleor; cộng đồng công khai có lịch sử chỉnh sửa; đánh giá sản phẩm gắn với lần mua đã xác nhận nhận hàng; nhãn tồn kho công khai; lượng kho mở đầu cho sản phẩm mới; tám gói grading minh họa và năm phiên đấu giá cuối năm 2027. Các màn hình nghiệp vụ đã có tiếp tục gọi API hiện hành.

Ví cho xem tổng credit, phần đang giữ, số dư khả dụng, khoản mở ví và lịch sử; có luồng nạp credit giả lập từ chọn số tiền/nguồn đến xem lại, xác nhận, biên nhận và phục hồi sau mất phản hồi. Xem [hợp đồng ví](modules/FUZCAKE_WALLET.md). [WALLET_ORDER_PAYMENTS](modules/WALLET_ORDER_PAYMENTS.md) đã cung cấp mua hàng một hoặc nhiều shop bằng credit, giữ/giải tỏa, full-order refund trước bàn giao và giải ngân đủ điều kiện. [Đấu giá credit/SCO](modules/MARKETPLACE_AUCTIONS.md) có ba policy, giữ hàng native, consent, review và ledger phí riêng. Mua nhiều shop dùng [MULTI_SHOP_PURCHASES](modules/MULTI_SHOP_PURCHASES.md). Hoàn một phần, quy trình đổi/trả hàng và commission tổng quát có phạm vi riêng theo [BACKEND_DISTRIBUTION](BACKEND_DISTRIBUTION.md). Setup đã gọi importer catalog; chưa có dữ liệu đơn mua/review theo sản phẩm hoặc chỉ số lượt xem. Các gói grading và phiên đấu giá có nguồn gốc minh họa rõ ràng, không phải báo giá hay giao dịch đã được xác minh. Dịch vụ fuzcake Delivery có backend yêu cầu lấy hàng, cấp vận đơn/phí và Admin ghi hành trình theo [hợp đồng courier](modules/FUZCAKE_DELIVERY.md); chưa có màn hình điều phối riêng. Backend chat riêng, upload và dọn file tin nhắn đã có. [Media sản phẩm](modules/PRODUCT_MEDIA.md) có quyền, tệp dùng chung, video và vòng đời đóng shop riêng với media tin nhắn. Không dùng các phần chưa hoàn thành này để nhận tiền hoặc xử lý giao hàng thực tế.

## Chính sách và đăng ký ở giao diện mới

Frontend `frontend-fuzcake-v1` có thư viện tám chính sách, đọc đúng phiên bản lịch sử, đăng ký Customer và đăng nhập/xem điều khoản đã đồng ý. Có thêm `/verify-email`, `/forgot-password`, `/reset-password` và `/account/security` cho xác minh email/khôi phục/đổi mật khẩu bằng email và session thật; xem [ACCOUNT_ACCESS](modules/ACCOUNT_ACCESS.md). Không dùng OTP mô phỏng để xác minh liên hệ thật. Hai lựa chọn Terms/Privacy không được chọn sẵn; văn bản thay đổi thì phải đọc và chọn lại. Chạy setup sau persona gọi `seed_fuzcake_policies --yes`, giữ bộ đã tùy biến khi chạy lại, không tạo consent cho persona. Bootstrap cần operator công bố nội dung riêng trước khi nhận đăng ký mới. Hợp đồng và migration tại [LEGAL_POLICIES](modules/LEGAL_POLICIES.md).

Package frontend-fuzcake-v1 khai báo marketplaceReady=false. Launcher chọn một frontend-builtin-vN theo cấu hình bên dưới; không tự chuyển sang frontend-fuzcake-vN hoặc dùng một module riêng làm giao diện marketplace thay thế.

## Fuzcake account và bộ sưu tập công khai mới

[Fuzcake account](modules/PLATFORM_ACCOUNT_IDENTITY.md) đăng ký bằng email trong triển khai dùng profile fuzcake, tách khỏi các quyền Customer/Seller/Admin. Bộ dữ liệu 200 persona ghi rõ account type; đăng ký mới không tạo Persona/ví hoặc gán quyền. Thiết kế cho phép bổ sung dịch vụ danh tính độc lập phục vụ nhiều nền tảng do rango phát triển, nhưng hiện chưa có SSO hoặc tự liên kết tài khoản theo email.

Frontend mới có [bộ sưu tập công khai](frontend/PUBLIC_COLLECTION.md) tại /shop, /products/<id>, /stores và /stores/<slug>: tìm kiếm, danh mục, sắp theo tên, cursor, chi tiết/gian hàng, gallery, chính sách gian hàng và lịch sử thiết bị tự chọn. Không bịa chỉ số popularity hoặc tổng đơn từ một trang. [Giỏ hàng theo tài khoản](frontend/SHOPPING_BAG.md) tại /bag hỗ trợ chọn biến thể, thêm, sửa, xóa và kiểm tra sau gián đoạn bằng dữ liệu Saleor. Các đường này không tự đặt đơn hoặc thanh toán; checkout/workspace và chuyển launcher chưa được cung cấp bởi module giỏ.

## Khởi chạy và giữ dữ liệu

Dùng `bash scripts/devctl.sh fuzcake-setup --yes` trên Linux hoặc `scripts\devctl.cmd fuzcake-setup --yes` trên Windows. Bỏ `--yes` để nhập xác nhận `USE FUZCAKE SETUP`. `builtin-setup` là alias chạy cùng luồng. `--api-only` không bật Dashboard và frontend. `bootstrap` không chạy các lệnh seed fuzcake.

Init tạo `.env` và `.env.fuzcake`. Khi gặp `.env.builtin` cũ, init chuyển các giá trị vào profile mới, giữ credential và từ chối giá trị xung đột. Bản sao riêng nằm trong `.local/config-migration/` và không được đưa vào Git hoặc bản bàn giao. Không xóa profile cũ hoặc đổi mật khẩu để vượt qua xung đột.

Setup cấu hình tính năng được hỗ trợ, dựng backend/Saleor, provision app và staff Saleor, đồng bộ token, tạo persona, chuẩn bị tám chính sách công khai có phiên bản mà không tạo sự đồng ý cho tài khoản, tạo hội thoại công khai và lựa chọn vận chuyển, nhập catalog/ảnh nguồn, tạo tám gói grading và năm phiên đấu giá, sau đó bật hai UI. Đây là quá trình nhiều bước qua nhiều dịch vụ; lỗi giữa chừng không có nghĩa toàn bộ bước trước được hoàn tác. Chỉ chạy lại sau khi đọc lỗi; không tự gửi lại thao tác native có kết quả chưa rõ.

`frontend-builtin` khởi chạy UI trên dữ liệu hiện có, không seed lại. `urls` đọc cổng thực tế từ Docker. Áp dụng source/env mới bằng `up`, thay vì chỉ `restart` container cũ. Các thay đổi model cần migration bình thường; không xóa database.

## Chọn giao diện

Thư mục hợp lệ có tên `frontend-builtin-vN`, N là số nguyên dương không có số 0 đầu. `.env.fuzcake` có `FUZCAKE_FRONTEND_VERSION=` để tự chọn N lớn nhất, hoặc giá trị như `v1` để chọn rõ một bản. So sánh theo số: v10 mới hơn v9.

Bản được chọn phải có package.json, package-lock.json, Dockerfile, index.html và src/main.jsx. Thư mục symlink hoặc thiếu file bị từ chối. Nếu bản mới nhất lỗi, hệ thống báo lỗi để người vận hành sửa hoặc pin rõ bản khác; không âm thầm chạy bản cũ. Thư mục `frontend-builtin/` cũ không nằm trong danh sách chạy. Compose giữ một service frontend nên không bật song song các bản. Bộ sinh GraphQL vẫn dùng cây nguồn cũ làm nơi xuất chuẩn rồi đồng bộ contracts sang các bản đánh số.

## Tài khoản và dữ liệu công khai

Phân bổ mặc định là 160 Customer, 39 Seller và một Admin, từ 200 tên/email trong backend/apps/fuzcake/data/people.json. Đây là lựa chọn triển khai cho bộ dữ liệu, không phải giới hạn số tài khoản nền tảng. Email có đuôi @fuzcake.set; không dùng để gửi thư thật. Customer đầu tiên là john.atkinson@fuzcake.set; Seller đầu tiên là rebecca.knight@fuzcake.set; Admin là morgan.sterling@fuzcake.set. Ba mật khẩu riêng nằm trong BUILTIN_CUSTOMER_PASSWORD, BUILTIN_SELLER_PASSWORD và BUILTIN_ADMIN_PASSWORD tại profile riêng.

Mỗi persona có địa chỉ mặc định khi sổ địa chỉ còn trống. Seller/Admin có gian hàng riêng và cùng một tài khoản mua hàng. Mỗi ví được cấp ngẫu nhiên 10–50 triệu VND đúng một lần. Chạy lại không nạp thêm, không reset mật khẩu, không khôi phục trạng thái bị khóa và không ghi đè tên/địa chỉ đã sửa. Namespace hoặc email bị tài khoản khác chiếm thì dừng trước khi cấp quyền. Tắt FUZCAKE_ENABLED chặn đăng nhập của persona và đóng API ví; thao tác này không xóa dữ liệu.

Có 12 chủ đề cộng đồng với 30 phản hồi có tên người đăng, cùng ba lựa chọn fuzcake Delivery, SweetLemon Delivery và UltraFazt Delivery trên mỗi gian hàng Seller/Admin. Trong profile fuzcake, checkout chỉ cho chọn ba hãng này; thông tin hãng của đơn đã đặt vẫn được giữ nguyên. Các hãng hư cấu chưa có trang tra cứu vận đơn, nên không hiển thị liên kết tracking. Chạy lại giữ nội dung và trạng thái đã chỉnh. Đây là hội thoại hư cấu; không phải đơn mua hoặc chứng nhận trải nghiệm của khách hàng thật. Không chuyển proposal riêng tư cũ thành bình luận công khai.

## Cấu hình

| Biến | Mặc định | Hành vi |
|---|---|---|
| PLATFORM_NAME | Fuzzy Pancake | Tên hiển thị, từ 1 đến 100 ký tự |
| FUZCAKE_ENABLED | false trong bootstrap | Setup fuzcake bật rõ; kiểm soát seed, đăng nhập persona và ví test |
| FUZCAKE_FRONTEND_VERSION | Trống | Chọn bản đánh số cao nhất; chỉ đọc ở bước chọn frontend |
| DEFAULT_LOW_STOCK_THRESHOLD | 10 | Seller có thể đặt ngưỡng riêng cho từng sản phẩm |
| MARKETPLACE_AUCTION_MAX_DAYS | 30 trong runtime; 730 trong profile fuzcake | Từ 1 đến 3650 ngày; kiểm thời lượng phiên mới, không dời lịch phiên cũ |
| PRODUCT_REVIEW_WINDOW_DAYS | 14 | Được chụp lại khi buyer xác nhận nhận hàng; đổi mặc định không sửa hạn của receipt cũ |
| MEDIA_MAX_FILE_SIZE_MB | 50 | Giới hạn upload file chat và media sản phẩm; các API ảnh chuyên biệt giữ giới hạn riêng |
| MESSAGE_MEDIA_RETENTION_DAYS | 14 | Chỉ dành cho media tin nhắn; worker dừng quyền đọc khi hết hạn và dọn file theo hợp đồng |
| COMMUNITY_POSTS_PER_HOUR | 20 | Giới hạn số bài mới mỗi tài khoản trong một giờ |
| COMMUNITY_COMMENTS_PER_HOUR | 60 | Giới hạn số bình luận mới mỗi tài khoản trong một giờ |

Giá trị không hợp lệ làm backend dừng với lỗi cấu hình; không dùng giá trị 0 thay cho lỗi. Activity được bật bởi setup nhưng vẫn cần consent và API ghi nhận rõ ràng; setup không tự tạo consent hoặc lịch sử tương tác. Chỉnh cấu hình runtime cần áp dụng lại container. Hiện chưa có trang Admin chỉnh các giá trị cấu hình mới này.

## Nguồn sản phẩm và media

JSON gốc nằm tại media/fuzcake/datas/cardList_en.json, gồm 2.312 thẻ đủ điều kiện trong file đã nhận. Lệnh `python manage.py check_fuzcake_catalog --source PATH` chỉ kiểm tra, không tạo sản phẩm hoặc tải ảnh. `seed_fuzcake_catalog --source PATH --yes` mới thực hiện nhập và xuất bản sản phẩm qua Saleor. Parser lấy giá từ card_idx nhân 10 VND; giữ tên, mô tả dưới dạng văn bản, category và thuộc tính tùy chọn. Không thực thi thẻ hoặc chỉ dẫn nằm trong mô tả. URL ảnh phải thuộc HTTPS cookierunbraverse.com đúng hostname, không nhận URL giả mạo hoặc credential trong URL.

Ảnh được kiểm nội dung/byte/pixel, chuẩn hóa JPEG và giữ trong MEDIA_ROOT/fuzcake/uploads/source-images; bản dùng cho sản phẩm được upload qua multipart sang media storage của Saleor. Database không giữ bytes hoặc base64 của ảnh nguồn. [FUZCAKE_CATALOG_IMPORT](modules/FUZCAKE_CATALOG_IMPORT.md) mô tả binding, checkpoint và cách xử lý kết quả chưa rõ. Importer giữ nguồn riêng. Quản lý file sản phẩm và tin nhắn dùng [PRODUCT_MEDIA](modules/PRODUCT_MEDIA.md) và [DIRECT_MESSAGES](modules/DIRECT_MESSAGES.md), với quyền, retention và cleanup riêng.

Giấy phép mã nguồn không cấp quyền sở hữu artwork trong JSON hoặc tại website nguồn. Khi phân phối ảnh phải giữ xuất xứ và quyền của tác giả. Các upload runtime trong media/uploads/ và media/fuzcake/uploads/ bị Git ignore và không được đưa vào bản source ZIP. Chỉ JSON đầu vào được phép đi cùng source; không đưa file upload vào source để làm ví dụ.

## Kho, gói grading và lịch đấu giá

Khi bật seller delivery, importer dùng kho đã được chuẩn bị và lưu lượng mở đầu cho mỗi listing mới: 0, 4 hoặc 24–62. Đây là dữ liệu hư cấu để xem ba trạng thái còn hàng, sắp hết và hết hàng, không xác nhận hàng vật lý. Kế hoạch được ghi trước lần tạo variant; kết quả hoặc lần đối chiếu sau mất phản hồi phải khớp reference, SKU, warehouse, trackInventory và quantity. Chạy lại không nạp lại stock sau bán hàng. Bản ghi cũ không có kế hoạch kho giữ nguyên. Khi không chuẩn bị kho, variant mới không theo dõi số lượng. Người mua chỉ thấy trạng thái tồn kho; người có quyền quản lý mới thấy số lượng.

Lệnh `python manage.py seed_fuzcake_showcase --yes` chạy sau catalog và trước UI. Cần bật fuzcake, Admin còn hoạt động với quyền quản lý gói grading và năm Seller đầu tiên có sản phẩm VND đã nhập, đang hiển thị trong gian hàng hoạt động. Không tự cấp lại quyền hoặc mở khóa để chạy thành công. Nếu mã gói đã thuộc dữ liệu khác thì dừng, không chiếm hoặc ghi đè.

Các gói gồm PSA Value/Regular, Beckett Base/Standard, CGC Bulk/Standard và SGC Standard/Express. Tên và sourceNote ghi rõ Fuzcake example. Giá, phí xử lý, điều kiện và thời gian là dữ liệu hư cấu để so sánh; không phải báo giá chính thức của tổ chức grading. Gói mới có hiệu lực tối đa 90 ngày hoặc giới hạn cấu hình thấp hơn. Chạy lại giữ giá, trạng thái công bố và hiệu lực đã có, kể cả gói bị ẩn hoặc hết hạn. Người vận hành phải kiểm tra nguồn hiện hành trước khi cung cấp dịch vụ thật.

Năm phiên thuộc năm Seller khác nhau, kết thúc lần lượt lúc 12:00, 13:00, 14:00, 15:00 và 16:00 UTC ngày 31/12/2027, tương ứng 19:00 đến 23:00 UTC+07:00. Nếu tạo trước hạn, phiên bắt đầu trước thời điểm setup một phút. Nếu setup sau lịch này, các phiên mới được lưu là đã kết thúc; không tự đổi năm. Chạy lại giữ mọi chỉnh sửa, bid và quyết định hiện có. API trả isFuzcakeData theo binding riêng; UI hiển thị nhãn Fuzcake data và bộ đếm ngày, giờ, phút, giây cập nhật mỗi giây.

Sự kiện tạo phiên ghi Admin fuzcake là người thao tác; không tạo bid, consent của Seller/Buyer, bảo đảm tài chính, receipt hoặc payment. Người tham gia tự xác nhận theo luồng đấu giá hiện hành. Năm phiên showcase giữ chế độ mô phỏng, không tự đổi thành phiên credit. Seller công bố phiên credit riêng qua workflow có native hold, điều khoản và bảo đảm; Buyer tự chấp thuận theo [MARKETPLACE_AUCTIONS](modules/MARKETPLACE_AUCTIONS.md).

## Bộ dữ liệu có thể tái sử dụng

[Fuzcake Universe](../fuzcake-data/DESCRIPTION.md) chứa danh mục persona, địa chỉ, thẻ/nguồn nạp và thương hiệu hư cấu có [giấy phép riêng](../fuzcake-data/LICENSE), kèm ghi công và nguồn. Đây là dữ liệu mô tả source; việc được đặt trong gói không tự nhập nó vào database hoặc cấp khả năng thanh toán. Ảnh thẻ, icon và font bên thứ ba giữ quyền tương ứng.

## Đọc thông tin thương hiệu

Catalog brand có description giới thiệu đặc thù từng hãng, specialty ngắn, tagline và brief hình ảnh riêng. Các route đọc công khai khi profile bật dùng cùng nguồn fuzcake-data, không chọn tài khoản hoặc trả thông tin nguồn nạp. Hợp đồng, giới hạn trường và cách xử lý lỗi ở [FUZCAKE_BRANDS](modules/FUZCAKE_BRANDS.md). Đọc được mô tả không xác nhận đã có ngân hàng, ví ngoài hoặc hãng vận chuyển thật được kết nối.

## Điều phối fuzcake Delivery

[fuzcake Delivery](modules/FUZCAKE_DELIVERY.md) cung cấp backend điều phối riêng: seller yêu cầu lấy, hệ thống cấp vận đơn/dự tính phí, Admin xác nhận nhận kiện và hành trình. Phí theo phương án đã thống nhất, nằm ngoài checkout; không đồng nghĩa có adapter hãng hoặc thanh toán thực. API có phân quyền địa chỉ riêng và không tái sử dụng vận đơn builtin cũ.

## Đánh giá sản phẩm sau mua

[PRODUCT_REVIEWS](modules/PRODUCT_REVIEWS.md) cung cấp backend đánh giá theo từng đơn, seller phản hồi, Admin quản trị hiển thị, báo cáo và thống kê. Setup không tạo review mua hàng hoặc xác nhận nhận hàng giả; chức năng cùng dùng được ở bootstrap.


## Hộp thư và file tin nhắn

Profile dùng [DIRECT_MESSAGES](modules/DIRECT_MESSAGES.md) của backend chung. File upload trong profile nằm ở media volume dưới fuzcake/uploads/direct, không lấy dataset builtin làm lịch sử chat. Setup không seed tin nhắn, không giả hành vi đọc hoặc consent; GUI hộp thư cần được tích hợp riêng.

## Đấu giá bằng credit thử nghiệm

Seller có ví persona dùng được PARTICIPATION, BID_TOTAL và PREFUNDED_LIMIT qua API backend. Các policy gắn với phiên, có dấu kiểm consent, giữ hàng native, review có bằng chứng và quyết toán credit. Không cần provider ngân hàng để ghi khoản giữ nội bộ.

Operator kiểm và bật native anonymous checkout reservation bằng quyền settings native trước sử dụng đường credit. Đây là bước cấu hình kỹ thuật riêng, không tự suy đã sẵn sàng từ việc seed persona hoặc fixture mô phỏng. devctl saleor-check --auction-stock kiểm adapter và cờ này bằng đọc. Xem [MARKETPLACE_AUCTIONS](modules/MARKETPLACE_AUCTIONS.md) về tham số, quyền và phục hồi.

Bộ khởi chạy frontend tiếp tục chọn frontend-fuzcake-vN theo quy tắc phiên và readiness. Schema/backend mới không tự hoàn thiện giao diện, không bật readiness hoặc khôi phục layout builtin đã loại. frontend-builtin chỉ chạy giao diện được chọn, không seed hoặc tự đổi policy.

[Điều hướng tài liệu](../NAVIGATION.md)
