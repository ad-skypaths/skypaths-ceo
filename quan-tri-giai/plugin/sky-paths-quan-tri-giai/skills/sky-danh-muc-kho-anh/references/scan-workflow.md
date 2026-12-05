# RJ PHOTO INDEX — QUY TRÌNH QUÉT (chạy tiếp được)

Chạy khi: tác vụ hẹn giờ 6 tháng/lần, HOẶC người dùng gọi tay ("index kho ảnh", "quét ảnh mới"). Công cụ đọc ảnh: **dùng công cụ nhìn ảnh tốt nhất hiện có** (Read ảnh trực tiếp = khả năng nhìn ảnh của mô hình; nếu có công cụ nhìn ảnh chuyên biệt tốt hơn thì ưu tiên).

## Bước 1 — Nạp cấu hình & tiến độ
1. Đọc `references/drive-config.md` → mã thư mục GỐC (ROOT) kho ảnh (mặc định `1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco`; **có thể đã đổi** — hỏi/nhận đường dẫn mới nếu người dùng báo).
2. Tải từ Drive: `RJ-PHOTO-INDEX_ledger.json`, `RJ-PHOTO-INDEX_master.jsonl`, `RJ-PHOTO-INDEX_DanhMuc_v1.md` (bộ phân loại hiện hành). Nếu chưa có → khởi tạo rỗng (lần đầu).
3. So `taxonomy_version` trong sổ tiến độ với tệp bộ phân loại mới nhất để biết có **trục mới** không.

## Bước 2 — Liệt kê cây thư mục (đệ quy)
Kho lồng nhiều tầng: *Tên Giải / (Năm+Mã | Highlights | bản chọn lọc) / ảnh*. Duyệt đệ quy bằng `search_files parentId = '<id>'`:
- Gặp thư mục → xếp vào hàng đợi để duyệt tiếp.
- Gặp `mimeType contains 'image/'` → thêm vào danh sách ứng viên (kèm folder_id, đường dẫn xây dần).
Gợi ý thứ tự ưu tiên (ảnh giá trị tiếp thị cao trước): các thư mục tên chứa **"chon loc" / "Highlights" / "Nghiem thu"** → rồi tới album đầy đủ.

## Bước 3 — So với sổ tiến độ (chọn ảnh cần quét)
- `taxonomy_version` KHÔNG đổi → chỉ lấy ảnh có `file_id` chưa nằm trong `ledger.scanned`.
- `taxonomy_version` TĂNG → thêm cả ảnh cũ (để bổ sung CHỈ trục mới) + ảnh mới.
- Không có ảnh nào cần quét → báo "danh mục đã cập nhật", dừng.

## Bước 4 — Đọc ảnh & gán thẻ (theo lô)
Với mỗi ảnh cần quét (xử lý theo lô ~10–20 ảnh để an toàn bộ nhớ ngữ cảnh):
1. `download_file_content(file_id)` (hoặc dùng ảnh thu nhỏ cỡ lớn nếu ảnh gốc quá nặng) → lưu tệp tạm trong môi trường cách ly.
2. Đọc ảnh bằng khả năng nhìn ảnh → điền **đủ 10 trục** theo `references/taxonomy.md` + `caption` + `tags_free` + `confidence`.
3. Lấy thông tin tệp trên Drive (`get_file_metadata`) cho width/height/size/created_time/web_view_link; đọc EXIF nếu có để lấy `capture_time`.
4. Ráp thành bản ghi JSON đúng `references/index-schema.md`. Không chắc → null/unknown, **không bịa** bib/tên/địa điểm.

## Bước 5 — Ghi danh mục gia tăng + sổ tiến độ (sau MỖI lô)
1. Thêm/ghi đè bản ghi theo `file_id` vào bản `master.jsonl` trên máy (dùng `scripts/index_lib.py merge`).
2. Cập nhật `ledger.json`: thêm file_id vào `scanned` với `taxonomy_version` + `indexed_at`; cập nhật `folders[folder_id]`.
3. **Đẩy lên Drive ngay sau mỗi lô** để nếu ngắt vẫn chạy tiếp được. **CÁCH GHI ĐÈ (bộ kết nối chỉ tạo/đọc):** dùng **bản sao qua Drive for Desktop** (ghi đè tệp trên máy, giữ fileId) hoặc **Chrome "Tải phiên bản mới lên"** — xem `references/drive-config.md`. KHÔNG `create_file` lại (tạo tệp trùng).
4. Cập nhật bảng Google Sheet bản sao (`index_lib.py tocsv` → thay nội dung Sheet qua bản sao đồng bộ/Chrome).
5. Đọc bản hiện tại từ Drive bằng `download_file_content(<id ở drive-config>)`.

## Bước 6 — Kết thúc
Báo: đã quét thêm N ảnh, tổng M ảnh trong danh mục, còn tồn K ảnh chưa quét (nếu dừng sớm), taxonomy_version hiện tại. Ghi tiến độ vào sổ tiến độ để lần sau tiếp tục.

## Nguyên tắc bất biến
- **Chạy lại không trùng**: chạy lại không tạo bản trùng (khoá `file_id`).
- **Chạy tiếp được**: luôn có thể dừng và chạy tiếp nhờ sổ tiến độ.
- **Trung thực**: không suy đoán bib/tên/địa điểm/thời gian chụp.
- **Riêng tư**: gắn `sensitive` cho ảnh nhạy cảm; danh mục chỉ dùng nội bộ RJ.
- Đây là **nền của 3 hệ thống tương lai** → giữ cấu trúc dữ liệu ổn định, đổi thì tăng phiên bản, không phá trường lõi.
