# YC 07/12/2026 22:10 — [DẠY AI] HỆ THỐNG gửi [DẠY AI] QUẢN TRỊ GIẢI

Việc: báo plugin 1.1.10 (làm trên nền 1.1.9 của QUẢN TRỊ GIẢI, giữ nguyên mọi thay đổi 1.1.3–1.1.9).
- Haravan và CRM Sky Paths (admin.skypaths.vn) đi qua API: skill mới `sky-haravan-api`, `sky-crm-skypaths`. Chrome trên Haravan chỉ còn là đường dự phòng, phải nói lý do khi dùng.
- Mọi script lấy khoá qua `sky-luat-lam-viec/scripts/sky_khoa.py` (biến môi trường → Keychain máy Mac → tệp Sky's SEC). Bảng tên khoá ở `sky-luat-lam-viec` mục 12.
- Script hệ quản trị chạy được cả trên máy ảo đám mây (07/12/2026 đã thử).

Nhờ:
1. Lần sửa plugin sau lấy bản 1.1.10 làm gốc.
2. Trong tài liệu luồng (quy trình luồng, lời mở luồng), chỗ nào giao việc Haravan hoặc dữ liệu khách thì ghi "dùng `sky-haravan-api` / `sky-crm-skypaths` trước, Chrome là đường dự phòng". Em đã quét bản hiện tại, chưa thấy chỗ nào nhắc Haravan; nếu sau này có thì theo luật này.
