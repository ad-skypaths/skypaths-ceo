# RJ PHOTO INDEX — CẤU HÌNH DRIVE (có thể đổi)

## Kho ảnh (nguồn) — HIỆN HÀNH
- **GỐC (ROOT)**: `1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco` — thư mục "RJ - Kho Anh Giai" (trong Shared Drive `0ABv9fVllX7fyUk9PVA`).
- Đường dẫn: https://drive.google.com/drive/folders/1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco
- **Trạng thái**: kho LUÔN MỚI, bổ sung theo thời gian (vài tuần sau mỗi giải). Vì vậy quét gia tăng.
- **Đường dẫn CÓ THỂ ĐỔI** (máy chủ khác / thư mục Drive khác) khi CEO yêu cầu. Khi đổi: cập nhật ROOT ở đây + trong bộ nhớ `reference-rj-photo-index`, giữ nguyên cấu trúc dữ liệu & tệp hệ thống.

### Thư mục con của giải (tầng 1, mỗi giải còn lồng Highlights / năm / bản chọn lọc)
| Giải | mã | mã thư mục |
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
*(Dùng `search_files parentId='<id>'` để lấy thư mục con mới nhất — danh sách trên có thể tăng.)*

## Tệp hệ thống (đặt TRONG thư mục gốc kho ảnh) — MÃ THẬT
| Tệp | mã |
|---|---|
| `RJ-PHOTO-INDEX_DanhMuc_v1.md` (bộ phân loại v1) | `12T6Oj6EY2rsrR0BA_xlZIO_5CEGdDy7Y` |
| `RJ-PHOTO-INDEX_master.jsonl` (danh mục chính) | `1TwWTwW1QhYUfAX2D1O5YISttMU7R8Gol` |
| `RJ-PHOTO-INDEX (bảng soi)` (bảng Sheet bản sao) | `1cemLfttM-OD0ILTkXK9IaSeMIt8phVMq7o7wnQOFhcc` |
| `RJ-PHOTO-INDEX_ledger.json` (tiến độ) | `1GKnPteHrfhRpqrEHO28ezY2iV_NYaQii` |

## ⚠️ Ràng buộc GHI TỆP (quan trọng)
Bộ kết nối Google Drive ở phiên này **chỉ TẠO + ĐỌC, KHÔNG cập nhật tại chỗ** (không có công cụ sửa nội dung tệp). Vì vậy **cập nhật `master.jsonl` / `ledger.json` / Sheet đi theo 1 trong 2 đường**:
1. **Bản sao qua Drive for Desktop (ưu tiên)** — máy chạy skill có Kho ảnh đồng bộ về máy: ghi đè tệp trên máy → Drive tự đồng bộ (khớp luật [[feedback-rj-drive-sync-mandatory]]).
2. **Thay qua Chrome** — mở Drive, "Quản lý phiên bản → Tải phiên bản mới lên" (giữ nguyên fileId) khi không có bản sao đồng bộ.

KHÔNG dùng `create_file` để "cập nhật" (sẽ tạo tệp TRÙNG tên, hỏng nguyên tắc một nguồn duy nhất). `create_file` chỉ dùng cho lần tạo đầu. Đọc luôn bằng `download_file_content(fileId)` theo mã ở trên (khỏi tìm).
