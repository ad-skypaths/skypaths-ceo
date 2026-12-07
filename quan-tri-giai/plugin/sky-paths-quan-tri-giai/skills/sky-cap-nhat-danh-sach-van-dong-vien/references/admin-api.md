# admin.racejungle.com — API nội bộ (kiểm 12/07/2026, cập nhật 25/07/2026)

Gốc: `https://admin.racejungle.com/api/v1/`. Xác thực = **Bearer token**.

## ✅ CÁCH LẤY TOKEN CHÍNH THỨC: qua skill sky-lay-du-lieu-he-quan-tri (gọi API trực tiếp, không giao diện, KHÔNG Chrome)
Từ 25/07/2026, agent dùng skill **`sky-lay-du-lieu-he-quan-tri`** để đăng nhập lấy token và kéo dữ liệu — chạy trên **MÁY CHÍNH** (máy thật của người dùng):
- `POST /api/v1/auth/email/login` `{email,password}` → `{token, refreshToken, tokenExpires}`; tự làm mới qua `POST /api/v1/auth/refresh` (dòng tiêu đề `Authorization: Bearer <refreshToken>`). Xem `sky-lay-du-lieu-he-quan-tri/references/api.md`.
- Thông tin đăng nhập: biến môi trường lấy qua `sky-luat-lam-viec/scripts/sky_khoa.py` (biến môi trường → Keychain → `{{SKY_SEC_DIR}}/rj_admin_crm_secret.json`), bản 1.1.10.
- Lệnh dùng: `get_race_data.py --list-races` và `--race <CODE> --status CONFIRMED --out <CODE>.json`.

### (Cũ, không còn dùng) Bắt Bearer token trong bộ nhớ trình duyệt qua Chrome
> ⚠️ **ĐÃ BỎ** — chỉ để tham khảo/làm tay khi dự phòng. Không dùng trong quy trình tự động nữa.
> Chèn móc vào `XMLHttpRequest.prototype.setRequestHeader` để bắt dòng tiêu đề `Authorization` ở tab đã đăng nhập, rồi bấm đổi giải để ứng dụng tự gọi API. Cách này phụ thuộc Chrome đăng nhập + hay lỗi chặn tải nhiều tệp → đã thay bằng sky-lay-du-lieu-he-quan-tri.

## Đường dẫn API
### Danh sách giải
`GET /api/v1/races?page=N&limit=50` (Authorization: Bearer)
→ `{ data:[race], total, hasNextPage }`. Lật trang page=1,2,3… đến `hasNextPage=false`.
Các trường của giải: `id`(uuid), `name`, `code`, `location`, `organization`, `startDate`, `endDate`, `capacity`, `basePrice`, `status`, `imageUrl`, `haravanProductId`, `createdAt`, `updatedAt`.
- **`code` = mã giải chuẩn của RJ** (FSP2026, CPJP2026, UTCB2026, HGDM2018, LUT2019, FE2019…) → dùng trực tiếp làm tên trang tính/CODE. **Không cần bảng ghép tay.**
- `status`: `OPEN` (đang mở, chấm xanh) | `CLOSED`. Chỉ đồng bộ `OPEN`.
- Bỏ giải `code==null` (mục combo/câu lạc bộ, không phải giải thật).

### Danh sách vận động viên theo giải (bản đăng ký)
`GET /api/v1/registrations?raceId=<uuid>&page=N&limit=100` (Bearer)
→ `{ data:[reg], total, hasNextPage }`. Lật trang đến hết.
Các trường chính của bản đăng ký: `runnerName, runnerCccd, runnerGender(MALE/FEMALE), runnerDob(YYYY-MM-DD), runnerPhone, runnerAddress, runnerNationality, runnerBloodType, distance, email, sosName, sosPhone, healthStatus, club, nameOnBib, athleteStatus, status, createdAt, runner{…}` (+ price, quotedPrice, racekit, orderId, transferCode…).
- **`status`**: `CONFIRMED` (đăng ký thành công — LẤY) | `DRAFT` (chưa hoàn tất) | `CANCELLED` (huỷ). Chỉ giữ CONFIRMED.
- **KHÔNG có trường Số BIB** ở đây.
- ⚠️ **BẮT BUỘC giữ cả đối tượng `runner{…}` khi tải JSON** (13/07/2026): với đa số bản đăng ký cũ, các trường cấp ngoài cùng `runnerName/runnerCccd/runnerDob…` là `null` — dữ liệu thật nằm trong `runner{name,cccd,dob,phone,…}`. `load_json` trong update_master.py đã có đường dự phòng sang `runner`, nhưng nếu JSON tải về bỏ trường `runner` thì việc khử trùng vỡ (bản ghi rỗng → tưởng là mới). Khi trích trường trong trình duyệt, luôn kèm `o.runner = x.runner`.

### Số BIB
`GET /api/v1/bibs?raceId=<uuid>&page=N&limit=100` (Bearer) → `{data,total,hasNextPage}`.
- **12/07/2026: mô-đun bib đang TRỐNG** (total=0) — bib chưa được gán trên trang quản trị (trước đây quản ở 5bib). ⇒ Số BIB cho vận động viên mới để trống. Khi trang quản trị bắt đầu gán bib, cập nhật phần nạp dữ liệu để ghép bib theo `runnerId`/`registrationId` và điền cột Số BIB.

## Giải OPEN hiện tại (12/07/2026)
FSP2026 (Fansipan Sky Paths – Training Camp 2026, id 34738a75-…), CPJP2026 (id 40b694e3-…), UTCB2026 (id 2bdd3df0-…). Tổng 103 giải trong hệ thống (đa số CLOSED/cũ).
