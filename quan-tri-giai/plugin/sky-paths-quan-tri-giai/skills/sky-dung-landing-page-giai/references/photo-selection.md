# Chọn ảnh thật cho landing (sky-dung-landing-page-giai)

Mục tiêu: ảnh **cảm xúc mạnh, đúng ngữ cảnh, THẬT, chưa chỉnh sửa, KHÔNG logo/chữ**. Đây là điểm CEO hay chê nhất — làm kỹ.

## Quy trình
1. **Tìm album ảnh giải** (thư mục Downloads/Drive của giải, Kho Ảnh RJ). Có thể lẫn HEIC/DNG/JPG.
2. **Dựng tờ ảnh thu nhỏ** để XEM (bằng khả năng nhìn ảnh) — không chọn mù:
   ```python
   import glob,os,math
   from PIL import Image, ImageOps, ImageDraw, ImageFont
   import pillow_heif; pillow_heif.register_heif_opener()
   # montage: fit vào ô vuông + nhãn tên file (băng cam), cols=5-6, cell~260-360
   ```
   Đọc bằng Read (ảnh) rồi chọn tay.
3. **Ưu tiên người chụp chủ đích** (ví dụ **Vàng A Tung**): EXIF thường KHÔNG lưu tên tác giả → tách theo **Make/Model** (ví dụ iPhone 15 Pro Max và iPhone 12 Pro). Cụm chụp có chủ đích (nhiều ảnh phong cảnh đẹp/ProRAW) thường là của tác giả. Nếu không chắc, chọn theo chất lượng + hỏi CEO.
4. **LOẠI**: ảnh bộ ảnh đã gắn **logo/chữ** (bnr_/sq_ có dấu chìm), ảnh đã qua **Snapseed/chỉnh sửa** (EXIF Software=Snapseed…), ảnh mờ/nhòe (xuất phát đồng loạt ban đêm), ảnh chụp màn hình/vé/tài liệu.
5. **Chọn ~10–13 ảnh** phủ các vai trò: ẢNH ĐẦU TRANG (biển mây/hùng vĩ), ảnh đầu trang dự phòng, dẫn chuyện (bóng vận động viên lúc bình minh), "dành cho bạn" (chân dung vận động viên), mùa vàng/ruộng, đường trail xanh ban ngày, dãy núi (cung đường), nút kêu gọi (bình minh/đỉnh khát vọng), đời sống/bản, thác nước.
6. Chép vào `Landing page/Anh da chon/`, **đặt tên theo vị trí dùng** (`01_HERO_...`, `05_muavang_...`, `10_CTA_...`). Xuất lưới xem trước → CEO duyệt.

## Lưu ý kỹ thuật
- HEIC: `pillow_heif.register_heif_opener()` + `ImageOps.exif_transpose`.
- DNG ProRAW iPhone: rawpy thường KHÔNG mở được ("Unsupported/not RAW") → không xem được trong môi trường cách ly; báo CEO tự mở nếu muốn dùng.
- Ổ gắn có thể bị đặt lại giữa các lần chạy; nếu cần chắc chắn, đọc THẲNG từ nguồn (Downloads) trong 1 script, đừng phụ thuộc thư mục trung gian tồn tại qua nhiều lượt.
- Ảnh cho web: thu nhỏ ảnh đầu trang ~1600px, phần còn lại ~1000–1100px, JPEG chất lượng 82–84.
