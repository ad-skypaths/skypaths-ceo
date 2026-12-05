---
name: sky-danh-muc-kho-anh
description: 'Lập danh mục (gắn thẻ) toàn bộ Kho ảnh giải Race Jungle trên Google Drive bằng công cụ nhìn ảnh, tạo một danh mục ngữ cảnh dùng chung để CHỌN ẢNH cho mọi việc: dựng hồ sơ đề xuất, thiết kế ấn phẩm, chọn ảnh tiếp thị. Dùng skill này khi cần "index kho ảnh", "quét ảnh mới", "cập nhật danh mục ảnh", "tìm ảnh phù hợp cho việc X", hoặc khi bất kỳ task nào cần chọn ảnh từ Kho ảnh RJ. Quét gia tăng (chạy tiếp được), 6 tháng/lần hoặc chạy tay. Là NỀN cho 3 hệ thống tương lai: lọc ảnh vận động viên, trọng tài hình ảnh tự động, trang kết quả trực tiếp — nên làm cẩn trọng, giữ cấu trúc dữ liệu ổn định.'
---

# RJ Photo Index — Danh mục ngữ cảnh Kho ảnh giải

Mục tiêu: mọi ảnh trong **Kho ảnh RJ** (Google Drive) được gán thẻ theo **bộ phân loại chuẩn (taxonomy)** và ghi vào **một tệp danh mục dùng chung**. Trước khi chọn ảnh cho hồ sơ đề xuất/thiết kế/bất kỳ việc gì, **tra danh mục này TRƯỚC** thay vì mở mù cả kho.

> Đây là nền của 3 hệ thống tương lai (lọc ảnh vận động viên · trọng tài hình ảnh tự động · trang kết quả trực tiếp). Làm cẩn trọng: cấu trúc dữ liệu ổn định, không bịa dữ liệu, quét gia tăng chạy tiếp được.

## Tệp & vị trí (đều trên Drive, trong thư mục Kho ảnh)
- **Bộ phân loại** `RJ-PHOTO-INDEX_DanhMuc_v1.md` — bộ từ vựng có kiểm soát (10 trục). Nguồn: `references/taxonomy.md`.
- **Danh mục chính** `RJ-PHOTO-INDEX_master.jsonl` — mỗi dòng 1 ảnh (máy đọc). Cấu trúc dữ liệu: `references/index-schema.md`.
- **Bảng soi** `RJ-PHOTO-INDEX (bảng soi)` (Google Sheet) — bản sao để người xem/lọc tay.
- **Sổ tiến độ** `RJ-PHOTO-INDEX_ledger.json` — đã quét gì, taxonomy_version nào (để chạy tiếp + quét gia tăng).

Đường dẫn kho + mã thư mục: `references/drive-config.md` (đường dẫn **có thể đổi** khi CEO yêu cầu — cập nhật ở đó + bộ nhớ).

## Khi chạy LẬP DANH MỤC (quét/cập nhật)
Theo `references/scan-workflow.md`:
1. Nạp cấu hình + tải sổ tiến độ/danh mục chính/bộ phân loại từ Drive (đường dẫn kho hiện hành; nếu người dùng báo đổi đường dẫn → dùng đường dẫn mới).
2. Liệt kê cây thư mục đệ quy; ưu tiên thư mục "chon loc / Highlights / Nghiem thu".
3. So với sổ tiến độ: chỉ quét **ảnh mới**; nếu **bộ phân loại có trục mới** (phiên bản tăng) thì bổ sung trục mới cho ảnh cũ.
4. Đọc ảnh bằng **công cụ nhìn ảnh tốt nhất**, gán đủ 10 trục + chú thích (caption) + độ tự tin (confidence) (không chắc → null/unknown, KHÔNG bịa bib/tên/địa điểm).
5. Sau mỗi lô: `scripts/index_lib.py merge` → đẩy master.jsonl + sổ tiến độ lên Drive ngay (chạy tiếp được) → cập nhật bảng Sheet bản sao (`tocsv`).
6. Báo số đã quét / tổng / còn tồn / taxonomy_version.

## Khi chỉ THÊM mục phân loại mới
Sửa `references/taxonomy.md`, tăng phiên bản (v2…), cập nhật tệp bộ phân loại trên Drive. Lần quét sau chỉ bổ sung **trục mới** cho ảnh cũ; nếu bộ phân loại không đổi thì chỉ quét ảnh mới tải lên.

## Khi CHỌN ẢNH cho việc khác (hồ sơ đề xuất, thiết kế…)
Tải `master.jsonl` (hoặc mở Sheet), lọc theo trục cần (ví dụ `race=uthg` + `category` chứa `on_course` + `hero_score>=4` + `time_of_day=dawn`) → lấy `file_id`/`web_view_link` → tải ảnh dùng. Tra danh mục TRƯỚC, chỉ mở kho thủ công khi danh mục chưa phủ.

## Lịch chạy
Tác vụ hẹn giờ `rj-photo-index-scan` chạy **6 tháng/lần** + có thể chạy tay bất cứ lúc nào ("index kho ảnh"). Task tự đọc skill này.

## Nguyên tắc bất biến
Chạy lại không trùng (khoá `file_id`) · Chạy tiếp được (sổ tiến độ) · Trung thực (không suy đoán bib/tên/địa điểm/giờ chụp) · Riêng tư (nội bộ RJ; gắn cờ `sensitive`) · Giữ trường lõi ổn định cho 3 hệ thống tương lai.
