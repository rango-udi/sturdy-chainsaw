[Navigation](../NAVIGATION.md)

# Phạm vi backend phân phối

## Source dùng chung và profile

fuzzy-pancake cung cấp backend marketplace dùng lại. Bootstrap chạy backend không seed nhân vật, tiền hoặc catalog fuzcake. fuzcake là profile dựng sẵn dùng cùng backend, gồm cấu hình, dữ liệu hư cấu và frontend có phiên bản; tên nền tảng triển khai lấy từ PLATFORM_NAME.

Backend xử lý quyền marketplace, chủ gian hàng, đồng thuận, tranh chấp và sổ nghĩa vụ. Saleor giữ catalog, tồn kho, checkout và order. Package native được phân phối phải được áp đồng bộ cho Saleor API, worker và beat theo [ARCHITECTURE](ARCHITECTURE.md). Không cần fork upstream Saleor hoặc cho seller truy cập staff token.

## Thanh toán cơ bản

| Luồng | Khả năng và nguồn xác nhận |
|---|---|
| Credit fuzcake cho đơn một hoặc nhiều shop | Tổng đơn VND nguyên, giữ credit trước native create, phục hồi UNKNOWN, chuyển cho Seller đủ điều kiện và hoàn đủ sau hủy native trước bàn giao theo [WALLET_ORDER_PAYMENTS](modules/WALLET_ORDER_PAYMENTS.md). |
| Đấu giá credit và SCO | PARTICIPATION, BID_TOTAL, PREFUNDED_LIMIT, native hold, consent của đúng người, review/bồi thường, order binding và phí nền tảng theo [MARKETPLACE_AUCTIONS](modules/MARKETPLACE_AUCTIONS.md). |
| Sổ và đối soát credit | Giao dịch, từng khoản giữ, lịch sử đơn/đấu giá/SCO và kiểm tổng sổ local theo [WALLET_STATEMENT](modules/WALLET_STATEMENT.md); chỉ đọc, không sửa số dư hoặc xác nhận native/bank. |
| COD | Đơn và nguồn thu tiền mặt do operator ghi nhận; native posting là thao tác có quyền, bằng chứng và gate riêng. Xem [COD_COLLECTIONS](modules/COD_COLLECTIONS.md) và [COD_NATIVE_POSTING](modules/COD_NATIVE_POSTING.md). |
| Chuyển khoản do operator quản lý | Sổ custody/nghĩa vụ/quyết định cùng bằng chứng theo [HELD_TRANSFERS](modules/HELD_TRANSFERS.md); không tự gọi ngân hàng. |
| VNPAY sandbox | Luồng thử riêng theo [VNPAY_SANDBOX](modules/VNPAY_SANDBOX.md); thành công sandbox không là native paid hoặc tiền đã chuyển. |

Credit fuzcake là tiền thử nghiệm, không đổi ra tiền thật. Native isPaid độc lập với việc credit đã được giữ hoặc chuyển trong ledger. Các phương thức có gate/credential/permission riêng; bật một profile không xác nhận contact, consent, giao hàng hoặc thanh toán cho người dùng.

## Giới hạn của luồng credit cơ bản

Luồng mua bằng ví nhận đơn một shop hoặc nhiều shop với báo giá, consent và nghĩa vụ từng shop theo [MULTI_SHOP_PURCHASES](modules/MULTI_SHOP_PURCHASES.md). Hoàn một phần, thu hồi sau giải ngân, quy trình đổi/trả hàng vật lý và hoa hồng tổng quát có hợp đồng riêng. Chúng không là bước phụ thuộc để một đơn một-shop hợp lệ được giữ, giải ngân hoặc hoàn đủ đúng điều kiện. Hệ thống từ chối yêu cầu ngoài phạm vi của operation thay vì xử lý một phần rồi báo hoàn tất.

Phí Buyer của đấu giá có ledger riêng; không đồng nghĩa đã có hệ thống commission cho mọi giao dịch. Phí vận chuyển ngoài checkout giữ thỏa thuận đã được chấp nhận, không tự trừ thêm vào ví. Dispute hoặc cancellation đang mở chặn giải ngân phần nghĩa vụ liên quan. UNKNOWN giữ binding và tiền; timeout không chứng minh native thất bại.

## Các backend liên quan

Quyền Buyer/Seller/Admin và lịch sử giao dịch áp dụng cho đơn, giao nhận, đánh giá sản phẩm, đấu giá và các hành trình grading/kho đã có hợp đồng. [DIRECT_MESSAGES](modules/DIRECT_MESSAGES.md) và [PRODUCT_MEDIA](modules/PRODUCT_MEDIA.md) mô tả file, quyền, cleanup và vòng đời riêng; TTL tin nhắn không áp sang media sản phẩm. Hướng dẫn đầy đủ được định tuyến qua [MODULE_REFERENCE](MODULE_REFERENCE.md).

[GradeSubmit](modules/GRADESUBMIT.md) có 22 số bước, nhánh 16A/16B, lưu kho và hủy; mỗi thẻ giữ trạng thái riêng. Admin ghi quan sát thực tế theo scope hồ sơ/thẻ/lô/kiện sau preview tập ảnh hưởng, có revision, nonce, audit và lịch sử kiểm lại. Nghiệp vụ receipt/result/return/storage/listing vẫn là nguồn thực thi. Trả thẻ chỉ kết thúc sau owner confirmation, lưu kho sau RELEASED; nhánh đăng bán hoàn tất grading tại bàn giao draft và giữ quan sát công khai riêng, không hứa đã bán hoặc đã xác minh chứng chỉ.

Admin của profile fuzcake chỉ được tự xử lý hoặc đại diện owner khi có grant, flags và Persona phù hợp; API riêng giữ chủ hồ sơ, người thao tác thật và các xác nhận canonical. Bootstrap không tự bật delegation hoặc tạo dữ liệu mẫu. GradeSubmit cần migration grading 0012 và notifications 0004; không backfill lịch sử cũ. Reverse grading 0012 từ chối khi đã có audit, nên phục hồi bằng backup được đối chứng thay vì xóa ledger. Giao diện GradeSubmit mới có phạm vi triển khai riêng với backend.

Frontend mới, AI đánh giá ảnh/dự đoán PSA, cá nhân hóa, Google/Facebook, liên kết tài khoản, SMS thật, GIF/sticker và provider tiền thật không được suy là đã triển khai từ backend hoặc generated client. Grading thủ công và tìm kiếm giữ hợp đồng riêng, không phụ thuộc AI. Các phiên showcase mô phỏng vẫn giữ nguồn hư cấu, không được tự nâng thành consent hoặc native hold.

## Áp dụng và phục hồi

Chạy theo [QUICK_START](../QUICK_START.md), [SCRIPTS](../SCRIPTS.md) và [CONFIGURATION](CONFIGURATION.md). Compose đi kèm phục vụ tích hợp/phát triển; triển khai công khai cần cấu hình secret, DEBUG, TLS/proxy, host, SMTP và volume đúng môi trường, không dùng credential hoặc credit mẫu để nhận tiền thật.

Backup phối hợp database ứng dụng, database Saleor, activity và media trước nâng cấp. Áp init để thêm khóa cấu hình còn thiếu, migrate backend và Saleor theo đúng pin, rồi kiểm smoke/readiness. Không destroy hoặc reset dữ liệu để nâng phiên bản. [DATABASE_GUIDE](DATABASE_GUIDE.md) mô tả phục hồi và đối chiếu; nghĩa vụ UNKNOWN và lịch sử tiền phải được giữ khi khôi phục.

[Navigation](../NAVIGATION.md)
