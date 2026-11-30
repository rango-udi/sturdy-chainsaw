[Navigation](../../NAVIGATION.md)

# Đánh giá sản phẩm sau mua

Mua nhiều shop dùng [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md): báo giá được đồng ý, khoản thanh toán và receipt theo từng shop; một shop giao xong không xác nhận thay toàn đơn.

## Phạm vi và dữ liệu mua hàng

Người mua đánh giá một sản phẩm sau khi đã xác nhận nhận đơn. Mỗi sản phẩm trong mỗi đơn có một đánh giá; mua lại trong đơn khác được đánh giá riêng. Điểm và nội dung đã gửi không có API sửa. Đây là đánh giá sản phẩm, khác [đánh giá người bán](SELLER_REVIEWS.md) và [bình luận sản phẩm](PRODUCT_COMMENTS.md). Cả bootstrap và fuzcake dùng cùng backend; tên bảng lịch sử trong app fuzcake không giới hạn chức năng vào dữ liệu fuzcake.

Backend nhận diện chủ đơn bằng session, không nhận tài khoản tác giả từ client. OrderPlacement phải đã tạo thành công, có OrderReceiptConfirmation do đúng người mua xác nhận. Hạn đánh giá tính từ confirmedAt cộng reviewWindowDays đã lưu trong receipt. PRODUCT_REVIEW_WINDOW_DAYS mặc định 14 chỉ áp cho receipt mới; đổi mặc định không kéo dài hạn của đơn cũ. Giới hạn này không phải thời hạn giải ngân hoặc hủy đơn.

Quyền đánh giá lấy từ seller_snapshot đã chụp trước native create và OrderSellerEntitlement đã được đối chiếu bằng native order. Kiểm product/variant/quantity hợp lệ, tổng số lượng đúng phần đơn và đúng seller/store lịch sử. Không suy giao dịch từ SKU, email, tên sản phẩm hoặc chủ catalog hiện tại. Không đánh giá sản phẩm do mình bán hoặc gian hàng hiện thuộc mình; không tự bổ sung quyền cho đơn cũ thiếu bằng chứng. Một product xuất hiện trong hai phần đơn với người bán khác nhau là dữ liệu mơ hồ, không tự chọn một seller để nhận đánh giá.

Sau receipt, nghiệp vụ review dùng bằng chứng đã lưu, không gọi lại Saleor hoặc gửi tác vụ thanh toán/vận chuyển. Mất kết nối native không ngăn người mua xem lịch sử riêng và gửi đánh giá còn hạn. Danh sách được phép đánh giá trả tên listing hiện tại để nhận diện; nếu listing không còn thì dùng nhãn chung. Tên này chỉ dùng hiển thị, không làm bằng chứng mua hàng hoặc thay seller. Không thay giá mua lịch sử bằng giá catalog mới.

## Phản hồi của seller và quản trị nội dung

Đánh giá mới hiển thị ngay, trừ khi Admin ẩn. Seller gốc của phần đơn, vẫn sở hữu shop, được gửi một phản hồi không chỉnh sửa cho đánh giá đang hiển thị. SELLER hoặc ADMIN trong không gian seller phải thỏa cùng điều kiện; có role Admin không mở quyền trả lời cho shop khác. Shop tạm nghỉ vẫn phản hồi đơn đã mua; shop bị đình chỉ không gửi phản hồi mới. Chuyển listing hoặc đổi owner không chuyển quyền phản hồi của đánh giá cũ. Đánh giá lịch sử chưa có entitlement riêng không được tự gắn seller bằng catalog hiện tại.

Admin có permission riêng được ẩn/hiện đánh giá hoặc phản hồi độc lập. Ẩn parent ngăn cả parent/reply xuất hiện công khai; hiện lại parent không tự hiện một reply đã bị ẩn riêng. Nội dung và sao không bị sửa. Admin quản trị chỉ thay hiển thị, không ký thay người mua nhận hàng hoặc tạo một đánh giá mua hàng. Các thao tác không yêu cầu người dùng xác nhận được ghi trực tiếp bởi Admin có quyền, kể cả nội dung do tài khoản đó đăng; vẫn có revision và audit.

Mỗi lần tạo, phản hồi hoặc thay hiển thị ghi thêm sự kiện, không sao chép nội dung/địa chỉ vào audit. Lịch sử quản trị cho biết kind, revision, reason, displayName và thời điểm; không công khai lịch sử kiểm duyệt như lịch sử chỉnh sửa của tác giả. Nội dung tác giả bất biến nên không có lịch sử các bản sửa đánh giá.

## Quyền đọc và danh tính

| Bên đọc | Phạm vi |
|---|---|
| Guest/tài khoản bất kỳ | Chỉ đánh giá không hidden, tác giả còn được phép dùng profile và sản phẩm hiện công khai qua catalog anonymous. Reply phải không hidden và tác giả còn hoạt động. |
| Tác giả | Lịch sử đánh giá của mình, gồm nội dung bị ẩn và ID đơn riêng. Không thấy reply bị ẩn của người khác. |
| Seller | Đánh giá thuộc đúng seller lịch sử, shop vẫn của mình; không có ID order/receipt/buyer hoặc địa chỉ. Thấy phản hồi do mình đăng kể cả khi bị ẩn. |
| Admin xem | ADMIN và `fuzcake.view_product_reviews` hoặc quyền quản trị; danh sách, chi tiết và audit, không có thông tin order/contact trong schema review. |
| Admin thay hiển thị | ADMIN và `fuzcake.moderate_product_reviews`. Role/is_staff đơn lẻ không đủ; Admin fuzcake mặc định theo cơ chế quyền hệ thống của tài khoản được tạo. |

Danh tính công khai chỉ display name, không email, username hoặc account ID. Public type không khai báo orderId; trường này chỉ nằm trong type riêng của tác giả. Persona fuzcake bị loại khỏi public reviews khi FUZCAKE_ENABLED=false, đồng thời không được thao tác bằng session cũ. Fresh active/password/sessionVersion/role/permission được đọc lại trước ghi. Mọi query review không tạo activity event, không thu thập hành vi tìm kiếm và không tự chạy notification worker.

## API GraphQL

Endpoint `/graphql/` dùng session và CSRF cho mutation. Các query dưới đây có kết quả trực tiếp; domain error theo registry chung. Mutation trả ok, recorded, review, errors. ID là ID local hoặc product ID native công khai; không nhận order/checkout capability native từ browser.

| Operation | Input và kết quả |
|---|---|
| `myProductReviewEligibility` | orderId: ID!; items {productId, productName, reviewed}, deadline nullable, expired, receiptRequired. Chưa receipt trả items rỗng; đơn của người khác trả NOT_FOUND. |
| `createMyProductReview` | orderId: ID!, product: ID!, stars: Int! 1–5, clientReference: UUID!; body mặc định rỗng. Không nhận body=null. Trả review riêng của tác giả và orderId. |
| `productReviews` | product: ID!; page mặc định 1, tối đa 10000; stars tùy chọn 1–5, search mặc định rỗng tối đa 200 ký tự; sort mặc định NEWEST, nhận NEWEST/OLDEST/HIGHEST/LOWEST. Trả items, totalCount, page, pageSize, hasNextPage. |
| `productReviewSummary` | product: ID!; reviewCount, averageStars nullable, đủ năm bucket {stars,count}, source. Tính trên toàn bộ review được công khai của sản phẩm, không phụ thuộc trang hoặc bộ lọc danh sách. |
| `myProductReviews`, `myStoreProductReviews`, `adminProductReviews` | first tùy chọn từ 1 đến page_size, beforeId tùy chọn để lấy ID nhỏ hơn; product và status PUBLISHED/HIDDEN tùy chọn. Trả items/totalCount/hasNextPage/endId. Mới nhất trước; totalCount trước cursor. |
| `myProductReview`, `adminProductReview` | id: ID!; chi tiết theo scope tương ứng. |
| `respondMyProductReview` | id: ID!, expectedRevision: Int!, body: String!, clientReference: UUID!. Body không rỗng; chỉ tạo một phản hồi. |
| `moderateProductReview` | id: ID!, expectedRevision: Int!, target: REVIEW hoặc REPLY, hidden: Boolean!, clientReference: UUID!; reason tùy chọn. |
| `adminProductReviewHistory` | id: ID!; lịch sử quản trị theo thứ tự revision. |

Với public listing, bỏ page/search/sort dùng mặc định; gửi null cho các trường này bị từ chối. Stars bỏ qua/null nghĩa là không lọc sao. Private first bỏ qua/null dùng page_size; beforeId/product/status bỏ qua/null nghĩa là chưa có cursor hoặc filter tương ứng. Reason bỏ qua/null dùng OTHER khi ẩn và CONTENT_APPROVED khi hiện. Body chỉ mặc định rỗng khi bỏ qua, không khi gửi null.

Public review gồm id, productId, displayName, stars, body, verifiedPurchase=true, source=RECEIPT_CONFIRMED_PRODUCT_REVIEW, status, revision, createdAt, updatedAt, reply nullable. Reply có id/displayName/body/status/createdAt. updatedAt phản ánh lần ghi trạng thái hoặc phản hồi, không có nghĩa tác giả đã sửa nội dung. Với review lịch sử chưa có updatedAt, dùng createdAt khi đọc, không ghi lại ngày giả vào database.

Search đối chiếu body hoặc display name. Sort điểm cùng sao dùng ID mới nhất để ổn định thứ tự; page ngoài kết quả trả danh sách rỗng, không kéo về trang khác. Nếu không có review, count=0, averageStars=null, năm bucket bằng 0. Trung bình dùng Decimal, làm tròn half-up đến hai chữ số. Review bị ẩn, tác giả inactive hoặc persona ngoài profile không đóng góp vào điểm.

Danh sách HIDDEN quản trị còn tìm được review có reply hidden dù parent đang PUBLISHED. Tác giả/seller không nhận thêm quyền từ filter; phạm vi sở hữu luôn được áp trước. Muốn xem đầy đủ audit cần permission Admin riêng.

## Chuỗi, revision, gửi lại và giới hạn

Body/reply dùng plain text, chuẩn hóa Unicode NFC, CRLF về newline và trim. Cho phép newline/tab, từ chối các control/surrogate khác. Body rỗng hợp lệ khi chỉ chấm sao; reply không được rỗng. Không nhận upload media; GIF/sticker thuộc phần tạm hoãn, không tự mở tiếp nhận file vào review.

Dùng UUID mới cho mỗi hành động và giữ UUID đó nếu mất phản hồi. Tạo lại cùng nội dung trả review hiện tại với recorded=false, không tạo thêm sao, reply, audit hoặc thông báo. Body thay đổi, thao tác khác hoặc expectedRevision khác của reply/moderation với UUID cũ bị CONFLICT. Replay không hiện lại một review đã bị ẩn về sau. Review cũ chưa có event journal vẫn đối chiếu nonce/payload đã lưu; không thêm audit giả cho lần tạo trong quá khứ.

Parent revision dùng chung cho reply và moderation. Hai tab hoặc hai người cùng revision chỉ có một thao tác thắng; tải lại trước thao tác tiếp theo. Account locks theo ID tăng dần trước store/review; tạo review khóa actor rồi order. State, audit, nonce và outbox cùng transaction. Không coi transaction local là giao dịch xuyên Saleor.

max_events giới hạn lần ghi mới; Admin vẫn được ẩn ở trần để nội dung cần gỡ không bị giữ online vì quota. Không được hiện lại hoặc tạo phản hồi sau khi hết trần. Hai trường có thể bị ẩn riêng nên số event có thể vượt trần tối đa hai lần ẩn kết thúc. Khi cần thay giới hạn, đối soát và cập nhật cấu hình; không xóa lịch sử để tạo review mới.

## Báo cáo vi phạm và thông báo

Dùng `reportViolation` hiện có với targetKind=PRODUCT_REVIEW hoặc PRODUCT_REPLY, targetReference là ID review/reply đang công khai. Reason nhận SPAM/ABUSE/PERSONAL_DATA/MISLEADING/OTHER; details và clientReference theo [VIOLATION_REPORTS](VIOLATION_REPORTS.md). Backend kiểm nội dung và sản phẩm còn public trước ghi. Không sao chép order, receipt, body, địa chỉ hoặc thông tin riêng vào source_context. Không có URL/file tùy ý để fetch.

Báo cáo là hồ sơ riêng có retention/quota, chỉ người báo cáo và Admin có quyền đọc theo hợp đồng moderation. Quyết định CONFIRMED không tự ẩn review hoặc phạt tài khoản; Admin dùng moderateProductReview riêng nếu cần. Tắt product reviews chặn báo cáo mới qua nguồn này, nhưng giữ hồ sơ hiện có theo retention. Sau native catalog read, kiểm lại session trước commit hồ sơ.

Tạo review gửi ORDERS riêng cho seller gốc còn sở hữu shop. Seller phản hồi gửi ORDERS cho buyer; thay hiển thị gửi đúng người liên quan, loại actor. Tôn trọng preference ORDERS và dùng [notification outbox](NOTIFICATIONS.md); thông báo không chứa nội dung đánh giá, lý do, email hoặc địa chỉ. Worker chưa xử lý không được coi là đã giao thông báo. Lỗi outbox rollback cả thao tác review.

## HTTP tương thích

GET `/api/purchases/ORDER/review-eligibility/` giữ các trường items/productId/productName/reviewed/deadline/expired; thêm receiptRequired. POST `/api/product-reviews/` giữ orderId là số nguyên dương, productId, stars, body mặc định rỗng, clientReference; không nhận trường khác. HTTP 201 khi tạo, 200 khi replay, thêm recorded; PATCH vẫn không được phép. Review output giữ displayName/stars/body/verifiedPurchase/createdAt và thêm ID/status/revision/reply/source.

GET `/api/product-reviews/?productId=ID&page=N` giữ items/total/page, thêm pageSize/hasNextPage; hỗ trợ stars/search/sort. Sort HTTP không phân biệt hoa/thường. Query lặp cùng key hoặc key lạ bị từ chối. Lỗi có message dễ hiểu và error {code,severity,message,field,params}; AUTH_REQUIRED 401, forbidden/feature off 403, foreign resource 404, conflict/ineligible/state 409, provider/network 503, input khác 400. Các response không cache công khai; session/CSRF vẫn dùng cơ chế Django chuẩn.

## Cấu hình và nâng cấp

| Key trong `.env`, tiền tố `POLICY_PRODUCT_REVIEWS_` | Mặc định | Bounds và ý nghĩa |
|---|---|---|
| ENABLED | true | Chỉ true/false; giữ hành vi review hiện có ở cả hai profile. |
| PAGE_SIZE | 10 | 1–100 cho public page và giới hạn private first. |
| BODY_MAX_LENGTH | 5000 | 1–10000 ký tự sau chuẩn hóa, cũng chặn input thô vượt hard cap. |
| REPLY_MAX_LENGTH | 5000 | 1–10000 ký tự; reply còn phải có nội dung. |
| MAX_EVENTS | 100 | 5–1000; ẩn nội dung giữ đường riêng như trên. |

`.env.fuzcake.template` có flag và các giới hạn override dạng comment. Profile có khai báo thì được áp; bỏ qua giới hạn giữ giá trị runtime hiện hành. Boolean/số/bounds sai bị từ chối trước atomic replacement. Init thêm key thiếu, giữ credential và lựa chọn runtime; setup không tạo review/reply/consent mẫu. publicConfig.productReviews công bố cùng giá trị. Orders history phải bật để tạo review hoặc đọc eligibility; không cần bật native checkout chỉ để đọc đánh giá đã lưu.

ENABLED=false chặn public listing/summary, eligibility, tạo và phản hồi mới. Owner/seller/Admin vẫn đọc lịch sử riêng, khôi phục thao tác đã ghi và Admin vẫn quản trị nội dung. Thu hồi role/permission/profile vẫn có hiệu lực khi replay. Không dùng false để xóa dữ liệu.

Sao lưu database/cấu hình, dừng writer cũ, init các key thiếu rồi áp migration `fuzcake.0008_product_review_management` và `moderation.0004_product_review_management`; cấp permission cần thiết trước mở hàng đợi Admin. Không destroy hoặc reset setup. Cấu trúc bảng cũ, ID, stars/body/hidden/receipt/nonce được giữ. Review cũ có entitlement=null, revision=1, updatedAt=null và không tạo event quá khứ; không tự gắn seller dựa vào listing hiện tại. Admin vẫn đọc/ẩn/hiện review cũ, tác giả vẫn đọc/replay; không tự mở quyền reply cho seller khi chưa có binding riêng.

Reverse từ chối khi đã có reply, audit, binding review mới hoặc báo cáo dùng kind mới. Nếu cần quay source cũ, giữ schema tương thích hoặc phục hồi bản sao lưu phối hợp đã đối soát; không fake migration/xóa hồ sơ để qua guard. Các lựa chọn provider, lifecycle bootstrap/fuzcake và dữ liệu ví/native order không bị thay bằng quy trình review.

[Navigation](../../NAVIGATION.md)
