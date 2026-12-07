---
name: sky-crm-skypaths
description: Đọc CRM Sky Paths (admin.skypaths.vn) bằng API, không qua Chrome — danh sách giải, vận động viên đăng ký, đơn, đại lý, giá đợt. Dùng khi nghe "CRM", "CRM Sky Paths", "admin.skypaths.vn", "dữ liệu Sky Paths", hoặc khi hỏi số liệu khách của các giải mang tên Sky Paths.
---

# sky-crm-skypaths — CRM Sky Paths qua API (bản 1.0, 07/12/2026)

## Hệ này là gì
- CRM Sky Paths: trang quản trị `https://admin.skypaths.vn`, máy chủ API `https://admin.skypaths.vn/api/v1` (cũng trả lời ở `https://api.skypaths.vn/api/v1`).
- **Cùng nền với hệ quản trị Race Jungle** (admin.racejungle.com): cùng cách đăng nhập `POST /api/v1/auth/email/login`, cùng đường `/races`, `/registrations`, `/orders`, `/agencies`. Vì vậy mọi đường API và bẫy ghi trong `sky-lay-du-lieu-he-quan-tri` (mục Đường dẫn API ĐỌC, Bẫy tra cứu, Múi giờ) dùng được cho hệ này.
- Hai hệ là **hai cơ sở dữ liệu riêng**: giải nào nằm hệ nào thì đọc hệ đó; báo cáo gộp phải ghi rõ số từ hệ nào.

## Khoá
- Script tự tìm theo thứ tự: biến `SP_ADMIN_EMAIL` / `SP_ADMIN_PASSWORD` → Keychain máy Mac mục `skypaths-crm-email` và `skypaths-crm` (lưu bằng `luu-key.sh`) → tệp `{{SKY_SEC_DIR}}/sp_admin_crm_secret.json` dạng `{"email": "...", "password": "..."}`.
- Kiểm có khoá chưa: `python3 ../sky-luat-lam-viec/scripts/sky_khoa.py kiem`.
- Thiếu khoá: dừng, báo chủ giải. Không in token, mật khẩu.

## Lệnh (chỉ đọc)
Script `scripts/crm_skypaths.py`:
- `kiem`: đăng nhập thử, đếm giải.
- `giai`: danh sách giải (id, mã, tên, trạng thái).
- `dang-ky --giai <MÃ GIẢI> [--chi-thanh-cong]`: vận động viên đăng ký; "đã đăng ký" chỉ tính trạng thái CONFIRMED.
- `goi /api/v1/<đường>`: đọc tự do.

## Việc ghi
Giá đợt, mã giảm giá, đại lý: dùng script của `sky-quan-tri-dai-ly` và `sky-tao-ma-giam-gia` với biến `RJ_ADMIN_BASE=https://admin.skypaths.vn` (riêng `agency_admin.py` dùng `RJ_API_BASE=https://admin.skypaths.vn/api/v1`) và khoá của hệ Sky Paths. Mỗi lần ghi phải có bản xem trước và chủ giải duyệt.

## Chạy ở đâu
Máy Mac hoặc máy ảo đám mây (07/12/2026 đã thử: máy chủ trả lời từ đám mây). Lệnh `kiem` chưa chạy với tài khoản thật; lần đầu có khoá phải chạy và báo kết quả.
