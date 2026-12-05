# RJ PHOTO INDEX — QUY TRÌNH QUÉT (resumable)

Chạy khi: scheduled task 6 tháng/lần, HOẶC người dùng gọi tay ("index kho ảnh", "quét ảnh mới"). Công cụ đọc ảnh: **dùng công cụ thị giác tốt nhất hiện có** (Read ảnh trực tiếp = vision của model; nếu có tool vision chuyên biệt tốt hơn thì ưu tiên).

## Bước 1 — Nạp cấu hình & tiến độ
1. Đọc `references/drive-config.md` → ROOT folder id kho ảnh (mặc định `1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco`; **có thể đã đổi** — hỏi/nhận link mới nếu người dùng báo).
2. Tải từ Drive: `RJ-PHOTO-INDEX_ledger.json`, `RJ-PHOTO-INDEX_master.jsonl`, `RJ-PHOTO-INDEX_DanhMuc_v1.md` (taxonomy hiện hành). Nếu chưa có → khởi tạo rỗng (lần đầu).
3. So `taxonomy_version` trong ledger vs file danh mục mới nhất để biết có **trục mới** không.

## Bước 2 — Liệt kê cây thư mục (đệ quy)
Kho lồng nhiều tầng: *Tên Giải / (Năm+Mã | Highlights | bản chọn lọc) / ảnh*. Duyệt đệ quy bằng `search_files parentId = '<id>'`:
- Gặp folder → xếp vào hàng đợi để duyệt tiếp.
- Gặp `mimeType contains 'image/'` → thêm vào danh sách ứng viên (kèm folder_id, path xây dần).
Gợi ý thứ tự ưu tiên (ảnh giá trị marketing cao trước): các folder tên chứa **"chon loc" / "Highlights" / "Nghiem thu"** → rồi tới album đầy đủ.

## Bước 3 — Diff với ledger (chọn ảnh cần quét)
- `taxonomy_version` KHÔNG đổi → chỉ lấy ảnh có `file_id` chưa nằm trong `ledger.scanned`.
- `taxonomy_version` TĂNG → thêm cả ảnh cũ (để bổ sung CHỈ trục mới) + ảnh mới.
- Không có ảnh nào cần quét → báo "index đã cập nhật", dừng.

## Bước 4 — Đọc ảnh & gán thẻ (theo lô)
Với mỗi ảnh cần quét (xử lý theo lô ~10–20 ảnh để an toàn context):
1. `download_file_content(file_id)` (hoặc dùng thumbnail lớn nếu ảnh gốc quá nặng) → lưu file tạm trong sandbox.
2. Đọc ảnh bằng vision → điền **đủ 10 trục** theo `references/taxonomy.md` + `caption` + `tags_free` + `confidence`.
3. Lấy metadata Drive (`get_file_metadata`) cho width/height/size/created_time/web_view_link; đọc EXIF nếu có để lấy `capture_time`.
4. Ráp thành record JSON đúng `references/index-schema.md`. Không chắc → null/unknown, **không bịa** bib/name/place.

## Bước 5 — Ghi index gia tăng + ledger (sau MỖI lô)
1. Append/ghi đè record theo `file_id` vào bản `master.jsonl` local (dùng `scripts/index_lib.py merge`).
2. Cập nhật `ledger.json`: thêm file_id vào `scanned` với `taxonomy_version` + `indexed_at`; cập nhật `folders[folder_id]`.
3. **Đẩy lên Drive ngay sau mỗi lô** để nếu ngắt vẫn resume được. **CÁCH GHI ĐÈ (connector chỉ create/read):** dùng **Drive-for-Desktop mirror** (ghi đè file local, giữ fileId) hoặc **Chrome "Tải phiên bản mới lên"** — xem `references/drive-config.md`. KHÔNG `create_file` lại (tạo file trùng).
4. Cập nhật Google Sheet mirror (`index_lib.py tocsv` → thay nội dung Sheet qua mirror/Chrome).
5. Đọc bản hiện tại từ Drive bằng `download_file_content(<id ở drive-config>)`.

## Bước 6 — Kết thúc
Báo: đã quét thêm N ảnh, tổng M ảnh trong index, còn tồn K ảnh chưa quét (nếu dừng sớm), taxonomy_version hiện tại. Ghi tiến độ vào ledger để lần sau tiếp tục.

## Nguyên tắc bất biến
- **Idempotent**: chạy lại không tạo bản trùng (khoá `file_id`).
- **Resumable**: luôn có thể dừng và chạy tiếp nhờ ledger.
- **Trung thực**: không suy đoán bib/tên/địa điểm/thời gian chụp.
- **Riêng tư**: gắn `sensitive` cho ảnh nhạy cảm; index chỉ dùng nội bộ RJ.
- Đây là **base của 3 hệ thống tương lai** → giữ schema ổn định, đổi thì tăng version, không phá trường lõi.
