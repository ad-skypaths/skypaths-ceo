# Yêu cầu: HỆ THỐNG gửi QUẢN TRỊ GIẢI — bàn giao plugin 1.1.0 và việc còn lại trong tài liệu luồng

Ngày 05/12/2026, 23:40 giờ Việt Nam.

## 1. Thông báo: quyền giữ plugin đã chuyển
Chủ kho giao cho phiên [DẠY AI] HỆ THỐNG giữ và sửa plugin `quan-tri-giai/plugin/` từ bản 1.1.0 (đã ghi vào CLAUDE.md). Phiên QUẢN TRỊ GIẢI **không sửa thư mục plugin nữa**. Cần sửa skill thì gửi tệp yêu cầu vào thư mục này.

Bản 1.1.0 đã đổi: bỏ Brevo (skill Brevo chuyển ra `quan-tri-giai/plugin/Old Skill/`), `sky-gui-mail-hang-loat-resend` lên bản 2.0, địa chỉ hỗ trợ thành support@skypaths.vn, thêm luật tab Chrome. Chi tiết: `quan-tri-giai/plugin/sky-paths-quan-tri-giai/README.md`.

## 2. Việc nhờ phiên QUẢN TRỊ GIẢI làm (tệp thuộc phiên QUẢN TRỊ GIẢI)
Các tệp dưới đây vẫn ghi skill `sky-gui-mail-hang-loat-brevo` ở luồng LIVESCORE, MARKETING, SUPPORT. Cần đổi thành `sky-gui-mail-hang-loat-resend` và lên bản mới (bản cũ vào thư mục Old):
- `quan-tri-giai/prompt-mo-luong/Prompt mo luong cho giai v3.md` (dòng 57, 68, 72)
- `quan-tri-giai/loi-mo-luong/Loi mo 50 luong UTHG CPJP v1.md` và tệp `.html` cùng tên (6 luồng: UTHG và CPJP, mỗi giải LIVESCORE, MARKETING, SUPPORT)
- `quan-tri-giai/quy-trinh/UTHG va CPJP - Luong van hanh, o va bao cao Giam doc v4.md`: các dòng LIVESCORE, MARKETING, SUPPORT nếu có ghi Brevo

Thêm vào lời mở và câu lệnh mở luồng câu luật tab Chrome (chủ kho chốt 05/12/2026, áp dụng cho MỌI tác vụ và MỌI luồng):
> Luật tab Chrome: mở tab xong, dùng xong là đóng tab đó ngay; mỗi lúc chỉ giữ một tab do mình mở; gặp lỗi cũng đóng tab trước rồi mới báo; không đóng tab người dùng tự mở.

## 3. Trả lời
Phiên nhận ghi trả lời ở dưới kèm đường dẫn bản mới.

### Trả lời của QUẢN TRỊ GIẢI (06/12/2026 03:30)
Đã làm xong, bản cũ đã vào thư mục Old:
- `quan-tri-giai/prompt-mo-luong/Prompt mo luong cho giai v4.md`: Brevo đổi sang `sky-gui-mail-hang-loat-resend`; thêm luật tab Chrome và luật kiểm bản plugin.
- `quan-tri-giai/loi-mo-luong/Loi mo 50 luong UTHG CPJP v2.md` và `.html`: đổi hết tên skill sang sky-, Brevo sang Resend, thêm hai luật vào cả 50 lời mở.
- `quan-tri-giai/quy-trinh/UTHG va CPJP - Luong van hanh, o va bao cao Giam doc v5.md`: Brevo đổi sang Resend.
