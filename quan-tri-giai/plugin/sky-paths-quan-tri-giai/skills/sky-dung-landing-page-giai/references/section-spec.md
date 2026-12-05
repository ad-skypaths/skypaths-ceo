# Cấu trúc & thiết kế landing (sky-dung-landing-page-giai)

## Thương hiệu
- Phông chữ: **Be Vietnam Pro** (Google Fonts) — hỗ trợ dấu tiếng Việt; dự phòng phông hệ thống.
- Màu: cam `#E0611C` (nút kêu gọi/nhấn), xanh rừng `#2E7D32`, kem `#FCEFE3` (nền dịu xen kẽ), mực `#161616`.
- Logo giải: bản trắng đặt trên ảnh đầu trang tối; kiểm tương phản (logo trắng dễ chìm — thêm bóng đổ).

## Thứ tự khối (đã kiểm chứng, hướng chuyển đổi)
1. **Thanh ưu đãi trên cùng** (dính): mã giảm + hạn (ví dụ "Nhập FAN100 — đến hết 14/7").
2. **Đầu trang dính**: logo/tên + nút Đăng ký (đổi nền khi cuộn).
3. **Ảnh đầu trang** tràn màn hình: ảnh biển mây/hùng vĩ + lớp phủ tối; dòng dẫn + H1 (tên+khẩu hiệu) + dòng phụ + nhãn nhỏ (ngày/địa điểm/cự ly/suất) + 2 nút kêu gọi + dòng ưu đãi.
4. **Dải số** (nền tối): 4 con số (đỉnh/cự ly/số ngày/suất).
5. **Dẫn chuyện + video**: đoạn kể cảm xúc + nhúng YouTube (kênh RJ). Ảnh bên cạnh hoặc làm nền.
6. **Trải nghiệm & phần thưởng**: 6 thẻ biểu tượng (Elite hướng dẫn · cúp/huy chương · Chứng chỉ · Săn mây/mùa vàng · Ẩm thực đích · Quà nhà tài trợ cho vé sớm).
7. **"Dành cho bạn nếu…"**: 4 ý + ảnh chân dung vận động viên.
8. **Bộ ảnh**: 6–7 ảnh (1 dọc lớn + ô vuông).
9. **Lịch trình**: bảng theo ngày/mốc.
10. **Cung đường**: nền ảnh núi + 4 số liệu (cự ly/độ cao leo/độ cao xuống/đỉnh) + nút tải GPX.
11. **Vé bao gồm / không bao gồm**: 2 cột ✓/✕.
12. **Đơn vị tổ chức**: 3 khối (chủ trì / tổ chức / phối hợp).
13. **Câu hỏi thường gặp**: 5 câu (details/summary).
14. **Nút kêu gọi cuối**: nền ảnh khát vọng + giá (gạch giá gốc nếu có ưu đãi) + mã + nút mua + chú thích in nghiêng.
15. **Chân trang**: logo + đường dẫn (racejungle.com · trang Facebook · email) + khẩu hiệu.
16. **Nút kêu gọi dính trên điện thoại**: giá + nút Đăng ký.

## Ô thay thế trong khuôn mẫu
Ảnh: `@@HERO@@ @@HERO2@@ @@STORY@@ @@FORYOU@@ @@MUAVANGR@@ @@RUONG@@ @@TRAIL@@ @@NUI@@ @@CTA@@ @@DOISONG@@ @@CONG@@ @@THAC@@ @@LOGO@@`.
Đường dẫn: `@@BUY@@` (sản phẩm Haravan) · `@@GPX@@` · `@@FB@@` · `@@YT@@` (mã số video).
Câu chữ riêng của giải (tên giải, ngày, cự ly, giá, mã, tổ chức, câu hỏi thường gặp, lịch trình…) hiện là VÍ DỤ FSP trong khuôn mẫu — sửa qua CONFIG.REPLACE của build_landing.py hoặc sửa trực tiếp.

## Quy tắc nội dung
- Giá **công khai** đúng; KHÔNG lộ giá đại lý/nhóm.
- Mã ưu đãi & hạn: chỉ ghi khi CEO xác nhận con số.
- Nút mua trỏ sản phẩm Haravan thật; GPX là đường dẫn Drive công khai.
- Ảnh "lên thử" → ghi chú CEO sẽ chỉnh; đừng khẳng định bản cuối.
