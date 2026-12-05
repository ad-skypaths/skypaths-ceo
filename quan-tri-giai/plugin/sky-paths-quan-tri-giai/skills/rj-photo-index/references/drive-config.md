# RJ PHOTO INDEX — CẤU HÌNH DRIVE (có thể đổi)

## Kho ảnh (nguồn) — HIỆN HÀNH
- **ROOT**: `1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco` — folder "RJ - Kho Anh Giai" (trong Shared Drive `0ABv9fVllX7fyUk9PVA`).
- Link: https://drive.google.com/drive/folders/1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco
- **Trạng thái**: kho LUÔN MỚI, bổ sung theo thời gian (vài tuần sau mỗi giải). Vì vậy quét gia tăng.
- **Link CÓ THỂ ĐỔI** (server khác / folder Drive khác) khi CEO yêu cầu. Khi đổi: cập nhật ROOT ở đây + trong memory `reference-rj-photo-index`, giữ nguyên schema & file hệ thống.

### Subfolder giải (tầng 1, mỗi giải còn lồng Highlights / năm / bản chọn lọc)
| Giải | code | folder id |
|---|---|---|
| Ultra Trail Cao Bằng | utcb | 1-yXBguGCLgVtnn5RCBziAIyOf7lxCHxe |
| Ultra Trail Hà Giang | uthg | 19GKAeFbQbiRzRwHNatkXaAX313g-MyT7 |
| Cúc Phương Jungle Paths | cpjp | 1SJCb6-VJks9JqzQ9fL-7YTCOsmhYrVHe |
| Cát Tiên Jungle Paths | cattien | 1PEzeDq7I1aEv1XwHt77I3xBB4zfUR_Zb |
| Mẫu Sơn Mount Paths | mauson | 13SY-_MjP5Z5yiMEEyiX91nH0_uNz8Wo8 |
| Fansipan (FSP2023 Highlights) | fsp | 1STi1jfkjBS1vMXOThDazEPm7ZetUpneZ |
| Fastest X Cát Bà | catba | 11frwiESRQL-9ttyaEOoiLoKIlUoXQ_sW |
| Cầu Đất Farm Ultra Trail | caudat | 1Wu9YVBXlLiDkRwho-Rod09zkHGFxG5cH |
| Ảnh đăng báo (chung) | — | 1Nyw7TT67jsujf3wddhJQLNHKu_nOmQQc |
| Album Highlight (MKTxSale) | — | 1X4FEkIZdZiiO-g8SpSjPjw4s_e8FQUyM |
*(Dùng `search_files parentId='<id>'` để lấy folder con mới nhất — danh sách trên có thể tăng.)*

## File hệ thống (đặt TRONG ROOT kho ảnh) — ID THẬT
| File | id |
|---|---|
| `RJ-PHOTO-INDEX_DanhMuc_v1.md` (danh mục v1) | `12T6Oj6EY2rsrR0BA_xlZIO_5CEGdDy7Y` |
| `RJ-PHOTO-INDEX_master.jsonl` (index) | `1TwWTwW1QhYUfAX2D1O5YISttMU7R8Gol` |
| `RJ-PHOTO-INDEX (bảng soi)` (Sheet mirror) | `1cemLfttM-OD0ILTkXK9IaSeMIt8phVMq7o7wnQOFhcc` |
| `RJ-PHOTO-INDEX_ledger.json` (tiến độ) | `1GKnPteHrfhRpqrEHO28ezY2iV_NYaQii` |

## ⚠️ Ràng buộc GHI FILE (quan trọng)
Connector Google Drive ở phiên này **chỉ CREATE + READ, KHÔNG update tại chỗ** (không có tool sửa nội dung file). Vì vậy **cập nhật `master.jsonl` / `ledger.json` / Sheet đi theo 1 trong 2 đường**:
1. **Drive-for-Desktop mirror (ưu tiên)** — máy chạy skill có Kho ảnh đồng bộ local: ghi đè file local → Drive tự sync (khớp luật [[feedback-rj-drive-sync-mandatory]]).
2. **Chrome replace** — mở Drive, "Quản lý phiên bản → Tải phiên bản mới lên" (giữ nguyên fileId) khi không có mirror.

KHÔNG dùng `create_file` để "cập nhật" (sẽ tạo file TRÙNG tên, hỏng single-source). `create_file` chỉ dùng cho lần tạo đầu. Đọc luôn bằng `download_file_content(fileId)` theo ID ở trên (khỏi search).
