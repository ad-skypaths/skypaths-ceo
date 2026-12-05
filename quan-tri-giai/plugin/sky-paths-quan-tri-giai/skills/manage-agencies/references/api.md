# API spec — Quản trị Đại lý Race Jungle

BASE = `https://admin.racejungle.com/api/v1` · PUBLIC = `https://runner.racejungle.com`. Mọi API cần `Authorization: Bearer <token>` (trừ login).

## 1. Auth
- `POST /auth/email/login` `{email,password}` → `{token, refreshToken, tokenExpires(epoch ms), user}`.
- `POST /auth/refresh` header `Authorization: Bearer <refreshToken>` → `{token, refreshToken, tokenExpires}` (ghi đè cả 2, refreshToken xoay vòng).
- Vòng đời: `if now>=tokenExpires-60s: refresh()`; request 401 → refresh → retry; refresh 401 → login lại.

## 2. Đại lý (agencies) — role Admin
- **Tạo:** `POST /agencies` `{name, description?, contactEmail?, contactPhone?}` → 201 object Agency (kèm `code` tự sinh, vd `AG8F3K2QZ`). `contactEmail` phải đúng định dạng email nếu có; bỏ trống thì ĐỪNG gửi field (không gửi chuỗi rỗng).
- **Danh sách:** `GET /agencies?page=1&limit=10` + `filters={"search":"..."}` (JSON-encode), `sort=[{"orderBy":"createdAt","order":"DESC"}]` → `{data[],total,hasNextPage}`. Field: `id,name,code,affiliateCode,description,contactEmail,contactPhone,status,createdAt,updatedAt,hasLoginAccount,loginAccounts[]`.
- **Chi tiết:** `GET /agencies/<id>` → Agency + `bankName,bankAccountNumber,bankAccountName,bankBranch,bankQrImageUrl`.
- **Sửa:** `PATCH /agencies/<id>` (mọi field optional): `name, description, affiliateCode, contactEmail, contactPhone, bankName, bankAccountNumber, bankAccountName, bankBranch, bankQrImageUrl`. 409 nếu `affiliateCode` trùng; gửi `""` để xoá affiliateCode. **contactEmail/contactPhone: gửi `null` để XOÁ, KHÔNG gửi chuỗi rỗng** (contactEmail rỗng → 400). ✅ Backend đã hỗ trợ ghi contactEmail/contactPhone (xác nhận 14/08/2026).
- **Xoá:** `DELETE /agencies/<id>` → 204. ⚠️ CASCADE xoá mã giảm giá + dữ liệu liên quan, KHÔNG undo.

## 3. Mã giảm giá (agency discounts)
- **Tạo:** `POST /agencies/discounts` body: `agencyId`✅, `discountType`✅(`fixed_amount`|`percentage`), `value`✅, `code`(trống=tự sinh,HOA,3-50 ký tự), `raceIds`[](nhiều giải; trống=mọi giải), `variantIds`[](chỉ khi raceIds đúng 1 giải), `usageLimit`, `minOrderAmount`, `buyerIds`[], `startsAt`/`endsAt`(ISO), `note`(≤500). → 201 `{id,haravanDiscountId,code,raceIds,status:"active",...}`. Lỗi: 400 mã trùng / 400 "chọn cự ly phải đúng 1 giải" / 400 "giải chưa đồng bộ Haravan" / 404 race / 403.
- **Xem mã của 1 đại lý:** `GET /agencies/discounts?agencyId=<uuid>&page=1&limit=20`.

## 4. Link đăng ký (web public, KHÔNG phải JSON)
`<PUBLIC>/registration-runner/<agencyCode>/race/<raceId>` — `agencyCode` = field `code`; `raceId` từ `GET /races` (ưu tiên `status:"OPEN"`). Mã giảm nhập ở checkout Haravan, KHÔNG bỏ vào URL.
- **Rút gọn:** `POST /short-links {targetPath:"/registration-runner/.../race/..."}` → `{code}`; link = `<PUBLIC>/s/<code>` (idempotent).

## 5. (Tuỳ chọn) VĐV đã đăng ký — role User cũng gọi được
`GET /registrations?raceId=<raceId>&page=1&limit=50` (+ `status`, `search`, `distance`, `agencyId`).
