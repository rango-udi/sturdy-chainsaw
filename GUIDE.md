[Điều hướng tài liệu](NAVIGATION.md)

# Hướng dẫn sử dụng fuzzy-pancake

## Chọn luồng khởi chạy

`fuzcake-setup` là luồng duy nhất để chuẩn bị bộ giao diện đi kèm, tích hợp Saleor, tài khoản mẫu và Dashboard. `bootstrap` chỉ dựng nền tảng backend, phục vụ người tự xây giao diện. `frontend-builtin` dùng API/dữ liệu đã có và khởi chạy hai giao diện mà không tạo lại tài khoản.

Bắt đầu theo [QUICK_START](QUICK_START.md), kiểm tra toàn bộ địa chỉ/process tại [SERVICE_URLS](documents/SERVICE_URLS.md), quản lý vòng đời bằng [SCRIPTS](SCRIPTS.md). Cổng host do Docker cấp; không đoán 5173 hoặc 8000. Các dịch vụ web mặc định bind loopback.

Xem [FUZCAKE](documents/FUZCAKE.md) trước khi tạo dữ liệu: catalog có importer và cần truy cập publisher; backend ví hỗ trợ mua đơn một hoặc nhiều shop và đấu giá credit theo hợp đồng, còn giao diện điều phối carrier có phạm vi riêng. Đọc [phạm vi backend phân phối](documents/BACKEND_DISTRIBUTION.md) trước khi chọn phương thức thanh toán. Bootstrap không seed và không tự xóa dữ liệu cũ; khi chuyển môi trường từng dùng fuzcake sang sử dụng thật, đặt FUZCAKE_ENABLED=false và đối soát dữ liệu trước khi nhận giao dịch.

## Tài khoản và nghiệp vụ

Customer duyệt sản phẩm, favorite/follow, giỏ/checkout, yêu cầu mua, đấu giá, đơn hàng và thông báo riêng. Seller quản lý shop, sản phẩm, phương án giao hàng, auction và phần đơn hàng của mình. Admin nền tảng thực hiện workflow được cấp quyền. Staff Saleor quản trị native Saleor trên Dashboard và có credential riêng. Không dùng tài khoản fuzzy-pancake để đăng nhập Saleor hoặc ngược lại.

Dữ liệu mẫu là tài khoản/listing thông thường; thao tác chịu chính sách và API thật. Phiên đấu giá credit dùng khoản giữ và order native theo [MARKETPLACE_AUCTIONS](documents/modules/MARKETPLACE_AUCTIONS.md). Phiên showcase/simulator giữ nguồn mô phỏng riêng; credit fuzcake không là tiền ngân hàng. Phí carrier do recipient/seller thanh toán trực tiếp ngoài tổng checkout theo điều kiện shop. Grading/storage không tự xác nhận kết quả hoặc custody. Hợp đồng chi tiết có trong [MODULE_REFERENCE](documents/MODULE_REFERENCE.md) và [WORKBENCH](documents/frontend/WORKBENCH.md).

## Nâng cấp và xử lý lỗi

Giữ env, media và volumes khi cập nhật source; init chỉ thêm khóa còn thiếu và nhập cấu hình cũ. Migration đổi role người mua thành CUSTOMER, giữ ID/hash mật khẩu và quan hệ nghiệp vụ; inquiry hủy đơn của customer cũng được chuyển mã tương ứng. Khi credential/profile khác database, dừng để đối soát, không tự reset password.

Dùng diagnostics để xem job migration và DB/cache; dùng [STARTUP_RECOVERY](STARTUP_RECOVERY.md) cho lỗi đã biết. [DATABASE_GUIDE](documents/DATABASE_GUIDE.md) hướng dẫn backup và vòng đời dữ liệu. [LICENSE_GUIDE](LICENSE_GUIDE.md) và thông báo trong frontend-builtin/ giữ nguyên phạm vi bản quyền/AGPL.

[Điều hướng tài liệu](NAVIGATION.md)
