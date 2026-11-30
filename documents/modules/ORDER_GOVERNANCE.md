[🧭 Điều hướng tài liệu](../../NAVIGATION.md)

# Order participant agreements and complaints

`apps.commerce.order_governance` quản lý đồng ý hủy và hồ sơ khiếu nại giữa customer, đúng seller theo
historical entitlement và support có quyền riêng. Không dùng email, SKU hoặc product catalog hiện tại
để suy quyền với đơn cũ. Trạng thái native Saleor, chuẩn bị của seller và hồ sơ hỗ trợ là ba đối tượng độc lập.

Mua nhiều shop dùng [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md): báo giá được đồng ý, khoản thanh toán và receipt theo từng shop; một shop giao xong không xác nhận thay toàn đơn.

## Trạng thái chuẩn bị tự động

| Seller operation | Work status | displayStatus trả cho customer/seller |
|---|---|---|
| Chưa tiếp nhận | NEW | AWAITING_SELLER_CONFIRMATION |
| Xác nhận đơn | ACCEPTED | CONFIRMED_PREPARING |
| Đóng gói | PACKING | CONFIRMED_PREPARING |
| Sẵn sàng bàn giao | READY_FOR_HANDOVER | READY_FOR_HANDOVER |
| Xác nhận thông tin bàn giao | HANDED_OVER | HANDED_TO_CARRIER |

Dùng `refreshMySellerOrderRecord` và `recordMySellerOrderPreparation` cho nghiệp vụ chính thức.
Server tự suy displayStatus từ work status; client không được tự truyền displayStatus. Đây là trạng thái
phần đơn theo shop của fuzzy-pancake; không tự xác nhận/fulfill native order hoặc đặt dịch vụ carrier.

Bàn giao MANUAL cần carrier, trackingNumber, shippingFee, shippingCurrency và evidenceReference.
Fee là Decimal không âm, tối đa 18 chữ số nguyên và 6 số thập phân; currency phải bằng tiền tệ đơn.
Không mặc định fee=0 khi người nhập bỏ qua. Fee chỉ ghi nhận chi phí đã bàn giao, không tự sửa giá đơn
hoặc ghi thêm nghĩa vụ tiền với customer. Dữ liệu bàn giao cũ giữ fee=null/currency rỗng khi không có thông tin;
không suy phí cũ bằng 0. Work, shipment và audit commit chung. Customer thấy carrier/tracking qua
`myShipmentRecords` và phí qua `myOrderSellerProgress`; seller chỉ thấy phần đơn của mình.

## Hủy đơn với đồng ý giữa các bên

Request hiện có ở [ORDER_CANCELLATIONS](ORDER_CANCELLATIONS.md). Người gửi đồng ý bằng hành động
gửi request. Mọi người bán có entitlement lịch sử trên **toàn đơn** và customer đều là bên liên quan; nếu
customer gửi request, từng seller phải đồng ý, nếu seller gửi thì customer và những seller còn lại phải đồng ý.
Cần ít nhất hai chủ thể khác nhau; thiếu mapping seller không đủ bằng chứng để thực thi.

| API | Inputs | Quyền / tác dụng |
|---|---|---|
| myOrderCancellationAgreements | orderId:ID! req; beforeId:ID opt | Customer hoặc seller liên quan; tóm tắt các inquiry còn retention, không staff notes |
| decideMyOrderCancellation | id:ID!, clientReference:UUID!, expectedRevision:Int!, accepted:Boolean! | Counterparty quyết định một lần; requester không thay mặt counterparty |

Mỗi consent gắn riêng request, không dùng lại đồng ý của request đã đóng cho request mới. Một quyết định
REJECTED đóng inquiry tương ứng; không gọi native cancel. ACCEPTED tăng revision và audit, không tự gửi
lệnh hủy. Muốn đổi quyết định đã lưu phải kết thúc inquiry và gửi inquiry mới theo quota. Replay cùng UUID/
payload trả trạng thái hiện tại với changed=false; UUID khác cho cùng người/request hoặc payload thay đổi
trả CONFLICT. Quyền sở hữu/role/active luôn được kiểm lại khi retry. Không sửa ghi chú của requester.

Request API có counterpartyMessage:String='', shareWithCounterparties:Boolean=false; chỉ chia sẻ
counterpartyMessage khi caller chọn true. message gốc tiếp tục riêng tư requester/admin; nội dung request cũ
không tự broadcast. Counterparty agreement trả message rỗng nếu không có text được chủ động chia sẻ.
Không rỗng counterpartyMessage mà không consent bị OPERATION_ACK_REQUIRED; null text bị từ chối.

Response agreement có id/orderId/status/revision/requesterKind/reason/message/requiredCount/acceptedCount/
allAccepted/myDecision. Không actor ID, customer contact, giá hoặc danh tính shop khác. myDecision là PENDING,
ACCEPTED hoặc REJECTED. API inquiry cũ vẫn giữ scope riêng của requester; API agreement là phần chia sẻ
cần thiết để counterparty quyết định. Không dùng trường message để nhập thông tin của khách khác.

Admin review vẫn cần permission riêng. Native cancel HELD_TRANSFER còn cần
`commerce.execute_held_transfer_cancellations` bên cạnh quyền execute cơ bản/seller tương ứng. Ngay trước lưu ý định native cancel, server khóa order, kiểm đủ
consent, không có complaint OPEN và kiểm tra điều kiện native. Không có endpoint admin bỏ qua consent.
SUPPORTED native cancellation vẫn là toàn đơn chưa có native payment/fulfillment và chưa bàn giao;
SELLER request chỉ được thực thi khi toàn bộ đơn thuộc đúng shop đó. Một bên không đồng ý thì dùng
khiếu nại để support xử lý, không tự hủy/hoàn tiền qua luồng này.

## Khiếu nại và trao đổi riêng tư

| API | Inputs req | Inputs opt/def | Người sử dụng |
|---|---|---|---|
| myOrderParticipants | orderId:ID! | Không | Customer xem store/entitlement trong đơn; seller chỉ phần mình, không customer PII |
| openMyOrderComplaint | entitlementId:ID!, clientReference:UUID!, category:String!, details:String!, shareWithCounterparty:Boolean! | Không | Customer của order hoặc seller của đúng entitlement |
| myOrderComplaints | orderId:ID! | beforeId:ID | Customer: mọi case của đơn; seller: chỉ case của phần hàng mình |
| adminOrderComplaints | orderId:ID! | beforeId:ID | ADMIN với commerce.manage_order_complaints |
| messageOrderComplaint | id:ID!, clientReference:UUID!, expectedRevision:Int!, message:String!, shareWithCounterparty:Boolean! | Không | Hai bên hoặc support được phép |
| orderComplaintMessages | id:ID! | beforeId:ID | Cùng scope case; mới nhất trước, pageSize theo policy |
| closeOrderComplaint | id:ID!, clientReference:UUID!, expectedRevision:Int!, message:String! | withdraw:Boolean=false | withdraw=true: chỉ người mở; false: support độc lập |

shareWithCounterparty phải true, không suy consent từ session hay từ consent activity. category nhận
NOT_RECEIVED/DAMAGED/WRONG_ITEM/PAYMENT/SELLER_OBLIGATION/BUYER_OBLIGATION/OTHER. Text trim,
không rỗng, cấm ASCII control/newline; tối đa messageMaxLength. Bỏ qua/null trường req bị GraphQL từ chối.
withdraw bỏ qua dùng false; null không được coi là true. ID là chuỗi local ID dương; client không chọn
openedBy, owner, actorKind, status hoặc evidence trong message.

Complaint trả id/orderId/entitlementId/status/revision/category/details/resolution/createdAt/closedAt.
OPEN → RESOLVED bởi support hoặc WITHDRAWN bởi người mở; terminal không mở lại. Chỉ một case OPEN
của cùng người trên mỗi entitlement; hai bên có thể mở case riêng. Trao đổi trả id/kind/actorKind/message/
createdAt/evidenceReference=null. actorKind là CUSTOMER/SELLER/SUPPORT, không lộ ID người xử lý.

Support cần active ADMIN và dedicated permission, không được đóng case nếu chính họ là customer hoặc
seller liên quan. Role ADMIN đơn thuần không đọc inbox. Seller khác cùng order không đọc body/thread.
Case OPEN giữ chuẩn bị của đúng seller slice, chặn native cancel và mọi giải ngân toàn đơn. Nếu case mở
khi RELEASE_READY, funds chuyển về HELD và tăng revision cùng transaction; resolution không tự duyệt
lại giải ngân. Sau PAID_OUT/REFUNDED, support vẫn tiếp nhận khiếu nại nhưng không thể đảo tiền đã chuyển
bằng một thay đổi local. Giao hàng có sự cố sau bàn giao cần support/return phù hợp, không giả làm hủy
pre-fulfillment. Không tự thay native order, carrier, custody, certificate hoặc activity.

## Cấu hình, lưu trữ và lỗi

`backend/config/modules/order_governance.toml` ánh xạ POLICY_ORDER_GOVERNANCE_*. enabled=true là cổng
API; tắt cổng không làm mất các hold đã lưu. pageSize=20 (1..100), messageMaxLength=3000 (100..10000),
maxCasesPerOrder=20 (1..100), maxEventsPerOrder=200 (tối thiểu 3×maxCasesPerOrder+10, tối đa 1000).
Quota retained không hồi phục bằng rút/đóng case. Dành capacity kết thúc case và disposition, không để
message làm hết chỗ đóng hồ sơ. Các danh sách trả tối đa pageSize; thread/history dùng beforeId để đọc tiếp.

Complaint, trao đổi, funds và financial audit giữ cùng order, không có API xóa/sửa audit hoặc timeout tự
giải ngân. Đừng nhập dữ liệu cá nhân không cần thiết vào hồ sơ. Cancellation inquiry/consent theo closed
retention gốc; cleanup giữ inquiry nếu funds của order còn HELD/RELEASE_READY/REFUND_READY để bảo toàn
căn cứ refund. Khi nghĩa vụ tiền kết thúc, cleanup áp dụng retention như cấu hình gốc.

ORDER_CONSENT_REQUIRED: chưa đủ đồng ý. ORDER_GOVERNANCE_STATE: state/complaint/obligation chặn thao tác.
ORDER_GOVERNANCE_LIMIT: quota retained. CONFLICT: revision/nonce/amount khác. NOT_FOUND che foreign
scope; AUTH_FORBIDDEN cho thiếu role/permission hoặc tự xử lý; FEATURE_DISABLED cho gate. Audit lỗi
rollback state và record liên quan; local transaction không là distributed transaction với Saleor.

```graphql
query {
  myOrderCancellationAgreements(orderId: "12") {
    id revision status requiredCount acceptedCount allAccepted myDecision
  }
}
mutation Decide($id: ID!, $nonce: UUID!, $revision: Int!) {
  decideMyOrderCancellation(id: $id, clientReference: $nonce,
    expectedRevision: $revision, accepted: true) {
    ok changed agreement { id revision allAccepted } errors { code field message }
  }
}
```

Cấu trúc đầy đủ: [GRAPHQL_MUTATION_REFERENCE](../GRAPHQL_MUTATION_REFERENCE.md),
[GRAPHQL_TYPE_REFERENCE](../GRAPHQL_TYPE_REFERENCE.md). Tiền tạm giữ: [HELD_TRANSFERS](HELD_TRANSFERS.md).

## Mua hàng bằng credit fuzcake

Với phương thức FUZCAKE_WALLET, [WALLET_ORDER_PAYMENTS](WALLET_ORDER_PAYMENTS.md) giữ ledger riêng. Complaint mới tăng payment revision và chốt releaseReviewRequired; đóng hồ sơ không tự khởi động lại auto payout. Seller/Admin có đúng historical entitlement và shop được làm counterparty. Admin fuzcake có quyền wallet được xử lý hồ sơ của đơn credit mà mình là bên liên quan; không ký thay party consent/buyer receipt và không áp ngoại lệ này sang COD/HELD_TRANSFER.

[🧭 Điều hướng tài liệu](../../NAVIGATION.md)
