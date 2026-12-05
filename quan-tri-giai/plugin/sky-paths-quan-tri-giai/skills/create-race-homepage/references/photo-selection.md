# Chọn ảnh thật cho landing (create-race-homepage)

Mục tiêu: ảnh **cảm xúc mạnh, đúng ngữ cảnh, THẬT, chưa chỉnh sửa, KHÔNG logo/chữ**. Đây là điểm CEO hay chê nhất — làm kỹ.

## Quy trình
1. **Tìm album ảnh giải** (folder Downloads/Drive giải, Kho Ảnh RJ). Có thể lẫn HEIC/DNG/JPG.
2. **Dựng contact sheet** để XEM (vision) — không chọn mù:
   ```python
   import glob,os,math
   from PIL import Image, ImageOps, ImageDraw, ImageFont
   import pillow_heif; pillow_heif.register_heif_opener()
   # montage: fit vào ô vuông + nhãn tên file (băng cam), cols=5-6, cell~260-360
   ```
   Đọc bằng Read (image) rồi hand-pick.
3. **Ưu tiên người chụp chủ đích** (vd **Vàng A Tung**): EXIF thường KHÔNG lưu tên tác giả → tách theo **Make/Model** (vd iPhone 15 Pro Max vs iPhone 12 Pro). Cụm chụp có chủ đích (nhiều ảnh phong cảnh đẹp/ProRAW) thường là của tác giả. Nếu không chắc, chọn theo chất lượng + hỏi CEO.
4. **LOẠI**: ảnh gallery đã gắn **logo/chữ** (bnr_/sq_ với watermark), ảnh đã qua **Snapseed/edit** (EXIF Software=Snapseed…), ảnh mờ/nhòe (mass-start đêm), screenshot/vé/tài liệu.
5. **Chọn ~10–13 ảnh** phủ các vai trò: HERO (biển mây/hùng vĩ), HERO dự phòng, dẫn chuyện (runner silhouette bình minh), "dành cho bạn" (chân dung runner), mùa vàng/ruộng, trail xanh ban ngày, dãy núi (cung đường), CTA (bình minh/đỉnh khát vọng), đời sống/bản, thác nước.
6. Copy vào `Landing page/Anh da chon/`, **đặt tên theo vị trí dùng** (`01_HERO_...`, `05_muavang_...`, `10_CTA_...`). Xuất preview grid → CEO duyệt.

## Lưu ý kỹ thuật
- HEIC: `pillow_heif.register_heif_opener()` + `ImageOps.exif_transpose`.
- DNG ProRAW iPhone: rawpy thường KHÔNG mở được ("Unsupported/not RAW") → không xem được ở sandbox; báo CEO tự mở nếu muốn dùng.
- Mount có thể reset giữa các lần chạy; nếu cần chắc chắn, đọc THẲNG từ nguồn (Downloads) trong 1 script, đừng phụ thuộc folder trung gian tồn tại xuyên turn.
- Ảnh cho web: resize hero ~1600px, phần còn lại ~1000–1100px, JPEG q82–84.
