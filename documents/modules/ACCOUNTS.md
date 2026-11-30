[🧭 Điều hướng](../../NAVIGATION.md)

# 👤 Accounts

## Contract và quyền truy cập

Endpoint: `POST /graphql/`. Chỉ `me` và các field khai báo rõ trong schema được trả về; password/hash, cờ staff/superuser và token Saleor không xuất hiện. Các thao tác cập nhật dùng identity trong session, không nhận user ID từ client.

| Thuộc tính User | Kiểu | Mức | Quy tắc |
|---|---|---|---|
| id | ID | def | Django sinh, không sửa qua API |
| username | String | req | Unique không phân biệt hoa/thường; giới hạn/preset từ policy |
| displayName | String | req | Giới hạn từ policy; có thể cập nhật |
| email | String/null | opt | Chuẩn hóa lowercase, unique khi có |
| phoneNumber | String/null | opt | E.164, unique khi có; cần ít nhất email hoặc phone |
| password | String đầu vào | req | Chỉ lưu hash; validator Django và policy |
| role | String | def | CUSTOMER khi đăng ký; không nhận từ client |
| emailVerified, phoneVerified | Boolean | def | false; độc lập với việc có email/phone |
| firstName, lastName | String | opt | Mặc định rỗng, tối đa 150 ký tự |
| bio | String | opt | Mặc định rỗng; PROFILE_TEXT_MAX_LENGTH |
| locale | String | opt | Mặc định rỗng, tối đa 20 ký tự |
| dateJoined, updatedAt | DateTime | def | UTC-aware, server quản lý |
| termsAcceptedAt, privacyAcceptedAt | DateTime nội bộ | def | Thời điểm đồng ý khi đăng ký; bản mới có RegistrationAcceptance giữ đúng phiên bản; không suy version từ timestamps cũ |
| saleorUserId | String/null nội bộ | opt | Tham chiếu riêng; không đồng nhất ID fuzzy-pancake và Saleor |

## Danh tính fuzcake account

Fuzcake account là danh tính đăng ký bằng email trong profile fuzcake; Customer/Seller/Admin vẫn là quyền trong nền tảng. Email được yêu cầu khi fuzcake bật; bootstrap giữ quy tắc liên hệ đang cấu hình. publicConfig.accountLabel và registration.emailRequired cho client mô tả đúng bước đăng ký; các trường này không cấp quyền hoặc kết nối SSO. [PLATFORM_ACCOUNT_IDENTITY](PLATFORM_ACCOUNT_IDENTITY.md) giải thích ranh giới với dịch vụ tài khoản dùng chung có thể bổ sung, không tự ghép bằng email.

## Đăng ký và đăng nhập

`register(username, displayName, password, acceptTerms, acceptPrivacy, legalPublicationId, email?, phoneNumber?)` kiểm tra ngân sách request theo IP, consent, policy, field và ràng buộc unique rồi tạo CUSTOMER trong transaction. Hai giá trị consent phải là true. `legalPublicationId` là UUID của bộ Terms/Privacy mà người dùng vừa đọc; backend khóa registry và ghi User cùng biên nhận nguyên văn trong một transaction. Bộ đã thay đổi thì trả CONFLICT để đọc và chọn lại, không tự gán bản mới. Không có bộ hiện hành thì chặn đăng ký. Đăng ký không tự đăng nhập, không tự xác thực liên hệ. Xem [LEGAL_POLICIES](LEGAL_POLICIES.md) cho công bố nội dung, nâng cấp client và đọc biên nhận riêng.

`login(identifier, password, rememberMe=false)` nhận email, E.164 phone hoặc username. Email được nhận diện bằng `@`, phone bằng dấu `+`; chuỗi còn lại là username. Mật khẩu được kiểm tra bằng Django, tài khoản inactive bị từ chối bằng cùng lỗi với thông tin sai. Có ngân sách theo identifier và IP. Đăng nhập đổi session key; thời hạn tuyệt đối lấy từ POLICY_AUTH_SESSION_SECONDS hoặc POLICY_AUTH_REMEMBERED_SESSION_SECONDS. Các request tiếp theo không kéo dài thời hạn này.

Session dùng Django database backend và cookie HttpOnly, SameSite=Lax. `SESSION_COOKIE_SECURE=true` cho HTTPS; localhost HTTP dùng false. Đây là contract cookie session, không trả access/refresh JWT. Client gửi cookie cùng request. `logout` flush session phía server và cookie; gọi lại vẫn an toàn. `me` trả null nếu chưa đăng nhập, `loginMethods` cần session và liệt kê phương thức password theo contact có sẵn.

## Đăng nhập Google và Facebook (backend)

Backend hỗ trợ OAuth Authorization Code tại `POST /auth/social/google/start/` và `POST /auth/social/facebook/start/`; callback được đăng ký tương ứng tại `/auth/social/<provider>/callback/`. Start cần cookie session và CSRF như các POST khác, trả `authorizationUrl` để client điều hướng trình duyệt. Callback dùng state do Authlib quản lý, có hạn 10 phút, rồi tạo Django session; access token của provider không được trả cho client hoặc lưu lại.

Start có thể nhận JSON `acceptTerms`, `acceptPrivacy`, `legalPublicationId` khi người dùng đang ở bước tạo tài khoản. Nếu provider identity đã liên kết thì consent không bắt buộc cho đăng nhập. Nếu identity mới mà không có consent hiện hành, backend không tạo user và chuyển về `/?social_auth=signup_required`; frontend cần đưa người dùng qua form đăng ký/đồng ý rồi khởi động OAuth lại. Khi có đủ consent, callback tạo `CUSTOMER`, username nội bộ ngẫu nhiên, mật khẩu unusable và `RegistrationAcceptance` cùng transaction. Subject của provider là định danh; email trùng không tự liên kết với account đã có. Tự liên kết provider vào tài khoản hiện hữu chưa được hỗ trợ; trước mắt cần dùng phương thức đăng nhập đã đăng ký.

Google email chỉ được đánh dấu verified khi ID token hợp lệ có `email_verified=true`. Facebook Graph API trả email profile nhưng không có claim `email_verified`; trường `verified` của Meta là trạng thái xác minh tài khoản, không phải xác nhận mailbox. Vì vậy Facebook email khởi tạo ở trạng thái chưa xác minh. Nếu policy `email_verification_required=true`, backend gửi mã nội bộ và callback trả `/?social_auth=email_verification_required`; client xác nhận qua mutation `confirmSocialEmailVerification(token)` rồi người dùng đăng nhập social lại. Khi policy không bắt buộc, Facebook vẫn có thể tạo account và session nhưng email giữ trạng thái chưa xác minh. Phone-required hoặc phone-verification-required sẽ chặn đăng ký social vì provider không cung cấp số điện thoại đã xác minh.

`publicConfig.socialLogin { google, facebook }` chỉ trả true khi feature flag bật và đủ credentials/callback hợp lệ; không trả bất kỳ secret nào. `loginMethods` trả thêm `GOOGLE`/`FACEBOOK` khi account đã liên kết. OAuth được bật độc lập bằng `POLICY_FEATURES_GOOGLE_LOGIN` và `POLICY_FEATURES_FACEBOOK_LOGIN`; mỗi provider cần `*_OAUTH_CLIENT_ID`, `*_OAUTH_CLIENT_SECRET` và callback URI khớp tuyệt đối cấu hình tại Google/Meta. Giữ feature flag tắt đến khi credentials và callback HTTPS (hoặc loopback HTTP local) đã cấu hình. `confirmSocialEmailVerification(token)` là mutation công khai chỉ chấp nhận mã hợp lệ thuộc account đã có social identity; mã dùng một lần, có hạn như proof email hiện hành, không tạo session tự động.

```graphql
mutation Register($publication: UUID!) {
  register(username: "collector", displayName: "Card Collector",
    email: "collector@example.com", password: "Example-Strong-Password#2026",
    acceptTerms: true, acceptPrivacy: true, legalPublicationId: $publication) {
    ok user { id username role emailVerified } errors { code field message }
    warnings { code severity message }
  }
}
```

```graphql
mutation Login($password: String!) {
  login(identifier: "collector@example.com", password: $password, rememberMe: true) {
    ok user { id displayName } errors { code field message }
  }
}
```

## Hồ sơ và mật khẩu

`updateProfile(displayName?, firstName?, lastName?, bio?, locale?)`: field bị bỏ qua giữ nguyên; explicit null bị từ chối; chuỗi rỗng xóa field opt. Không nhận email, phone, role, trạng thái xác thực hoặc quyền admin. Khóa user row để tránh cập nhật đồng thời ghi đè các field khác.

`changePassword(currentPassword, newPassword, expectedAccountId?)` yêu cầu session, kiểm tra mật khẩu cũ và toàn bộ Django validators, lưu hash mới. Session của người gọi được đổi key và giữ đăng nhập; session khác bị từ chối khi kiểm tra auth hash ở request tiếp theo. Mã reset chưa dùng được vô hiệu trong cùng transaction. Frontend mới gửi expectedAccountId đã đọc để chặn nhầm tài khoản khi session đổi ở tab khác; đây chỉ là đối chiếu, không chọn owner.

## Xác thực email và khôi phục mật khẩu

Hai lệnh bổ sung `requestSignInEmailVerification(identifier,password)` và `confirmSignInEmailVerification(identifier,password,token)` cho xác minh trước đăng nhập khi nền tảng yêu cầu email đã xác minh. Phải có mật khẩu hiện tại và mã gửi tới email đã lưu; không cấp session, role, xác minh điện thoại hoặc consent. Hợp đồng, giao diện và SMTP tại [ACCOUNT_ACCESS](ACCOUNT_ACCESS.md).

`requestEmailVerification` cần session và email. Server khóa user, vô hiệu proof cũ cùng purpose, sinh token ngẫu nhiên, lưu SHA-256 digest và gửi SMTP. API không trả token. Mailpit cho phép đọc email trong development. `verifyEmail(token)` chỉ cho chính chủ dùng proof chưa hết hạn, đúng email snapshot và chưa dùng; cập nhật emailVerified và consumedAt trong cùng transaction. Không thay đổi phoneVerified.

`requestPasswordRecovery(email)` kiểm định dạng/tối đa 254 ký tự và trả cùng payload chấp nhận cho email có/không tồn tại. Lỗi gửi mail được ghi bằng log chung và không tiết lộ account existence. `resetPassword(token, newPassword)` không cần session; kiểm tra proof purpose RESET_PASSWORD, thời hạn, email snapshot, active/local/profile guard và password policy; đổi mật khẩu, vô hiệu tất cả proof reset còn lại và đăng xuất browser gọi. Session cũ bị vô hiệu bằng auth hash. Token đã dùng không tái sử dụng được. Không gửi token về response hoặc ghi plaintext vào database/log. Recovery không gửi mã cho Persona khi profile tắt, local-only Admin ngoài môi trường được phép hoặc account bị chặn, nhưng vẫn trả kết quả chung. Email tiếng Anh có tên nền tảng, hành động, hạn và mã tại dòng Confirmation code; không dùng mã kỹ thuật purpose làm nội dung cho khách hàng.

| ContactToken | Kiểu | Mức | Ý nghĩa |
|---|---|---|---|
| user | FK | req | Chủ proof |
| digest | String(64) | def | Unique SHA-256, không phải plaintext |
| purpose | String | req | VERIFY_EMAIL hoặc RESET_PASSWORD |
| contact | Email | def | Snapshot email lúc phát hành |
| expiresAt, createdAt | DateTime | def | Server quản lý |
| consumedAt | DateTime/null | opt | Null nghĩa là chưa dùng |

SMTP được gửi trong transaction để rollback proof khi gửi thất bại. Database và SMTP không có distributed transaction: email có thể tới nhưng transaction không commit; proof khi đó sẽ bị từ chối. Người dùng có thể yêu cầu proof khác sau cửa sổ rate limit. Không coi phản hồi recovery chấp nhận là bảo đảm email đã được gửi.

## Cấu hình và lỗi

Manifest: `backend/config/modules/accounts.toml`, `auth.toml`; giá trị trong `.env`. Các giới hạn req/opt ở bảng là invariant API/schema; không thể hạ điều kiện consent hoặc cấp role qua policy client. RateBucket lưu SHA-256 key, count và resetsAt; ngân sách được chia sẻ giữa các process qua database. Job vận hành có thể dọn bucket hết hạn, proof cũ và Django expired sessions theo chính sách giữ dữ liệu.

`publicConfig.usernameGuidance` trả mô tả tiếng Anh về ký tự username theo preset đang bật; client dùng cùng min/max và yêu cầu liên hệ. Giao diện đăng ký mới không thay đổi policy xác minh.

Lỗi chính: VALIDATION_REQUIRED, VALIDATION_INVALID, CONFLICT, AUTH_REQUIRED, AUTH_INVALID_CREDENTIALS, AUTH_FORBIDDEN, TOKEN_INVALID, RATE_LIMITED, PROVIDER_UNAVAILABLE. Xem [quy ước lỗi](../ERRORS.md). Không retry mutation thay đổi trạng thái tự động sau mất kết nối; đọc lại `me` hoặc xin proof khác.

## Browser login và local-only administrators

Form `/activity/login/` dùng username/password, Django AuthenticationForm/session/CSRF, cùng rate budget theo IP/username và quy tắc xác thực liên hệ. Session dùng thời hạn cố định của policy auth. Không chấp nhận password dài hơn giới hạn account. Login GraphQL vẫn hỗ trợ email/phone/username và Remember Me.

`User.is_local_admin` là Boolean nội bộ, mặc định false, không nhận hoặc trả qua API tài khoản. Khi true, backend từ chối login và khôi phục session ngoài local DEBUG mode hoặc khi có tunnel. Đây là cờ môi trường bổ sung, không thay thế role/quyền Django. Xem [LOCAL_DEVELOPMENT](../LOCAL_DEVELOPMENT.md).


## Địa chỉ mặc định trong giao diện

Sổ địa chỉ hiển thị nhãn Default address và cho phép Set as default qua saveAddress(id, input:{isDefault:true}). Form địa chỉ mới có checkbox chọn mặc định. Địa chỉ đầu tiên được tạo qua service tự trở thành mặc định; transaction khóa user và unique constraint giữ tối đa một default cho mỗi tài khoản. Không nhận user ID từ client, không sửa địa chỉ tài khoản khác.

Migration accounts.0010_default_address chọn địa chỉ có ID nhỏ nhất cho các sổ địa chỉ đã có dữ liệu nhưng chưa có default; giữ nguyên default đã chọn và toàn bộ thông tin địa chỉ. Không tạo thông tin địa chỉ giả cho tài khoản thật. Nếu xóa địa chỉ mặc định bằng API deleteAddress, người dùng chọn lại default trong sổ địa chỉ; checkout không đoán từ một địa chỉ bất kỳ.

[🧭 Điều hướng](../../NAVIGATION.md)
