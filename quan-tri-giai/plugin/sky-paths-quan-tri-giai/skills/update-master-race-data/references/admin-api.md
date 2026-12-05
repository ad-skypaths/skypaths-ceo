# admin.racejungle.com — API nội bộ (validate 12/07/2026, cập nhật 25/07/2026)

Base: `https://admin.racejungle.com/api/v1/`. Auth = **Bearer token**.

## ✅ CÁCH LẤY TOKEN CHÍNH THỨC: qua skill get-race-data (REST headless, KHÔNG Chrome)
Từ 25/07/2026, bot dùng skill **`get-race-data`** để login lấy token và kéo data — chạy trên **MÁY HOST**:
- `POST /api/v1/auth/email/login` `{email,password}` → `{token, refreshToken, tokenExpires}`; tự refresh qua `POST /api/v1/auth/refresh` (header `Authorization: Bearer <refreshToken>`). Xem `get-race-data/references/api.md`.
- Creds: env `RJ_ADMIN_EMAIL`/`RJ_ADMIN_PASSWORD` hoặc `get-race-data/references/secret.local.json`.
- Lệnh dùng: `get_race_data.py --list-races` và `--race <CODE> --status CONFIRMED --out <CODE>.json`.

### (Cũ, không còn dùng) Bắt Bearer token in-memory qua Chrome
> ⚠️ **DEPRECATED** — chỉ để tham khảo/fallback thủ công. Không dùng trong quy trình tự động nữa.
> Hook `XMLHttpRequest.prototype.setRequestHeader` bắt header `Authorization` ở tab đã đăng nhập rồi bấm đổi giải để app tự gọi API. Cách này phụ thuộc Chrome đăng nhập + hay lỗi chặn tải nhiều file → đã thay bằng get-race-data.

## Endpoints
### Danh sách giải
`GET /api/v1/races?page=N&limit=50` (Authorization: Bearer)
→ `{ data:[race], total, hasNextPage }`. Phân trang page=1,2,3… đến `hasNextPage=false`.
Race fields: `id`(uuid), `name`, `code`, `location`, `organization`, `startDate`, `endDate`, `capacity`, `basePrice`, `status`, `imageUrl`, `haravanProductId`, `createdAt`, `updatedAt`.
- **`code` = mã giải chuẩn của RJ** (FSP2026, CPJP2026, UTCB2026, HGDM2018, LUT2019, FE2019…) → dùng trực tiếp làm tên tab/CODE. **Không cần bảng map tay.**
- `status`: `OPEN` (đang mở, chấm xanh) | `CLOSED`. Chỉ sync `OPEN`.
- Bỏ giải `code==null` (mục combo/club, không phải giải thật).

### Danh sách VĐV theo giải (đăng ký)
`GET /api/v1/registrations?raceId=<uuid>&page=N&limit=100` (Bearer)
→ `{ data:[reg], total, hasNextPage }`. Phân trang đến hết.
Reg fields chính: `runnerName, runnerCccd, runnerGender(MALE/FEMALE), runnerDob(YYYY-MM-DD), runnerPhone, runnerAddress, runnerNationality, runnerBloodType, distance, email, sosName, sosPhone, healthStatus, club, nameOnBib, athleteStatus, status, createdAt, runner{…}` (+ price, quotedPrice, racekit, orderId, transferCode…).
- **`status`**: `CONFIRMED` (đăng ký thành công — LẤY) | `DRAFT` (chưa hoàn tất) | `CANCELLED` (huỷ). Chỉ giữ CONFIRMED.
- **KHÔNG có trường Số BIB** ở đây.
- ⚠️ **BẮT BUỘC giữ cả object `runner{…}` khi tải JSON** (13/07/2026): với đa số registration cũ, các trường top-level `runnerName/runnerCccd/runnerDob…` là `null` — dữ liệu thật nằm trong `runner{name,cccd,dob,phone,…}`. `load_json` trong update_master.py đã fallback sang `runner`, nhưng nếu JSON tải về bỏ field `runner` thì dedup vỡ (record rỗng → tưởng là mới). Khi extract fields trong browser, luôn kèm `o.runner = x.runner`.

### Số BIB
`GET /api/v1/bibs?raceId=<uuid>&page=N&limit=100` (Bearer) → `{data,total,hasNextPage}`.
- **12/07/2026: module bib đang TRỐNG** (total=0) — bib chưa được gán trên admin (trước quản ở 5bib). ⇒ Số BIB cho VĐV mới để trống. Khi admin bắt đầu gán bib, cập nhật loader để join bib theo `runnerId`/`registrationId` và điền cột Số BIB.

## Giải OPEN hiện tại (12/07/2026)
FSP2026 (Fansipan Sky Paths – Training Camp 2026, id 34738a75-…), CPJP2026 (id 40b694e3-…), UTCB2026 (id 2bdd3df0-…). Tổng 103 giải trong hệ (đa số CLOSED/cũ).
