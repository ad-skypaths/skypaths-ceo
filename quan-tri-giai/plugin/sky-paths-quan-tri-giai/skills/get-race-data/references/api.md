# API Race Jungle backend — spec (validate 24/07/2026, chạy OK headless)

Base: `https://admin.racejungle.com`, prefix `/api/v1`. **Chạy trên MÁY HOST** (sandbox bị proxy chặn 403).

## 1. Đăng nhập
`POST /api/v1/auth/email/login`  `Content-Type: application/json`
```json
{ "email": "{{SKY_SEC:EMAIL_QUAN_TRI_RJ}}", "password": "{{SKY_SEC:MAT_KHAU_QUAN_TRI_RJ}}" }
```
→ 200: `{ "token": "<JWT>", "refreshToken": "<JWT>", "tokenExpires": <epoch ms>, "user": {...} }`
Lưu cả `token`, `refreshToken`, `tokenExpires`. `tokenExpires` = mốc hết hạn access token (epoch millisecond) → refresh sớm ~60s.

## 2. Gọi API bảo vệ
Header `Authorization: Bearer <token>`.
- **Giải:** `GET /api/v1/races?page=1&limit=50` → `{data,total,hasNextPage}`; field `id`(UUID), `code`(mã chuẩn RJ: FSP2026, UTCB2026…), `name`, `status`(OPEN/CLOSED), `startDate`, `endDate`, `basePrice`, `capacity`.
- **Đăng ký:** `GET /api/v1/registrations?raceId=<UUID>&page=1&limit=100` → `{data,total,hasNextPage}`.
  - Params tuỳ chọn: `search` (tên/email/CCCD/SĐT), `distance`, `status` (CONFIRMED/DRAFT/CANCELLED), `agencyId`, `orderSearch`.
  - Lấy hết: tăng `page` tới `hasNextPage=false`.
  - Field: `runnerName, runnerCccd, runnerGender(MALE/FEMALE), runnerDob(YYYY-MM-DD), runnerPhone, runnerAddress, runnerNationality, runnerBloodType, distance, email, sosName, sosPhone, healthStatus, club, nameOnBib, status, createdAt` + object `runner{name,email,phone,cccd,dob,gender,...}` (record cũ field top-level null → dữ liệu trong `runner`).
  - **Số BIB không có** ở endpoint này (`/api/v1/bibs?raceId=` hiện total=0).
  - Field liên quan đơn hàng trên registration: `orderId`(join sang order), `agencyId`, `codeValue` (= **mã VÉ/import** dạng `UTCB2642K-IMPORT_CODE-…`, KHÔNG phải mã khuyến mại), `price`, `quotedPrice`, `transferCode`, `hasTransfer`.

## 2b. Đơn hàng (NGUỒN ĐƠN + khuyến mại) — validate 25/07/2026
`GET /api/v1/orders/<orderId>` (Bearer) → object 1 đơn. `GET /api/v1/orders?page&limit=100` → danh sách **TOÀN CỤC** (⚠️ **bỏ qua `raceId`** — trả mọi đơn mọi giải); tải hết rồi map theo `id` (phủ 100% orderId của giải đã kiểm).
- Field: `source, agency{id,name,code}, agencyId, channel, discountAmount, paymentMethod, externalOrderNumber, referenceId, landingSite, landingSiteRef, note, phase, phaseId, quotedAmount, totalAmount, paidAt, status, buyer, user, registrationDetails[], runners[]`.
- **`source` = NGUỒN ĐƠN HÀNG.** Tập giá trị: `embed` (nhúng web), `agency`/`agency-buyer`/`agency-manual` (đại lý), `haravan`, `migration` (nhập hệ cũ), `import-unreg`, `transfer`, `distance-change`.
- **Mã khuyến mại (chuỗi):** KHÔNG có field nào chứa. Chỉ `discountAmount` (số, mọi đơn mẫu = null, kể cả Haravan). Endpoint `/discounts /discount-codes /promotions /vouchers /coupons` đều **404**. ⇒ mã KM áp **ở Haravan** (nhận biết `paymentMethod=haravan:<id>` + `externalOrderNumber=#RJ…NR`); muốn chuỗi mã phải join Haravan.
- `get_race_data.py --with-order` gắn: `order_source, order_agency, order_agency_id, order_channel, order_payment_method, order_external_no, order_reference_id, order_discount_amount, order_landing_site, order_status`.

## 2c. Đại lý + mã giảm giá đại lý (role Admin — validate 25/07/2026)
> 403 = tài khoản không phải Admin → KHÔNG retry.
- **Đại lý:** `GET /api/v1/agencies?page&limit=10` (+ `filters={"search":"…"}` JSON-encode, `sort=[{"orderBy":"createdAt","order":"DESC"}]`) → `{data,total,hasNextPage}`. Field: `id, name, code(AG…), affiliateCode, contactEmail, contactPhone, status, hasLoginAccount, loginAccounts[], commissionOverridePct, contractStartAt, contractEndAt, bank*`. (31 đại lý, 25/07.)
- **Mã của 1 đại lý:** `GET /api/v1/agencies/discounts?agencyId=<uuid>&page&limit` → list `{code, discountType(fixed_amount/percentage), value, usageLimit, timesUsed, raceIds, races[], haravanDiscountId, startsAt, endsAt, minOrderAmount, buyerIds, variantIds, phaseId, status, note, agency{}}`. Vd HOÀ RJ: CARERJ-UTCB26 (15%, timesUsed 8), CARERJ-FSPTC26 (150k).
- **Tạo mã:** `POST /api/v1/agencies/discounts` (tạo Haravan trước → lưu DB). Body: `agencyId`✅, `discountType`✅(fixed_amount|percentage), `value`✅, `code`(trống=tự sinh, HOA), `raceIds`[], `usageLimit`, `minOrderAmount`, `variantIds`[](chỉ khi raceIds đúng 1 giải), `buyerIds`[], `startsAt`, `endsAt`, `phaseId`, `note`. → 201 `{id, code, haravanDiscountId, status:"active", …}`. **HÀNH ĐỘNG GHI — cần xác nhận (script: cờ --yes).**
  - 400 "Mã đã tồn tại" | 400 "Chọn cự ly thì phải chọn đúng 1 giải" | 400 "Giải chưa đồng bộ Haravan" | 404 "Race not found" | 403 (không Admin).

## 3. Refresh khi 401
`POST /api/v1/auth/refresh`  header `Authorization: Bearer <refreshToken>` (DÙNG refreshToken, KHÔNG access token).
→ 200: `{ token, refreshToken, tokenExpires }` MỚI → **ghi đè cả 2 token** (refreshToken xoay vòng; bản cũ dùng lại bị từ chối).
- refresh cũng 401 → login lại từ bước 1 (không retry vô hạn).

## Pseudocode
```
login()
loop:
  if now >= tokenExpires - 60s: refresh()
  call API with token
  if 401: refresh() (refresh 401 -> login()); retry
```

## Bảo mật
- Không in token/refreshToken đầy đủ (chỉ vài ký tự đầu khi debug). `refreshToken` hạn nhiều năm → nhạy cảm như mật khẩu.
- Mật khẩu KHÔNG lưu trong file chia sẻ/memory. Script đọc từ env `RJ_ADMIN_EMAIL`/`RJ_ADMIN_PASSWORD` hoặc `references/secret.local.json` (không đóng gói vào .skill).
