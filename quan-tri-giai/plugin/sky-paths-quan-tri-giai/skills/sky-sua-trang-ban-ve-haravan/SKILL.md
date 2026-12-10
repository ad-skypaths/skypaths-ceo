---
name: "sky-sua-trang-ban-ve-haravan"
description: "Sửa nội dung trang bán vé của một giải trên cửa hàng Haravan (mô tả sản phẩm: ngày đua, lịch trình, cự ly, độ cao leo, giờ COT, giờ xuất phát, điều kiện tham gia, quy định). Dùng khi chủ giải nói \"update lại Haravan\", \"sửa trang bán vé\", \"cập nhật thông tin trên skypaths.vn\". Không đổi giá, biến thể, mã giảm giá."
---

# Sửa trang bán vé trên Haravan (bản 1, 07/12/2026)

Đọc `sky-luat-lam-viec` trước. Trang bán vé là trang CÔNG KHAI: chỉ sửa khi chủ giải yêu cầu, và chỉ sửa phần được yêu cầu.

## 1. Tìm đúng cửa hàng và sản phẩm
- Mỗi giải bán ở một cửa hàng riêng. UTHG2027 bán trên **skypaths.vn** (cửa hàng quản trị `sky-paths.myharavan.com`), KHÔNG còn bán trên racejungle.com (chủ giải chốt 07/12/2026). Không chắc thì hỏi.
- Liệt kê sản phẩm: `https://<tên miền>/collections/all`. Đọc dữ liệu công khai: `https://<tên miền>/products/<handle>.js` (có `id`, `variants`, `description`).

## 2. Lưu bản gốc trước khi sửa
- Lưu `description` hiện tại thành tệp `.html` tên `<GIAI> - Mo ta san pham Haravan <ten mien> ban goc_<ngay>_v0.html` vào thư mục Old của việc này, cả trên máy và thư mục dự án.

## 3. Sửa nội dung
- Sửa bằng script trên bản gốc: mỗi chỗ thay phải khớp đúng một lần (`assert`), giữ nguyên định dạng HTML, viết cả tiếng Việt và tiếng Anh nếu trang có hai thứ tiếng.
- Số liệu lấy từ bảng cự ly bản mới nhất. Đối chiếu tự động từng số với bảng trước khi đưa lên.
- Lưu bản mới `..._v1.html`.

## 4. Đưa lên Haravan
- **Có mã khoá API Haravan** trong biến bí mật của môi trường: dùng API.
- **Không có mã khoá** (07/12/2026 chưa có; đừng mở tệp khoá mà chủ giải cấm mở): sửa trên trang quản trị trong Chrome của chủ giải (đã đăng nhập sẵn).
  1. Chuyển HTML mới vào Chrome theo đường trang tính riêng tư + `postMessage` (xem `sky-zalo` mục 10B). Nút bấm mở `https://<cửa hàng>.myharavan.com/admin/products/<id>`.
  2. Trong thẻ quản trị: `CKEDITOR.instances.editor1.setData(html)`, rồi kiểm `getData()` có các chuỗi mới.
  3. Bấm nút **"Cập nhật"** góc trên bên phải. Thanh trên cùng hết dòng "Chưa lưu thay đổi" là đã lưu.
  - Lưu ý: gọi `/admin/products/<id>.json` bằng phiên đăng nhập trả về lỗi 401. Trang quản trị đọc dữ liệu qua `/admin/call/com_api/products/v2/<id>` (trường `descriptions`), chỉ dùng để đọc.

## 5. Kiểm tra và báo cáo
- Đọc lại `/products/<handle>.js` và trang công khai. Kiểm từng chuỗi mới đã có, chuỗi cũ đã mất, giá các biến thể không đổi.
- Đóng mọi thẻ đã mở.
- Báo chủ giải: đường dẫn trang, danh sách những gì đã đổi, đường dẫn bản gốc và bản mới.
