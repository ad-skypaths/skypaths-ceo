# Đặc tả API — Quản trị Đại lý Race Jungle

BASE = `https://admin.racejungle.com/api/v1` · PUBLIC = `https://runner.racejungle.com`. Mọi API cần `Authorization: Bearer <token>` (trừ đăng nhập).

## 1. Xác thực
- `POST /auth/email/login` `{email,password}` → `{token, refreshToken, tokenExpires(epoch ms), user}`.
- `POST /auth/refresh` kèm tiêu đề `Authorization: Bearer <refreshToken>` → `{token, refreshToken, tokenExpires}` (ghi đè cả 2, refreshToken xoay vòng).
- Vòng đời: `if now>=tokenExpires-60s: refresh()`; yêu cầu bị 401 → làm mới → thử lại; làm mới bị 401 → đăng nhập lại.

## 2. Đại lý (agencies) — quyền Admin
- **Tạo:** `POST /agencies` `{name, description?, contactEmail?, contactPhone?}` → 201 đối tượng Agency (kèm `code` tự sinh, ví dụ `AG8F3K2QZ`). `contactEmail` phải đúng định dạng email nếu có; bỏ trống thì ĐỪNG gửi trường đó (không gửi chuỗi rỗng).
- **Danh sách:** `GET /agencies?page=1&limit=10` + `filters={"search":"..."}` (mã hoá JSON), `sort=[{"orderBy":"createdAt","order":"DESC"}]` → `{data[],total,hasNextPage}`. Các trường: `id,name,code,affiliateCode,description,contactEmail,contactPhone,status,createdAt,updatedAt,hasLoginAccount,loginAccounts[]`.
- **Chi tiết:** `GET /agencies/<id>` → Agency + `bankName,bankAccountNumber,bankAccountName,bankBranch,bankQrImageUrl`.
- **Sửa:** `PATCH /agencies/<id>` (mọi trường đều không bắt buộc): `name, description, affiliateCode, contactEmail, contactPhone, bankName, bankAccountNumber, bankAccountName, bankBranch, bankQrImageUrl`. 409 nếu `affiliateCode` trùng; gửi `""` để xoá affiliateCode. **contactEmail/contactPhone: gửi `null` để XOÁ, KHÔNG gửi chuỗi rỗng** (contactEmail rỗng → 400). ✅ Phía máy chủ đã hỗ trợ ghi contactEmail/contactPhone (xác nhận 14/08/2026).
- **Xoá:** `DELETE /agencies/<id>` → 204. ⚠️ XOÁ DÂY CHUYỀN mã giảm giá + dữ liệu liên quan, KHÔNG hoàn tác được.

## 3. Mã giảm giá của đại lý (agency discounts)
- **Tạo:** `POST /agencies/discounts` thân yêu cầu: `agencyId`✅, `discountType`✅(`fixed_amount`|`percentage`), `value`✅, `code`(trống=tự sinh, chữ HOA, 3-50 ký tự), `raceIds`[](nhiều giải; trống=mọi giải), `variantIds`[](chỉ khi raceIds đúng 1 giải), `usageLimit`, `minOrderAmount`, `buyerIds`[], `startsAt`/`endsAt`(ISO), `note`(≤500). → 201 `{id,haravanDiscountId,code,raceIds,status:"active",...}`. Lỗi: 400 mã trùng / 400 "chọn cự ly phải đúng 1 giải" / 400 "giải chưa đồng bộ Haravan" / 404 không thấy giải / 403.
- **Xem mã của 1 đại lý:** `GET /agencies/discounts?agencyId=<uuid>&page=1&limit=20`.

## 4. Đường dẫn đăng ký (trang web công khai, KHÔNG phải JSON)
`<PUBLIC>/registration-runner/<agencyCode>/race/<raceId>` — `agencyCode` = trường `code`; `raceId` từ `GET /races` (ưu tiên `status:"OPEN"`). Mã giảm giá nhập ở bước thanh toán Haravan, KHÔNG bỏ vào đường dẫn.
- **Rút gọn:** `POST /short-links {targetPath:"/registration-runner/.../race/..."}` → `{code}`; đường dẫn = `<PUBLIC>/s/<code>` (gọi lại cho cùng kết quả).

## 5. (Tuỳ chọn) Vận động viên đã đăng ký — quyền User cũng gọi được
`GET /registrations?raceId=<raceId>&page=1&limit=50` (+ `status`, `search`, `distance`, `agencyId`).
