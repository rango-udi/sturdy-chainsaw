[Điều hướng tài liệu](../NAVIGATION.md)

# Dữ liệu fuzcake

## Tài khoản và nội dung được tạo

Fuzcake setup tạo 200 persona từ danh sách tên/email đã cung cấp: 160 Customer, 39 Seller và một Admin. Seller/Admin có gian hàng và không gian người mua của chính mình. Mỗi persona có địa chỉ mặc định khi sổ trống và ví test được cấp ngẫu nhiên 10–50 triệu VND đúng một lần. Các tài khoản khác trong database không thuộc tập này và không bị đổi quyền, mật khẩu hoặc xóa.

Email đầu tiên là john.atkinson@fuzcake.set; Seller đầu tiên là rebecca.knight@fuzcake.set; Admin là morgan.sterling@fuzcake.set. Mật khẩu theo ba vai trò được lấy từ BUILTIN_CUSTOMER_PASSWORD, BUILTIN_SELLER_PASSWORD và BUILTIN_ADMIN_PASSWORD trong `.env.fuzcake`. Các khóa tên/email Admin cũ được giữ để đọc cấu hình legacy; danh tính Admin fuzcake do danh sách persona xác định, không đổi bằng các khóa legacy đó. Staff Saleor vẫn là tài khoản riêng dùng Dashboard.

Luồng mới cũng tạo 12 bài cộng đồng, 30 phản hồi và lựa chọn Fuzcake Delivery trong 40 gian hàng. Nội dung là hư cấu, không phải đánh giá mua hàng hoặc chứng nhận giao dịch thật. Chạy lại giữ nội dung, địa chỉ, credential, số dư và trạng thái đã chỉnh; không tự xác nhận contact, consent, receipt hoặc delivery.

## Catalog và những phần chưa có

JSON nguồn `media/fuzcake/datas/cardList_en.json` có 2.312 thẻ đủ điều kiện; parser kiểm định danh và URL ảnh, giữ tên/mô tả/thuộc tính, tính giá card_idx × 10 VND. Lệnh check_fuzcake_catalog chỉ kiểm dữ liệu. Setup gọi seed_fuzcake_catalog để nhập thông tin, ảnh, giá và kênh bán qua Saleor; chạy lại giữ listing đã hoàn thành và các chỉnh sửa sau đó.

Setup mới chưa tạo các đơn mua/review/bình luận/view theo mỗi sản phẩm. Đã có năm auction cuối 2027 và tám gói grading minh họa. Ví có [luồng mua đơn một hoặc nhiều shop bằng credit](modules/WALLET_ORDER_PAYMENTS.md), giữ khoản dành cho đơn, chuyển cho seller đủ điều kiện và hoàn đủ sau hủy trước bàn giao đã xác nhận. Setup không tạo lịch sử mua/thanh toán giả. [Đấu giá credit và SCO](modules/MARKETPLACE_AUCTIONS.md) có workflow giữ/chuyển/hoàn riêng; năm phiên showcase được seed vẫn giữ nguồn mô phỏng, không tự có native hold hoặc consent. Hoàn một phần có phạm vi riêng. Fuzcake Delivery đã có [backend điều phối](modules/FUZCAKE_DELIVERY.md), nhưng chưa có giao diện điều phối riêng và setup không tạo booking hoặc lịch sử nhận kiện giả. [FUZCAKE](FUZCAKE.md) mô tả đầy đủ phần đang có và cấu hình.

Importer chỉ dùng một kênh VND đang hoạt động; không sửa currency hoặc tự mở lại kênh. Sản phẩm mới được phân cho 40 gian hàng bằng định danh nguồn ổn định, không phụ thuộc thứ tự dòng JSON. Các danh mục và thuộc tính nguồn được giữ; backend không yêu cầu mọi sản phẩm phải là thẻ TCG. Điều kiện truy cập publisher và cách đối soát kết quả chưa rõ ở [FUZCAKE_CATALOG_IMPORT](modules/FUZCAKE_CATALOG_IMPORT.md).

## Dữ liệu cũ và giấy phép

Dataset 100 listing/20 customer/5 seller của luồng builtin trước đây không còn được gọi bởi fuzcake-setup hoặc alias builtin-setup. Fixture/importer cũ còn trong source để bảo toàn kiểm thử và khả năng đối soát; không phải dữ liệu mới. Không tự xóa các record cũ trong database vì chúng có thể đã gắn với giao dịch. Muốn chuyển môi trường đã dùng bộ cũ cần đối soát quan hệ và backup riêng trước khi dọn dữ liệu.

Artwork và JSON từ nguồn bên ngoài giữ quyền của tác giả/nhà cung cấp; giấy phép AGPL của mã nguồn không thay thế quyền của dữ liệu. Giữ attribution và kiểm điều kiện phân phối trước khi đưa artwork vào bản phát hành. Không đưa upload riêng tư hoặc runtime env vào source ZIP; JSON đầu vào được allowlist riêng.

## Bộ dữ liệu có thể tái sử dụng

[Fuzcake Universe](../fuzcake-data/DESCRIPTION.md) chứa danh mục persona, địa chỉ, thẻ/nguồn nạp và thương hiệu hư cấu có [giấy phép riêng](../fuzcake-data/LICENSE), kèm ghi công và nguồn. Đây là dữ liệu mô tả source; việc được đặt trong gói không tự nhập nó vào database hoặc cấp khả năng thanh toán. Ảnh thẻ, icon và font bên thứ ba giữ quyền tương ứng.

[Điều hướng tài liệu](../NAVIGATION.md)
