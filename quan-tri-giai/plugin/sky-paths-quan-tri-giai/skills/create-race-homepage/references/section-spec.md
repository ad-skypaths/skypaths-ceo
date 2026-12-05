# Cấu trúc & thiết kế landing (create-race-homepage)

## Thương hiệu
- Font: **Be Vietnam Pro** (Google Fonts) — hỗ trợ dấu tiếng Việt; fallback system.
- Màu: cam `#E0611C` (CTA/nhấn), xanh rừng `#2E7D32`, kem `#FCEFE3` (nền dịu xen kẽ), mực `#161616`.
- Logo giải: bản trắng đặt trên hero tối; kiểm tương phản (logo trắng dễ chìm — thêm drop-shadow).

## Thứ tự khối (đã kiểm chứng, hướng chuyển đổi)
1. **Top bar ưu đãi** (sticky): mã giảm + hạn (vd "Nhập FAN100 — đến hết 14/7").
2. **Header dính**: logo/tên + nút Đăng ký (đổi nền khi cuộn).
3. **Hero** full-viewport: ảnh biển mây/hùng vĩ + overlay tối; kicker + H1 (tên+tagline) + sub + chips (ngày/địa điểm/cự ly/suất) + 2 CTA + dòng ưu đãi.
4. **Dải số** (nền tối): 4 con số (đỉnh/cự ly/số ngày/suất).
5. **Dẫn chuyện + video**: đoạn kể cảm xúc + nhúng YouTube (kênh RJ). Ảnh side hoặc nền.
6. **Trải nghiệm & phần thưởng**: 6 thẻ icon (Elite hướng dẫn · Trophy/medal · Chứng chỉ · Săn mây/mùa vàng · Ẩm thực đích · Quà nhà tài trợ cho vé sớm).
7. **"Dành cho bạn nếu…"**: 4 ý + ảnh chân dung runner.
8. **Gallery**: 6–7 ảnh (1 dọc lớn + ô vuông).
9. **Lịch trình**: bảng theo ngày/mốc.
10. **Cung đường**: nền ảnh núi + 4 stat (cự ly/gain/loss/đỉnh) + nút tải GPX.
11. **Vé bao gồm / không bao gồm**: 2 cột ✓/✕.
12. **Đơn vị tổ chức**: 3 khối (chủ trì / tổ chức / phối hợp).
13. **FAQ**: 5 câu (details/summary).
14. **CTA cuối**: nền ảnh khát vọng + giá (gạch giá gốc nếu có ưu đãi) + mã + nút mua + chú thích in nghiêng.
15. **Footer**: logo + link (racejungle.com · fanpage · email) + slogan.
16. **CTA dính mobile**: giá + nút Đăng ký.

## Placeholder trong template
Ảnh: `@@HERO@@ @@HERO2@@ @@STORY@@ @@FORYOU@@ @@MUAVANGR@@ @@RUONG@@ @@TRAIL@@ @@NUI@@ @@CTA@@ @@DOISONG@@ @@CONG@@ @@THAC@@ @@LOGO@@`.
Link: `@@BUY@@` (product Haravan) · `@@GPX@@` · `@@FB@@` · `@@YT@@` (id video).
Copy race-specific (tên giải, ngày, cự ly, giá, mã, tổ chức, FAQ, lịch trình…) hiện là VÍ DỤ FSP trong template — sửa qua CONFIG.REPLACE của build_landing.py hoặc sửa trực tiếp.

## Quy tắc nội dung
- Giá **công khai** đúng; KHÔNG lộ giá đại lý/nhóm.
- Mã ưu đãi & hạn: chỉ ghi khi CEO xác nhận con số.
- Nút mua trỏ product Haravan thật; GPX là link Drive public.
- Ảnh "lên thử" → ghi chú CEO sẽ chỉnh; đừng khẳng định final.
