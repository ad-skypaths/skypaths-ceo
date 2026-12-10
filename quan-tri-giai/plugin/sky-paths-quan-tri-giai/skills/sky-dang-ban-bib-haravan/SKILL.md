---
name: "sky-dang-ban-bib-haravan"
description: "Đăng bán BIB lần đầu cho một giải trên cửa hàng Haravan (skypaths.vn): biến thể cự ly, thuộc tính bán kèm album ảnh sớm, giá theo cự ly, khuyến mại theo giai đoạn, màu nút khớp màu cự ly, tab mô tả Album ảnh. Business Director LUÔN dùng skill này khi mở bán BIB lần đầu hoặc khi chủ giải nói thêm album ảnh vào trang bán vé."
---

# Đăng bán BIB lần đầu trên Haravan (bản 1, 07/12/2026)

Đúc rút từ việc mở bán UTHG2027 trên skypaths.vn (07/12/2026). Đọc `sky-luat-lam-viec` trước. Trang bán vé là trang CÔNG KHAI và nhận tiền thật: sửa đúng phần được yêu cầu, kiểm lại sau mỗi lần lưu.
Phần sửa chữ trong mô tả dùng chung cách làm với `sky-sua-trang-ban-ve-haravan`.

## 0. Hỏi trước nếu thiếu
Cửa hàng và sản phẩm; danh sách cự ly và giá BIB; các giai đoạn khuyến mại và mức giảm; bảng giá album ảnh của công ty; có bán album không; số suất. Không đoán. Câu trả lời đã có thì lưu vào bộ nhớ dự án.

## 1. Luật trình bày (chủ giải chốt 07/12/2026)
- Viết HOA toàn bộ giá trị thuộc tính. Cự ly viết `6KM`, không viết `6km`, `6Km`.
- Giá trị album: `NO ALBUM` (0đ) và `ALBUM <cự ly>`, ví dụ `ALBUM 6KM`. KHÔNG kèm giá trong tên (không `+299K`).
- Mỗi cự ly chỉ đi với album đúng cự ly đó: mỗi cự ly đúng 2 biến thể (NO ALBUM và ALBUM cùng cự ly). Xoá mọi biến thể ghép sai.

## 2. Giá album theo cự ly (bảng giá ảnh công ty)
| Cự ly | Giá album cộng thêm |
|---|---|
| 5 – 7 km | 299.000đ |
| 8 – 12 km | 399.000đ |
| 20 – 25 km | 499.000đ |
| 42 – 60 km | 599.000đ |
| 65 – 75 km | 699.000đ |
| 85 – 125 km | 799.000đ |
| 135 – 185 km | 899.000đ |
| trên 185 km | 1.199.000đ |
Giá biến thể ALBUM = giá BIB + giá album. Khuyến mại (ví dụ Priority 20%, Early Bird 10%, Late 0%) đặt là chương trình tự động áp cho CẢ sản phẩm, nên album tự được giảm cùng mức với BIB; không tạo mã riêng.

## 3. Tạo thuộc tính album (trang quản trị, Chrome của chủ giải)
1. Lưu bản gốc: tải `https://<tên miền>/products/<handle>.js` thành `..._v0.json` vào thư mục Old.
2. "Thêm thuộc tính khác" → "Tạo thuộc tính mới", tên `Album ảnh`; gõ từng giá trị rồi Enter. Haravan tự sinh mọi tổ hợp.
3. Tích ô các biến thể ghép sai (bấm bằng JavaScript `.click()` được) → "Đã chọn N biến thể" → "Xóa biến thể".
4. Cùng menu "Chỉnh giá" để đặt giá biến thể ALBUM.
5. "Cập nhật" góc trên bên phải.
6. Tồn kho: trang biến thể `/admin/products/<id>/variants/<vid>`, biểu tượng bên phải số tồn, cộng số lượng, "Lưu". Số suất album có thể chồng với suất BIB; hỏi chủ giải (UTHG2027: để nguyên, chỉnh tay gần ngày đua).
7. Giữ nguyên mã các biến thể BIB cũ (đơn hàng và hệ quản trị dựa vào mã này).

### Đổi tên giá trị về sau
KHÔNG đổi trong khung sửa thuộc tính ("Chỉnh sửa" ở dòng thuộc tính): Haravan sinh thêm mọi tổ hợp còn thiếu (07/12/2026 sinh 30 biến thể rác giá 800.000đ) và bỏ qua đổi chỉ khác hoa thường. Đổi trên TỪNG trang biến thể (ô "Album ảnh" → "Cập nhật"): giữ mã, nhận cả đổi hoa thường. Sau đó đọc lại `.js`: đủ số biến thể, mã, giá, tồn không đổi.

## 4. Màu nút album khớp màu cự ly
- Màu nút cự ly nằm trong mã giao diện `product.liquid`, khối `{% if product.handle == '<handle>' %}<style>…#variant-swatch-0 …</style>{% endif %}`. Thuộc tính thứ hai là `#variant-swatch-1`; mỗi nút có class theo handle giá trị (`album-6km`, `no-album`).
- Chèn CSS cho `#variant-swatch-1` ngay trước `</style>` của khối đó (chỉ chạy trên trang giải này): sao kiểu nút của `#variant-swatch-0`, rồi `#variant-swatch-1 .album-<x>km label{--c:<màu cự ly>}`; NO ALBUM màu xám `#9E9E9E`; nền vàng thì chữ `#525153`.
- Màu UTHG2027: 6KM #E8447A, 12KM #FF6300, 25KM #FFB800 (chữ #525153), 55KM #D7261E, 75KM #1F6FB2, 100KM #525153.
- Cách sửa: Website → Giao diện → "…" → "Chỉnh sửa code". Trình soạn nằm trong khung khác miền, không chạy được JavaScript vào. Dùng tìm kiếm của trình soạn (cmd+F), đóng hộp tìm bằng nút X rồi mới gõ (nếu không chữ sẽ vào hộp tìm); hoặc cmd+End rồi phím mũi tên.
- TRƯỚC KHI LƯU (chủ giải yêu cầu): sao lưu nguyên tệp gốc. Cách làm được: trong trình soạn cmd+A, cmd+C; ở thẻ quản trị khác tạo ô `textarea` bằng JavaScript, dán, rồi tạo Blob tải về `<GIAI> - product.liquid ban goc_<ngày>_v0.liquid` (tệp vào thư mục Downloads; xin quyền thư mục đó để kiểm và chuyển tệp vào thư mục việc). Ghi riêng đoạn CSS đã chèn và vị trí vào tệp `.txt` để gỡ được.
- Kiểm trước khi bấm "Lưu": dán lại toàn tệp, so độ dài = gốc + đoạn chèn, không có ngoặc tự thêm.
- Kiểm sau: trang công khai, `getComputedStyle` màu từng nút; chụp ảnh.

## 5. Tab mô tả "Album ảnh/Photo album"
- Giao diện tách mô tả bằng `####`; phần sau `####` mỗi `<h3>` thành một tab.
- Chèn `<h3><span style="font-size:13px">Album ảnh/Photo album</span></h3>` ngay sau tab Giá vé, trước tab kế tiếp; dùng `CKEDITOR.instances.editor1.getData()` rồi `setData()` (chỉ thay chỗ khớp đúng 1 lần), rồi "Cập nhật". Nếu thanh trên không hiện "Chưa lưu thay đổi" thì tải lại trang và setData lại.
- Nội dung (Việt trước, Anh sau, chữ 13px như các tab khác):
  - Ảnh ở <nơi tổ chức> là album đẹp bậc nhất, kỳ vĩ khó tả (nêu cảnh thật của tuyến).
  - Mua album sớm cùng BIB được giảm đúng mức giảm của BIB từng giai đoạn; mua sau giá cao hơn.
  - Người mua trước được nhiếp ảnh gia ưu tiên chụp nhiều và sớm.
  - Cách mua: chọn cự ly, chọn ALBUM đúng cự ly; NO ALBUM nếu chỉ mua BIB.
  - Bảng giá album theo giai đoạn, nút cự ly đúng màu; số làm tròn đến đồng (kiểm không có số lẻ kiểu `239.200.00000000003đ`).
- Không để logo công ty ở đầu mô tả (chủ giải bỏ 07/12/2026); logo trong tab Đơn vị tổ chức giữ nguyên.

## 6. Kiểm và báo
- Đọc lại `.js`: số biến thể, mã, giá, tên giá trị; trang công khai: các tab, màu nút. Chụp ảnh phần chọn biến thể và tab Album.
- Lưu bản sau sửa `..._v<số>.json` và ảnh chụp vào thư mục việc (máy + thư mục dự án); đóng mọi thẻ Chrome.
- Báo chủ giải: đường dẫn trang, những gì đã đổi, nơi để bản gốc. Gửi Zalo (nhóm kỹ thuật, nhóm lãnh đạo) chỉ khi chủ giải bảo, theo `sky-zalo`.
