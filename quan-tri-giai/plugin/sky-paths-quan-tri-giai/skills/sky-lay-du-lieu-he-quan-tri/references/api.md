# API máy chủ Race Jungle — đặc tả (kiểm 24/07/2026, chạy được không cần mở trình duyệt)

Gốc: `https://admin.racejungle.com`, tiền tố `/api/v1`. **Chạy trên MÁY THẬT** (máy chủ đám mây bị máy trung gian chặn 403).

## 1. Đăng nhập
`POST /api/v1/auth/email/login`  `Content-Type: application/json`
```json
{ "email": "{{SKY_SEC:EMAIL_QUAN_TRI_RJ}}", "password": "{{SKY_SEC:MAT_KHAU_QUAN_TRI_RJ}}" }
```
→ 200: `{ "token": "<JWT>", "refreshToken": "<JWT>", "tokenExpires": <epoch ms>, "user": {...} }`
Lưu cả `token`, `refreshToken`, `tokenExpires`. `tokenExpires` = mốc hết hạn token truy cập (epoch, tính bằng mili giây) → làm mới sớm ~60 giây.

## 2. Gọi API bảo vệ
Phần đầu yêu cầu `Authorization: Bearer <token>`.
- **Giải:** `GET /api/v1/races?page=1&limit=50` → `{data,total,hasNextPage}`; trường `id`(UUID), `code`(mã chuẩn RJ: FSP2026, UTCB2026…), `name`, `status`(OPEN/CLOSED), `startDate`, `endDate`, `basePrice`, `capacity`.
- **Đăng ký:** `GET /api/v1/registrations?raceId=<UUID>&page=1&limit=100` → `{data,total,hasNextPage}`.
  - Tham số tuỳ chọn: `search` (tên/email/CCCD/số điện thoại), `distance`, `status` (CONFIRMED/DRAFT/CANCELLED), `agencyId`, `orderSearch`.
  - Lấy hết: tăng `page` tới `hasNextPage=false`.
  - Trường: `runnerName, runnerCccd, runnerGender(MALE/FEMALE), runnerDob(YYYY-MM-DD), runnerPhone, runnerAddress, runnerNationality, runnerBloodType, distance, email, sosName, sosPhone, healthStatus, club, nameOnBib, status, createdAt` + đối tượng `runner{name,email,phone,cccd,dob,gender,...}` (bản ghi cũ để trống trường ở cấp ngoài → dữ liệu trong `runner`).
  - **Số bib không có** ở đường dẫn API này (`/api/v1/bibs?raceId=` hiện total=0).
  - Trường liên quan đơn hàng trên bản ghi đăng ký: `orderId`(nối sang đơn hàng), `agencyId`, `codeValue` (= **mã VÉ/nhập** dạng `UTCB2642K-IMPORT_CODE-…`, KHÔNG phải mã khuyến mại), `price`, `quotedPrice`, `transferCode`, `hasTransfer`.

## 2b. Đơn hàng (NGUỒN ĐƠN + khuyến mại) — kiểm 25/07/2026
`GET /api/v1/orders/<orderId>` (Bearer) → đối tượng 1 đơn. `GET /api/v1/orders?page&limit=100` → danh sách **TOÀN CỤC** (⚠️ **bỏ qua `raceId`** — trả mọi đơn mọi giải); tải hết rồi ánh xạ theo `id` (phủ 100% orderId của giải đã kiểm).
- Trường: `source, agency{id,name,code}, agencyId, channel, discountAmount, paymentMethod, externalOrderNumber, referenceId, landingSite, landingSiteRef, note, phase, phaseId, quotedAmount, totalAmount, paidAt, status, buyer, user, registrationDetails[], runners[]`.
- **`source` = NGUỒN ĐƠN HÀNG.** Tập giá trị: `embed` (nhúng web), `agency`/`agency-buyer`/`agency-manual` (đại lý), `haravan`, `migration` (nhập hệ cũ), `import-unreg`, `transfer`, `distance-change`.
- **Mã khuyến mại (chuỗi):** KHÔNG có trường nào chứa. Chỉ `discountAmount` (số, mọi đơn mẫu = null, kể cả Haravan). Các đường dẫn API `/discounts /discount-codes /promotions /vouchers /coupons` đều **404**. ⇒ mã khuyến mại áp **ở Haravan** (nhận biết `paymentMethod=haravan:<id>` + `externalOrderNumber=#RJ…NR`); muốn chuỗi mã phải nối với Haravan.
- `get_race_data.py --with-order` gắn: `order_source, order_agency, order_agency_id, order_channel, order_payment_method, order_external_no, order_reference_id, order_discount_amount, order_landing_site, order_status`.

## 2c. Đại lý + mã giảm giá đại lý (quyền quản trị — kiểm 25/07/2026)
> 403 = tài khoản không phải quản trị → KHÔNG thử lại.
- **Đại lý:** `GET /api/v1/agencies?page&limit=10` (+ `filters={"search":"…"}` mã hoá JSON, `sort=[{"orderBy":"createdAt","order":"DESC"}]`) → `{data,total,hasNextPage}`. Trường: `id, name, code(AG…), affiliateCode, contactEmail, contactPhone, status, hasLoginAccount, loginAccounts[], commissionOverridePct, contractStartAt, contractEndAt, bank*`. (31 đại lý, 25/07.)
- **Mã của 1 đại lý:** `GET /api/v1/agencies/discounts?agencyId=<uuid>&page&limit` → danh sách `{code, discountType(fixed_amount/percentage), value, usageLimit, timesUsed, raceIds, races[], haravanDiscountId, startsAt, endsAt, minOrderAmount, buyerIds, variantIds, phaseId, status, note, agency{}}`. Ví dụ HOÀ RJ: CARERJ-UTCB26 (15%, timesUsed 8), CARERJ-FSPTC26 (150.000 đồng).
- **Tạo mã:** `POST /api/v1/agencies/discounts` (tạo Haravan trước → lưu cơ sở dữ liệu). Thân yêu cầu: `agencyId`✅, `discountType`✅(fixed_amount|percentage), `value`✅, `code`(trống=tự sinh, HOA), `raceIds`[], `usageLimit`, `minOrderAmount`, `variantIds`[](chỉ khi raceIds đúng 1 giải), `buyerIds`[], `startsAt`, `endsAt`, `phaseId`, `note`. → 201 `{id, code, haravanDiscountId, status:"active", …}`. **HÀNH ĐỘNG GHI — cần xác nhận (script: cờ --yes).**
  - 400 "Mã đã tồn tại" | 400 "Chọn cự ly thì phải chọn đúng 1 giải" | 400 "Giải chưa đồng bộ Haravan" | 404 "Race not found" | 403 (không phải quản trị).

## 3. Làm mới khi 401
`POST /api/v1/auth/refresh`  phần đầu yêu cầu `Authorization: Bearer <refreshToken>` (DÙNG refreshToken, KHÔNG dùng token truy cập).
→ 200: `{ token, refreshToken, tokenExpires }` MỚI → **ghi đè cả 2 token** (refreshToken xoay vòng; bản cũ dùng lại bị từ chối).
- làm mới cũng 401 → đăng nhập lại từ bước 1 (không thử lại vô hạn).

## Mã giả
```
login()
loop:
  if now >= tokenExpires - 60s: refresh()
  call API with token
  if 401: refresh() (refresh 401 -> login()); retry
```

## Bảo mật
- Không in token/refreshToken đầy đủ (chỉ vài ký tự đầu khi dò lỗi). `refreshToken` hạn nhiều năm → nhạy cảm như mật khẩu.
- Mật khẩu KHÔNG lưu trong tệp chia sẻ/bộ nhớ. Bản 1.1.10: khoá lấy qua `sky-luat-lam-viec/scripts/sky_khoa.py`: biến môi trường `RJ_ADMIN_EMAIL` / `RJ_ADMIN_PASSWORD` → Keychain máy Mac → tệp `{{SKY_SEC_DIR}}/rj_admin_crm_secret.json` `{ "email": "...", "password": "..." }` → tệp cũ `references/secret.local.json` (vẫn đọc để máy đang chạy không gãy).
