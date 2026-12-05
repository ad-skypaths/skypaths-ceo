# RJ PHOTO INDEX — SCHEMA & LOGIC INDEX GIA TĂNG · v1

## File hệ thống (đều nằm trên Drive, folder Kho ảnh)
| File | Loại | Vai trò |
|---|---|---|
| `RJ-PHOTO-INDEX_DanhMuc_v1.md` | text/markdown | **Danh mục** (taxonomy, `references/taxonomy.md`). Bản chuẩn để gán thẻ. |
| `RJ-PHOTO-INDEX_master.jsonl` | text/plain (JSONL) | **Index chính** — mỗi dòng = 1 ảnh (1 JSON object). Máy đọc, là base cho 3 hệ thống tương lai. |
| `RJ-PHOTO-INDEX (bảng soi)` | Google Sheet | **Mirror** để người xem/lọc tay (xuất từ JSONL). |
| `RJ-PHOTO-INDEX_ledger.json` | text/plain (JSON) | **Sổ tiến độ** — đã quét file nào, taxonomy_version nào, lần quét cuối mỗi folder. Cho phép resume + "chỉ quét ảnh mới / trục danh mục mới". |

Link kho hiện tại: `https://drive.google.com/drive/folders/1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco` (folder "RJ - Kho Anh Giai", trong Shared Drive). **Link có thể đổi** (server/folder khác) — khi đổi, cập nhật `references/drive-config.md` + memory, giữ nguyên schema.

## Record JSONL (1 dòng/ảnh)
```json
{
  "file_id": "drive-file-id",              // khoá duy nhất
  "file_name": "UTHG_0421.jpg",
  "drive_path": "RJ-Kho Anh Giai/Ultra Trail Ha Giang/Anh HG chon loc/UTHG_0421.jpg",
  "folder_id": "1NSzy...",                 // folder chứa (để diff)
  "web_view_link": "https://drive.google.com/file/d/.../view",
  "thumbnail_link": "https://.../=s220",   // nếu có, cho Sheet/preview
  "mime": "image/jpeg", "width": 6000, "height": 4000, "size": 8123456,
  "created_time": "2026-03-13T06:12:00Z",
  "capture_time": "2026-03-13T06:12:00Z",  // từ EXIF nếu đọc được, else null

  // === thẻ nội dung (theo taxonomy v1) ===
  "category": ["on_course","landscape_only"],
  "scenery": ["rocky_plateau","cloud_sea"],
  "setting": "wide_scenic",
  "race": "uthg", "place_name": "Đèo Mã Pí Lèng",
  "action": ["running"],
  "brightness": "bright",
  "time_of_day": "dawn",
  "subjects": [
    {"gender":"male","age_band":"youth","action":"running","bib":"1024","name":null,"appeal":4}
  ],
  "people_count": 1,
  "hero_score": 5,
  "flags": ["bib_visible","has_sponsor_logo"],
  "tags_free": ["mã pí lèng","sương sớm","áo cam"],   // từ khoá tự do bổ sung
  "caption": "VĐV nam đổ đèo Mã Pí Lèng lúc bình minh, biển mây phía sau.",

  // === meta ===
  "taxonomy_version": "v1",
  "vision_model": "<model đã đọc ảnh>",
  "indexed_at": "2026-07-04T10:00:00Z",
  "confidence": 0.82                        // độ tự tin tổng thể 0–1
}
```
Quy tắc: không chắc → `unknown`/null/[]; **tuyệt đối không bịa** `bib`, `name`, `place_name`, `capture_time`.

## Logic quét gia tăng (incremental) — 3 tình huống
Đọc `ledger.json` trước mỗi lần chạy. Ledger giữ: `taxonomy_version_current`, `scanned` = { file_id: {taxonomy_version, indexed_at} }, `folders` = { folder_id: {last_scan, count} }.

1. **Lần đầu / ảnh mới up lên**: file_id CHƯA có trong `scanned` → quét đầy đủ, thêm record mới.
2. **Danh mục KHÔNG đổi giữa các lần** (taxonomy_version giữ nguyên): chỉ quét file_id mới (tình huống 1). Ảnh cũ bỏ qua.
3. **Có trục danh mục MỚI** (taxonomy_version tăng): ảnh có `taxonomy_version` cũ → quét lại **CHỈ để bổ sung trục mới** (giữ nguyên thẻ cũ đã đúng), rồi nâng `taxonomy_version` của record. Ảnh mới quét full theo version mới.

→ Không bao giờ quét lại toàn bộ vô ích. Ghi ledger sau mỗi batch để resume nếu ngắt giữa chừng.

## Vì sao thiết kế cho 3 hệ thống tương lai
- **Lọc ảnh VĐV**: dựa `subjects[].bib`, `race`, `people_count`, `bib_visible` → gom ảnh theo số BIB/giải.
- **Trọng tài hình ảnh tự động**: dựa `place_name`/checkpoint + `capture_time` + `bib` + `action` → đối chiếu lộ trình/mốc thời gian.
- **Live-result page**: truy vấn nhanh theo `race`+`bib`+`capture_time` để gắn ảnh vào kết quả.
→ Vì vậy `file_id`, `bib`, `race`, `capture_time`, `web_view_link` là **trường lõi bắt buộc cố gắng điền chính xác**.
