# Xuất PDF hồ sơ tài trợ để IN ẤN (mỗi màn = 1 trang)

> Đây là việc của skill `create-sponsor-proposal` (tạo bản in), KHÔNG phải deploy. Deploy web xem `deploy-git-to-vercel`.

> ⚠️ LỖI ĐÃ GẶP (vụ PAO): Chrome in ra PDF nhúng ảnh kèm phép biến đổi toạ độ (ma trận biến đổi CTM âm) mà **Apple Preview/PDFKit lật NGƯỢC** ảnh (poppler hiển thị đúng, Preview lật) → mở trên Mac thấy ảnh lộn ngược dù tệp "đúng". Vì vậy KHÔNG giao thẳng PDF do Chrome in ra. Phải **chuyển thành PDF ảnh phẳng** — mỗi trang = 1 ảnh, hiển thị GIỐNG NHAU trên mọi trình xem (Preview, Acrobat, máy đối tác, máy in).

Khuôn mẫu đã có `@media print` (@page 1280×900, mỗi màn 1 trang). Quy trình **2 bước, luôn làm đủ**:

## B1 — In HTML → PDF trung gian (lấy layout + phân trang đúng)
1. Chép HTML ra đường dẫn ĐƠN GIẢN (tránh khoảng trắng / ký tự `×` trong tên): ví dụ `/tmp/x_print.html`.
2. Chrome chạy ngầm (qua osascript/cửa sổ lệnh):
```
'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' --headless=new --disable-gpu \
  --no-pdf-header-footer --run-all-compositor-stages-before-draw --virtual-time-budget=30000 \
  --user-data-dir=/tmp/chpdf --print-to-pdf='/tmp/_raw.pdf' 'file://<x_print.html>'
```
Chạy nền + chờ ~30s vì ảnh base64 nặng. `-webkit-print-color-adjust:exact` giữ nền tối khi in.

## B2 — Chuyển từng trang thành ảnh phẳng rồi ghép lại (BẮT BUỘC, khử lỗi lật ảnh)
```
pip install img2pdf --quiet     # nếu chưa có
pdftoppm -jpeg -r 170 -jpegopt quality=88 /tmp/_raw.pdf /tmp/raster
python3 -c "import img2pdf,glob; open('<OUT>.pdf','wb').write(img2pdf.convert(sorted(glob.glob('/tmp/raster*.jpg'))))"
```
- `-r 170` đủ nét in trang trình chiếu; in khổ lớn thì `-r 220` (tệp to hơn). ~23 trang ở 170 điểm ảnh mỗi inch ≈ 7 MB.
- Chép `<OUT>.pdf` vào thư mục giải với tên gửi khách (ví dụ `<Brand> × Race Jungle.pdf`).

## B3 — KIỂM trước khi giao (bắt buộc)
Xuất lại vài trang có ảnh rồi tự XEM ảnh:
```
pdftoppm -f <n> -l <n> -r 40 -png <OUT>.pdf /tmp/chk
```
Kiểm: ảnh **đúng chiều**, nét, đúng nội dung. Nếu ghi đè lên PDF đang mở trong Preview → đổi tên tệp (Preview giữ bản cũ trong bộ nhớ RAM), hoặc dặn Tổng giám đốc bấm Cmd+Q rồi mở lại.

## Trang đoạn phim YouTube (yt:<id>) — tự chèn ảnh dự phòng khi in (v6.1)
Khung iframe YouTube hiện TRẮNG trong PDF. `_vis()` của bộ dựng tự chèn `<img class="ytfallback">` = ảnh `artalbum` (hoặc `hero`), CSS: bản web hiện khung iframe / bản in hiện ảnh. → bộ ảnh cần có khoá **`artalbum`** (ảnh mô phỏng album ảnh) để trang đoạn phim không trắng khi in. Kiểm trang đoạn phim trong PDF ở B3.
