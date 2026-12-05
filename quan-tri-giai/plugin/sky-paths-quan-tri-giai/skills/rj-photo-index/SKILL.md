---
name: rj-photo-index
description: 'Index (gắn thẻ) toàn bộ Kho ảnh giải Race Jungle trên Google Drive bằng công cụ thị giác, tạo một chỉ mục ngữ cảnh dùng chung để CHỌN ẢNH cho mọi việc: dựng proposal, thiết kế ấn phẩm, chọn ảnh marketing. Dùng skill này khi cần "index kho ảnh", "quét ảnh mới", "cập nhật danh mục ảnh", "tìm ảnh phù hợp cho việc X", hoặc khi bất kỳ task nào cần chọn ảnh từ Kho ảnh RJ. Quét gia tăng (resumable), 6 tháng/lần hoặc chạy tay. Là NỀN cho 3 hệ thống tương lai: lọc ảnh VĐV, trọng tài hình ảnh tự động, live-result page — nên làm cẩn trọng, giữ schema ổn định.'
---

# RJ Photo Index — Chỉ mục ngữ cảnh Kho ảnh giải

Mục tiêu: mọi ảnh trong **Kho ảnh RJ** (Google Drive) được gán thẻ theo **danh mục chuẩn (taxonomy)** và ghi vào **một file index dùng chung**. Trước khi chọn ảnh cho proposal/thiết kế/bất kỳ việc gì, **tra index này TRƯỚC** thay vì mở mù cả kho.

> Đây là nền của 3 hệ thống tương lai (lọc ảnh VĐV · trọng tài hình ảnh tự động · live-result page). Làm cẩn trọng: schema ổn định, không bịa dữ liệu, quét gia tăng resumable.

## File & vị trí (đều trên Drive, trong folder Kho ảnh)
- **Danh mục** `RJ-PHOTO-INDEX_DanhMuc_v1.md` — bộ từ vựng có kiểm soát (10 trục). Nguồn: `references/taxonomy.md`.
- **Index chính** `RJ-PHOTO-INDEX_master.jsonl` — mỗi dòng 1 ảnh (máy đọc). Schema: `references/index-schema.md`.
- **Bảng soi** `RJ-PHOTO-INDEX (bảng soi)` (Google Sheet) — mirror để người xem/lọc tay.
- **Sổ tiến độ** `RJ-PHOTO-INDEX_ledger.json` — đã quét gì, taxonomy_version nào (cho resume + quét gia tăng).

Link kho + folder id: `references/drive-config.md` (link **có thể đổi** khi CEO yêu cầu — cập nhật ở đó + memory).

## Khi chạy INDEX (quét/cập nhật)
Theo `references/scan-workflow.md`:
1. Nạp cấu hình + tải ledger/master/danh mục từ Drive (link kho hiện hành; nếu người dùng báo đổi link → dùng link mới).
2. Liệt kê cây thư mục đệ quy; ưu tiên folder "chon loc / Highlights / Nghiem thu".
3. Diff ledger: chỉ quét **ảnh mới**; nếu **danh mục có trục mới** (version tăng) thì bổ sung trục mới cho ảnh cũ.
4. Đọc ảnh bằng **công cụ thị giác tốt nhất**, gán đủ 10 trục + caption + confidence (không chắc → null/unknown, KHÔNG bịa bib/tên/địa điểm).
5. Sau mỗi lô: `scripts/index_lib.py merge` → đẩy master.jsonl + ledger lên Drive ngay (resumable) → cập nhật Sheet mirror (`tocsv`).
6. Báo số đã quét / tổng / còn tồn / taxonomy_version.

## Khi chỉ THÊM danh mục mới
Sửa `references/taxonomy.md`, tăng version (v2…), cập nhật file danh mục trên Drive. Lần quét sau chỉ bổ sung **trục mới** cho ảnh cũ; nếu danh mục không đổi thì chỉ quét ảnh mới up lên.

## Khi CHỌN ẢNH cho việc khác (proposal, thiết kế…)
Tải `master.jsonl` (hoặc mở Sheet), lọc theo trục cần (vd `race=uthg` + `category` chứa `on_course` + `hero_score>=4` + `time_of_day=dawn`) → lấy `file_id`/`web_view_link` → tải ảnh dùng. Tra index TRƯỚC, chỉ mở kho thủ công khi index chưa phủ.

## Lịch chạy
Scheduled task `rj-photo-index-scan` chạy **6 tháng/lần** + có thể chạy tay bất cứ lúc nào ("index kho ảnh"). Task tự đọc skill này.

## Nguyên tắc bất biến
Idempotent (khoá `file_id`) · Resumable (ledger) · Trung thực (không suy đoán bib/tên/địa điểm/giờ chụp) · Riêng tư (nội bộ RJ; gắn cờ `sensitive`) · Giữ trường lõi ổn định cho 3 hệ thống tương lai.
