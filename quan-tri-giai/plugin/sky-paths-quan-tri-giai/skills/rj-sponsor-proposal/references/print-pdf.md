# Xuất PDF proposal để IN ẤN (mỗi màn = 1 trang)

> Đây là việc của skill `create-sponsor-proposal` (tạo bản in), KHÔNG phải deploy. Deploy web xem `deploy-git-to-vercel`.

> ⚠️ LỖI ĐÃ GẶP (case PAO): Chrome print-to-PDF nhúng ảnh kèm phép biến đổi toạ độ (CTM âm) mà **Apple Preview/PDFKit lật NGƯỢC** ảnh (poppler render đúng, Preview lật) → mở trên Mac thấy ảnh lộn ngược dù file "đúng". Vì vậy KHÔNG giao thẳng PDF do Chrome in ra. Phải **rasterize thành PDF ảnh phẳng** — mỗi trang = 1 ảnh, render GIỐNG NHAU trên mọi trình xem (Preview, Acrobat, máy đối tác, máy in).

Template đã có `@media print` (@page 1280×900, mỗi section 1 trang). Quy trình **2 bước, luôn làm đủ**:

## B1 — In HTML → PDF trung gian (lấy layout + phân trang đúng)
1. Copy HTML ra path ĐƠN GIẢN (tránh khoảng trắng / ký tự `×` trong tên): vd `/tmp/x_print.html`.
2. Chrome headless (qua osascript/terminal):
```
'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' --headless=new --disable-gpu \
  --no-pdf-header-footer --run-all-compositor-stages-before-draw --virtual-time-budget=30000 \
  --user-data-dir=/tmp/chpdf --print-to-pdf='/tmp/_raw.pdf' 'file://<x_print.html>'
```
Chạy nền + chờ ~30s vì ảnh base64 nặng. `-webkit-print-color-adjust:exact` giữ nền tối khi in.

## B2 — Rasterize từng trang thành ảnh phẳng rồi ghép lại (BẮT BUỘC, khử lỗi lật ảnh)
```
pip install img2pdf --quiet     # nếu chưa có
pdftoppm -jpeg -r 170 -jpegopt quality=88 /tmp/_raw.pdf /tmp/raster
python3 -c "import img2pdf,glob; open('<OUT>.pdf','wb').write(img2pdf.convert(sorted(glob.glob('/tmp/raster*.jpg'))))"
```
- `-r 170` đủ nét in slide; in khổ lớn thì `-r 220` (file to hơn). ~23 trang @170dpi ≈ 7 MB.
- Copy `<OUT>.pdf` vào folder giải với tên gửi khách (vd `<Brand> × Race Jungle.pdf`).

## B3 — VERIFY trước khi giao (bắt buộc)
Render lại vài trang có ảnh rồi XEM bằng vision:
```
pdftoppm -f <n> -l <n> -r 40 -png <OUT>.pdf /tmp/chk
```
Kiểm: ảnh **đúng chiều**, nét, đúng nội dung. Nếu ghi đè lên PDF đang mở trong Preview → đổi tên file (Preview cache bản cũ trong RAM), hoặc dặn CEO Cmd+Q rồi mở lại.

## Trang clip YouTube (yt:<id>) — auto fallback khi in (v6.1)
iframe YouTube render TRẮNG trong PDF. `_vis()` của builder tự chèn `<img class="ytfallback">` = ảnh `artalbum` (hoặc `hero`), CSS: web hiện iframe / bản in hiện ảnh. → assets cần có key **`artalbum`** (mockup album ảnh) để trang clip không trắng khi in. Kiểm trang clip trong PDF ở B3.
