[🧭 Điều hướng tài liệu](../../NAVIGATION.md)

# Prepaid held-transfer orders and manual disposition

`placeMyHeldTransferOrder` tạo đơn trả trước bằng chuyển khoản giữ tại nền tảng, khác COD và VNPAY sandbox.
Sổ `OrderFunds` ghi nhận việc operator đã kiểm tra tiền trong custody; API không tự giữ hạn mức ở ngân hàng,
không tạo PSP authorization/capture và không gửi payout/refund qua ngân hàng. Chỉ sau khi có tích hợp PSP
với authorization/hold/capture/settlement được xác thực mới có thể công bố pspHoldVerified=true;
module này luôn trả pspHoldVerified=false, bankTransferPerformed=false.

## Đặt đơn và thanh toán trước

Dùng cùng checkout server-bound, fresh total/updatedAt và acceptedTerms như
[ORDER_PLACEMENT](ORDER_PLACEMENT.md). Args placeMyHeldTransferOrder: clientReference:UUID!,
expectedUpdatedAt:DateTime!, expectedTotal:Decimal!, currency:String!, termsVersion:String!,
acceptedTerms:Boolean!. Không mặc định cho trường req; acceptedTerms phải true. Đọc orderGovernancePolicy
để hiển thị transferInstructions và publicConfig.orders để lấy termsVersion. Phải tăng termsVersion khi
đổi điều kiện công khai. Không đưa bank credential hoặc thông tin riêng của khách vào instructions công khai.

Checkout chuyển khoản giữ nhận một shop, hoặc nhiều shop với báo giá và đồng ý theo [MULTI_SHOP_PURCHASES](MULTI_SHOP_PURCHASES.md); mọi line phải có historical product/variant/quantity mapping. Không tự lấy tổng đơn nhiều seller để trả cho một seller. COD giữ hành vi nhiều shop theo module
hiện hữu. Intent và OrderFunds(AWAITING_PAYMENT) commit trước một lần native orderCreateFromCheckout;
metadata native ghi cxtra.payment_method=HELD_TRANSFER. UNKNOWN chỉ reconcile đọc, không gửi lại create.
Không tạo payment record thật từ việc customer chọn phương thức. Saleor vẫn có thể gửi email theo channel.

BuyerOrderPlacement/BuyerOrder/BuyerOrderSummary có paymentMethod=COD hoặc HELD_TRANSFER. Native
isPaid và totalCharged vẫn phản ánh Saleor, độc lập với số tiền operator ghi nhận đang giữ. Seller chỉ chuẩn
bị HELD_TRANSFER khi funds=HELD; tắt cổng API tiền không gỡ hold này. Thu COD không nhận đơn HELD_TRANSFER.
VNPAY sandbox không ghi vào OrderFunds hoặc mở khóa chuẩn bị.

Mỗi phần shop mới có OrderFunds riêng. Singular API/action/history nhận allocationId opt; khi nhiều phần phải chọn ID. Buyer receipt và seller completion chỉ áp dụng phần đó; trả amount cho seller chỉ trong phạm vi allocation riêng. Nghĩa vụ một shop cũ giữ nguyên ID/digest/history.

## Trạng thái và điều kiện

| Trạng thái | Ý nghĩa | Bước cho phép |
|---|---|---|
| AWAITING_PAYMENT | Chưa xác minh tiền trong custody | Operator RECORD_HELD |
| HELD | Operator đã ghi nhận tiền giữ tại nền tảng | Hai bên hoàn thành; authorize release/refund theo bằng chứng |
| RELEASE_READY | Đủ điều kiện giải ngân đã được operator kiểm tra | Operator thứ hai ghi nhận khoản chi thực tế |
| REFUND_READY | Native CANCELED và đủ đồng ý hủy | Operator thứ hai ghi nhận hoàn tiền thực tế |
| PAID_OUT | Operator ghi nhận đã chi trả thực tế | Terminal, không tự đảo tiền |
| REFUNDED | Operator ghi nhận đã hoàn tiền thực tế | Terminal, không tự đảo tiền |

Không tự chuyển tiền khi đặt đơn, xác nhận đơn hoặc hết thời gian. RELEASE_READY/REFUND_READY là điều
kiện cho phép tác nghiệp tiếp theo, không phải xác nhận ngân hàng. Case OPEN mở sau RELEASE_READY
chuyển funds về HELD cùng audit để chặn khoản chi mới. Việc hủy chưa đồng thuận không tự hoàn tiền.

## GraphQL và thuộc tính

| API | Inputs | Kết quả / scope |
|---|---|---|
| orderGovernancePolicy | Không | Cổng, bounds và hướng dẫn công khai |
| myHeldOrderFunds | orderId:ID! | Customer hoặc seller lịch sử còn quyền; COD không có ledger trả null |
| adminHeldOrderFunds | orderId:ID! | Dedicated funds operator |
| myHeldOrderFundsHistory | orderId:ID!, beforeId:ID opt | Audit tiền, không proof, không body case của shop khác |
| adminHeldOrderFundsHistory | orderId:ID!, beforeId:ID opt | Dedicated operator, có proof UUID |
| actOnHeldOrderFunds | Bảng dưới | ok/changed/funds/errors; không gọi ngân hàng |

| Argument | Type / req-opt | Validation / null/default |
|---|---|---|
| orderId | ID! req | Local order ID dương, server-bound |
| allocationId | ID opt | Bỏ qua/null cho ledger duy nhất; khi có nhiều khoản phải chọn allocation trong quyền |
| clientReference | UUID! req | Mã thao tác mới; giữ khi retry cùng payload |
| expectedRevision | Int! req | >0, đúng revision ledger vừa đọc |
| action | String! req | Một trong các action bên dưới |
| operationsConfirmed | Boolean! req | true; caller khẳng định hành động/thông tin thực tế |
| amount | Decimal opt | Staff action bắt buộc, >0, tối đa 18 số nguyên/6 số thập phân, khớp ledger |
| currency | String opt | Staff action bắt buộc, khớp ledger; không tự FX |
| evidenceReference | UUID opt | Staff action bắt buộc, chứng từ riêng tư; không URL hoặc tự fetch |

Bỏ qua/null ba trường opt chỉ hợp lệ với action của customer/seller. Action của hai bên phải bỏ qua hoặc null
cả ba field này; không được tự cấp evidence hoặc số tiền cho mình. Ledger amount lấy từ native checkout total,
không nhận số tiền tùy ý để tăng/giảm. shippingFee của seller là thông tin chi phí, không cộng lại vào ledger.

| Action | Caller và điều kiện |
|---|---|
| RECORD_HELD | Active ADMIN với commerce.manage_held_order_funds, không là customer/seller liên quan; đã kiểm chứng tiền thực tế giữ ở nền tảng. Fresh native pre-fulfillment, exact amount, chưa native paid, không open case/cancellation |
| SELLER_COMPLETE | Chính SELLER, store còn sở hữu/không suspended, MANUAL HANDED_OVER; một confirmation/entitlement |
| BUYER_COMPLETE | Chính customer khẳng định nhận đủ hàng; mọi shipment MANUAL theo entitlement đã báo DELIVERED; một confirmation |
| AUTHORIZE_RELEASE | Funds operator, buyerCompleted và toàn bộ seller confirmations, không OPEN complaint/active cancellation, native không CANCELED/paid, exact native total và amount phần đã chọn |
| AUTHORIZE_REFUND | Funds operator, native CANCELED, inquiry COMPLETED có đủ consent, không OPEN complaint |
| RECORD_PAYOUT | Funds operator khác người RECORD_HELD, RELEASE_READY; fresh facts, exact total và không complaint/cancellation |
| RECORD_REFUND | Funds operator khác người RECORD_HELD, REFUND_READY, fresh native CANCELED và không complaint/cancellation |

DELIVERED do operator báo không tự tạo buyerCompleted. Customer phải chủ động xác nhận. Với legacy, trường này độc lập với OrderReceiptConfirmation dùng native fulfillment. Với allocation mới, buyer completion ghi OrderShopReceipt thật và cấp eligibility theo shop đã nhận; không làm COD collection hoặc native isPaid thay đổi. Admin không được xác nhận thay hai bên. Không suy giải ngân từ trạng thái native FULFILLED.

Response: orderId/status/revision/amount/currency/buyerCompleted/sellersCompleted/sellersRequired/source/
bankTransferPerformed/pspHoldVerified/instructions. source=MANUAL_PLATFORM_CUSTODY. amount nullable và
instructions rỗng với seller để không lộ tổng đơn ngoài scope. Customer/operator xem amount; proof UUID chỉ
có trong admin history, owner history trả evidenceReference=null. Không trả native transaction/bank account ID.

## Đồng thời, audit và vận hành

Identity/permission/gates được kiểm cả khi replay. Nonce bind action/order/revision/amount/currency/proof;
replay trả trạng thái hiện tại changed=false, không tạo bút toán trùng hoặc gọi lại native. Mọi thao tác mới
đọc native ngoài locks, xác thực binding/freshness dưới order lock rồi ghi state/audit chung transaction.
Native có thể đổi sau query; local lock không là native compare-and-swap hoặc transaction xuyên ngân hàng.
Không tự retry một khoản chi ngoài hệ thống nếu chưa biết kết quả; operator phải đối chiếu chứng từ trước
khi ghi nhận disposition. Record đơn thuần không chứng minh ngân hàng đã xử lý thành công.

POLICY_ORDER_GOVERNANCE_HELD_TRANSFER_ENABLED mặc định false, khác gate governance.enabled mặc định true.
Cần gate checkout/history, manual operations và module seller orders/shipment để xử lý các bước tương ứng.
Cấp quyền funds và support độc lập; migration không tự cấp quyền. Áp dụng migrations commerce 0014–0016
bằng quy trình devctl, giữ secret/data. Dữ liệu cũ paymentMethod=COD; fee cũ không được backfill thành tiền đã chi.

ORDER_GOVERNANCE_STATE cho thiếu nghĩa vụ/complaint/payment/native state không phù hợp;
ORDER_CONSENT_REQUIRED cho refund chưa đủ đồng ý; CONFLICT cho stale revision/khác amount/nonce;
FEATURE_DISABLED cho gate, AUTH_FORBIDDEN cho tự xử lý/thiếu quyền, ORDER_SHOP_ALLOCATION_REQUIRED khi cần chọn allocation cụ thể. Ledger/audit giữ cùng order, không timeout hoặc cleanup tự giải phóng tiền.

```graphql
mutation RecordHeld($id: ID!, $nonce: UUID!, $proof: UUID!, $amount: Decimal!, $rev: Int!) {
  actOnHeldOrderFunds(orderId: $id, clientReference: $nonce, expectedRevision: $rev,
    action: "RECORD_HELD", amount: $amount, currency: "VND",
    evidenceReference: $proof, operationsConfirmed: true) {
    ok changed funds { status revision buyerCompleted sellersCompleted pspHoldVerified }
    errors { code field message }
  }
}
```

Dùng UUID mới và revision mới cho mỗi action tiếp theo. Khi mất response, giữ UUID và đọc ledger/history
trước retry. Error JSON không bảo đảm đến client nếu mạng đứt. Contract đầy đủ trong bộ tham chiếu GraphQL.


## Phân biệt credit fuzcake

[WALLET_ORDER_PAYMENTS](WALLET_ORDER_PAYMENTS.md) dùng FUZCAKE_WALLET và chuyển credit giữa hai ví hư cấu bằng debit/credit local. Module HELD_TRANSFER này tiếp tục là tiền operator xác minh, custody/disposition và chứng cứ theo hợp đồng riêng; không tạo OrderFunds từ số dư fuzcake, không chuyển nhãn ledger cũ và không dùng ngoại lệ quyền Admin fuzcake để bỏ kiểm người thứ hai trong luồng chuyển khoản này.

[🧭 Điều hướng tài liệu](../../NAVIGATION.md)
