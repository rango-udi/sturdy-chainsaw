[Navigation](../../NAVIGATION.md)

# Ví và nạp credit fuzcake

Ví fuzcake dùng credit hư cấu có đơn vị VND. Đây không phải tài khoản ngân hàng, không đổi ra tiền thật và không gọi nhà cung cấp thanh toán. Mỗi Persona có một ví thuộc tài khoản đó; Seller và Admin sử dụng cùng không gian ví Customer của mình. Tên trong danh mục thẻ không cấp quyền truy cập ví của người khác.

## Cấu hình

| Biến | Bootstrap | Profile fuzcake | Giá trị được chấp nhận |
|---|---|---|---|
| FUZCAKE_ENABLED | false | true | Cổng profile hiện hành. Tắt thì không phục vụ ví fuzcake. |
| FUZCAKE_WALLET_TOPUP_ENABLED | false | true | true/false; phải cùng bật với profile mới được chuẩn bị/xác nhận nạp. |
| FUZCAKE_WALLET_TOPUP_MAX_AMOUNT | 50000000 | 50000000 | Số nguyên VND từ 1 đến 999999999999999999; còn bị giới hạn bởi sức chứa ví. |
| FUZCAKE_WALLET_TOPUPS_PER_HOUR | 60 | 60 | Số yêu cầu mới mỗi tài khoản trong một giờ, từ 1 đến 10000; yêu cầu đã hủy cũng được tính. Gửi lại cùng tham chiếu không dùng thêm lượt. |

Khai báo ở template `.env.template` và `.env.fuzcake.template`. Bước cấu hình fuzcake chỉ áp dụng các giá trị đã có trong profile được chọn sau xác nhận setup; không bật nạp cho bootstrap thông thường. Không chỉnh env thật trong repository hoặc đưa secret vào Vite. Giới hạn tiền mặc định là giới hạn vận hành credit giả lập, không phải hạn mức của một ngân hàng. Thay giới hạn chỉ có hiệu lực khi backend nạp lại cấu hình; máy chủ kiểm lại lúc xác nhận.

Tắt riêng công tắc nạp vẫn cho đọc số dư, lịch sử, kết quả và hủy yêu cầu đang chờ. Xác nhận lại một yêu cầu đã hoàn thành chỉ đọc kết quả cũ. Tắt cả profile ngừng phục vụ mọi đường ví và nguồn nạp. Không xóa bản ghi để xử lý việc tắt tính năng.

## Số dư và sổ giao dịch

Wallet.balance là tổng credit, Wallet.held_balance là phần đang giữ, số dư khả dụng bằng tổng trừ phần giữ. Cả hai dùng Decimal VND nguyên; database ràng buộc 0 ≤ held_balance ≤ balance. Nạp thêm chỉ tăng balance, giữ nguyên held_balance. Trường held_balance được thêm với mặc định 0 cho ví cũ vì trước đó chưa có khoản giữ trong ví này; migration giữ ID, balance, người sở hữu và entry đã có, không tạo lịch sử giữ hoặc giao dịch thanh toán.

Khoản opening-credit từ 10–50 triệu được tạo đúng một lần lúc tạo ví. Chạy setup lại giữ số dư và khoản giữ đã thay đổi. Một lần nạp hoàn thành tạo WalletEntry riêng với reference `topup:<UUID>` cùng WalletTopup chứa nguồn nạp, số tiền, thời điểm và số dư tổng sau nạp. Các writer hiện hành không sửa hoặc xóa các entry đã ghi. Giao dịch cùng một ví/tham chiếu chỉ có một entry.

Tác vụ nạp không tạo khoản giữ, thanh toán đơn hàng/đấu giá, hoàn tiền hoặc giải ngân. Trường tổng khoản giữ không thay thế sổ nghĩa vụ cần thiết cho những tác vụ đó. Mua đơn một shop dùng sổ WalletOrderPayment trong [WALLET_ORDER_PAYMENTS](WALLET_ORDER_PAYMENTS.md), với tham chiếu nghĩa vụ và writer giữ/chuyển/hoàn riêng. Đấu giá/SCO dùng sổ AuctionCreditHold, chuyển khoản giữ vào payment và ledger phí/bồi thường theo [MARKETPLACE_AUCTIONS](MARKETPLACE_AUCTIONS.md); không chỉ sửa con số để giả rằng đã thu hoặc giải ngân.

## Nguồn nạp

Máy chủ đọc [payment-methods.json](../../fuzcake-data/catalog/payment-methods.json) cùng [catalog brand](../../fuzcake-data/catalog/brands.json). Bank card gồm Treasurarity Bank, United Pantry Bank, Delivas Bank; Another wallet gồm QuantumGem, OneCard, VelvetR, Limy. Mỗi lựa chọn có namecard dùng font và icon chính thức, tên hãng, tên chủ nguồn là display name hiện tại và bốn số đuôi hư cấu. Không yêu cầu số thẻ, CVV, PIN, OTP hay tài khoản ngân hàng thật.

API chỉ trả danh sách sau khi đăng nhập vào tài khoản có Persona/ví và bật nạp. Không trả fictional_holder của người khác trong JSON nguồn, thông tin liên kết nhà cung cấp hoặc toàn bộ dữ liệu Persona. Chuẩn bị yêu cầu chụp tên hãng, tên chủ nguồn và số đuôi vào biên nhận; đổi display name hoặc chỉnh catalog sau đó không đổi thông tin đã chấp nhận. Catalog lỗi không làm mất khả năng xem số dư/lịch sử hoặc đọc/xác nhận một yêu cầu đã chuẩn bị bằng snapshot hợp lệ.

Một hãng có thể có nhiều lựa chọn nguồn với ID riêng; frontend kiểm danh tính thương hiệu một lần nhưng giữ từng ID/đuôi thẻ riêng. Thêm nguồn chỉ cần theo đúng cấu trúc catalog và liên kết đến brand hợp lệ, không sửa component chọn nguồn.

## Thao tác của người dùng

1. Mở `/wallet`, đăng nhập và xem số dư khả dụng, phần đang giữ, tổng credit và lịch sử.
2. Chọn Top up, nhập số tiền nguyên lớn hơn 0 trong giới hạn được hiển thị. Các nút gợi ý chỉ điền số tiền, chưa tạo giao dịch.
3. Chọn Bank card hoặc Another wallet, rồi chọn nguồn. About mở mô tả riêng của hãng. Thông tin giả lập và số tiền luôn hiện trực tiếp, không giấu trong About.
4. Chọn Review top-up để lưu một yêu cầu DRAFT. Chưa cộng credit. Trang xem lại có số tiền, nguồn, ví nhận, số dư khả dụng dự kiến và lời giải thích không thu tiền thật.
5. Change details hủy yêu cầu cũ trước khi cho sửa; giữ số tiền/lựa chọn trong phiên màn hình. Cancel top-up kết thúc yêu cầu mà không cộng tiền. Tải lại trang tìm lại DRAFT từ máy chủ.
6. Confirm simulated top-up hoàn thành yêu cầu, cộng đúng tiền và ghi entry/biên nhận trong cùng giao dịch database. Thành công chỉ hiện sau khi nhận kết quả hoàn chỉnh.
7. Nếu chưa nhận được kết quả, Check top-up status chỉ đọc. Có thể mở lại cùng yêu cầu; không tự gửi lệnh cộng tiền khác. Một lần chuẩn bị bị mất phản hồi có nút gửi lại chính yêu cầu đó với cùng tham chiếu và nội dung.
8. Biên nhận có số tiền, nguồn/tên chủ/số đuôi, ví nhận, thời gian, mã giao dịch và số dư tổng sau nạp. Recent activity mở lại biên nhận và tải tiếp lịch sử, mỗi trang tối đa 50 dòng.

## Trạng thái và khóa

DRAFT chỉ chuyển sang COMPLETED hoặc CANCELLED. Hai trạng thái cuối không mở lại; yêu cầu đã hủy chặn xác nhận muộn, yêu cầu đã hoàn thành chặn hủy và gửi lại xác nhận chỉ trả biên nhận cũ. Mỗi ví tối đa một DRAFT. Muốn bắt đầu yêu cầu khác phải xử lý DRAFT hiện tại trước.

Writer khóa user hiện hành rồi Wallet, cùng thứ tự với account setup; kiểm lại active/Persona, công tắc, hạn mức và sức chứa khi cần. Ghi balance, entry và kết quả hoàn thành cùng transaction. Reference cùng ví nhưng nội dung khác bị từ chối. Một lỗi lưu biên nhận hoàn tác cả khoản cộng và entry. Đây là giao dịch trong một database, không phải cam kết giao dịch xuyên ngân hàng/Saleor.

## HTTP và trường dữ liệu

Tất cả response riêng tư có Cache-Control private/no-store. POST dùng session và CSRF; không hỗ trợ chọn user/wallet/role từ request. Mỗi POST còn gửi walletScope đã đọc từ chính ví. Máy chủ so với ownerScope của ví đang đăng nhập, không dùng giá trị này để tìm ví hoặc cấp quyền. Nếu tài khoản ở tab khác đã đổi, yêu cầu cũ bị từ chối trước khi chuẩn bị/cộng tiền. Khi tải thêm lịch sử hoặc trở lại tab, giao diện kiểm scope và bỏ dữ liệu cũ nếu tài khoản thay đổi; không dựa vào display name để phân biệt vì hai người có thể cùng tên. Các đường truy cập ví của tài khoản khác trả không tìm thấy.

| Đường dẫn | Phương thức | Nội dung |
|---|---|---|
| `/api/fuzcake/wallet/` | GET | Số dư, công tắc/giới hạn, một pendingTopup, tối đa 50 transactions và nextBefore. |
| `/api/fuzcake/wallet/?before=<ID>` | GET | Trang lịch sử trước ID dương nhỏ hơn 2^63; luôn lọc theo ví hiện tại. |
| `/api/fuzcake/wallet/sources/` | GET | items các nguồn nạp cho tài khoản hiện tại, có brand công khai để render/About. |
| `/api/fuzcake/wallet/topups/` | POST | Chuẩn bị yêu cầu từ clientReference, amount, sourceId, walletScope; trả topup và wallet. |
| `/api/fuzcake/wallet/topups/<UUID>/` | GET | Đọc topup và wallet theo tham chiếu của chính ví. |
| `/api/fuzcake/wallet/topups/<UUID>/` | POST | action bắt buộc là confirm hoặc cancel và walletScope đúng ví hiện tại; trả topup và wallet. |

| Trường | Kiểu và ràng buộc | Ý nghĩa |
|---|---|---|
| ownerScope / walletScope | Chuỗi dấu kiểm tài khoản riêng tư 64 ký tự hex; walletScope bắt buộc khi POST | Lấy ownerScope từ GET ví/nguồn nạp rồi gửi lại nguyên giá trị; không lưu browser storage, không hiển thị như định danh công khai, không phải token cấp quyền hoặc tham số chọn ví. |
| clientReference | Chuỗi UUID bắt buộc; không tự sinh nếu thiếu | Một yêu cầu trong chính ví; không phải quyền truy cập. |
| amount | Chuỗi chữ số VND nguyên, 1–18 chữ số, không có zero ở đầu | Không nhận số JSON, null, khoảng trắng, số âm, phần lẻ, dấu phân nhóm hoặc ký hiệu khoa học. Còn phải trong hạn mức/sức chứa. |
| sourceId | Chuỗi bắt buộc 1–64 ký tự, phải có trong nguồn được công bố | Máy chủ tự lấy tên/chủ nguồn; không nhận holder tùy ý. |
| action | Chuỗi confirm/cancel bắt buộc khi POST vào yêu cầu có UUID | GET không đổi trạng thái. |
| balance, availableBalance, heldBalance | Chuỗi Decimal nguyên VND, không null | Tổng, khả dụng, phần giữ; không dùng float. |
| holder | Chuỗi display name | Tên hiện tại của chủ ví. |
| currency, testCredit | VND, true | Phân biệt credit giả lập. |
| topupEnabled, maxTopupAmount | Boolean, chuỗi VND nguyên | Trạng thái cho phép nạp và giới hạn công khai của backend. |
| pendingTopup | Đối tượng topup hoặc null | Một DRAFT nếu còn. |
| transactions, nextBefore | Danh sách tối đa 50 dòng; ID dương hoặc null | Pagination lịch sử; null nghĩa hết trang. |
| topup.reference/state/amount/currency/source | UUID, DRAFT/COMPLETED/CANCELLED, tiền VND, VND, snapshot nguồn | Thông tin yêu cầu được lưu; simulated luôn true. |
| source.id/kind/brandId/name/holder/ending/simulated | Chuỗi ID ổn định tối đa 64 ký tự; bank-card/wallet; ID brand; tên hãng; display name; chuỗi đúng bốn chữ số; true | Nguồn theo tài khoản. Snapshot trong biên nhận giữ nguyên các trường này. |
| source.brand | Đối tượng brand công khai, bắt buộc trong danh sách chọn nguồn | Theo [FUZCAKE_BRANDS](FUZCAKE_BRANDS.md); không chép artwork/brief vào snapshot biên nhận. |
| topup.createdAt/completedAt/balanceAfter | ISO datetime; datetime/null; chuỗi VND/null | Hai trường cuối chỉ có khi hoàn thành. |
| transaction.reference/amount/currency/createdAt/kind/topup | Chuỗi tham chiếu, VND nguyên, VND, ISO datetime, OPENING_CREDIT/TOPUP/ORDER_DEBIT/ORDER_CREDIT/AUCTION_COMPENSATION_DEBIT/AUCTION_COMPENSATION_CREDIT/UNCLASSIFIED, topup/null | Phân loại bằng quan hệ entry với topup hoặc debit/credit của order payment, không đoán từ tiền tố reference. Opening entry không tự bị chuyển thành một biên nhận nạp; chuyển credit đơn không tạo topup. |

POST không nhận trường ngoài danh sách; bỏ trường bắt buộc hoặc null không có nghĩa dùng mặc định. Kết quả lỗi có message và error gồm code/severity/message/field/params. AUTH_REQUIRED 401; AUTH_FORBIDDEN hoặc FEATURE_DISABLED 403; NOT_FOUND 404; CONFLICT 409; RATE_LIMITED 429; PROVIDER_UNAVAILABLE 503; input không hợp lệ 400. Mất mạng hoặc lỗi đọc response sau POST là kết quả chưa rõ; kiểm yêu cầu trước khi tiếp tục, không suy từ lỗi transport rằng tiền chưa được cộng.

## Giao diện và vận hành

Mô-đun nằm trong `frontend-fuzcake-v1`, đường `/wallet`; Brand Library có liên kết Your wallet. Không sử dụng layout hoặc dataset builtin. Launcher marketplace vẫn có điều kiện readiness riêng; mở mô-đun độc lập không làm marketplace được nghiệm thu hoặc thay cơ chế chọn phiên bản.

Sau khi backend của profile đã được operator chuẩn bị, chạy `FUZCAKE_API_TARGET=http://127.0.0.1:18471 npm --prefix frontend-fuzcake-v1 run dev`. Backend phải cho phép origin của Vite trong DJANGO_CSRF_TRUSTED_ORIGINS, ví dụ http://127.0.0.1:5175, và hostname proxy hợp lệ. Production cần reverse proxy cùng origin cho `/api/`, `/auth/`, `/graphql/` và fallback frontend `/wallet`; cấu hình Vite phát triển không thay reverse proxy production. Không đưa mật khẩu hoặc app token vào biến frontend.

Migration `fuzcake.0007_wallet_topups` là thay đổi local database, không gọi Saleor/provider hay tạo credit. Sao lưu theo quy trình deployment trước khi nâng schema. Nếu cần tắt nạp, dùng công tắc; không chạy reverse migration sau khi đã có biên nhận vì có thể mất thông tin đối chiếu. Việc hạ schema sau dữ liệu phát sinh cần kế hoạch chuyển/giữ dữ liệu riêng.



## Mua hàng bằng credit fuzcake

[WALLET_ORDER_PAYMENTS](WALLET_ORDER_PAYMENTS.md) cung cấp luồng mua đơn một hoặc nhiều shop bằng credit: RESERVED/HELD, full refund trước bàn giao sau hủy đã xác nhận, và chuyển sang ví seller đủ điều kiện. Wallet.balance là tổng credit; held_balance làm giảm khả dụng. Statement thêm ORDER_DEBIT/ORDER_CREDIT theo liên kết thật. Điều khoản, waiting period và consent theo đơn riêng; nạp tiền không phải thanh toán cho đơn.

## Tra cứu nghĩa vụ và đối soát

[WALLET_STATEMENT](WALLET_STATEMENT.md) mô tả phân trang giao dịch, chi tiết khoản giữ của đơn/đấu giá/SCO, lịch sử giải tỏa/hoàn và kiểm tổng sổ. Các đường đọc chỉ trả nguồn thuộc chính ví, không thực hiện chuyển tiền hoặc sửa sai lệch. Entry không có nguồn hợp lệ trả UNCLASSIFIED; không tự gọi là credit mở ví.

[Navigation](../../NAVIGATION.md)
