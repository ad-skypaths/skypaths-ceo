# Nguồn TRÊN MẠNG (Google Drive) — dùng khi chạy skill trên máy khác

Skill này được cấu hình **ưu tiên dữ liệu trên mạng**: dữ liệu lấy từ Google Drive qua bộ kết nối Drive (công cụ `mcp__…__search_files`, `download_file_content`, `read_file_content`), KHÔNG phụ thuộc thư mục trên một máy cụ thể. Máy chạy skill cần: **bộ kết nối Google Drive đã kết nối** (quyền đọc Drive của Race Jungle) + **tài khoản Vercel** đã được thêm vào dự án trang đối tác (Tổng giám đốc thêm sau).

## Kho ẢNH giải (đã chọn) — thư mục gốc
`1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco` (Drive). Thư mục con theo giải (dùng để lấy ảnh minh hoạ cho bộ trang):
| Giải | Mã thư mục |
|---|---|
| Ultra Trail Cao Bằng | 1-yXBguGCLgVtnn5RCBziAIyOf7lxCHxe |
| Ultra Trail Hà Giang | 19GKAeFbQbiRzRwHNatkXaAX313g-MyT7 |
| Cúc Phương Jungle Paths | 1SJCb6-VJks9JqzQ9fL-7YTCOsmhYrVHe |
| Cát Tiên Jungle Paths | 1PEzeDq7I1aEv1XwHt77I3xBB4zfUR_Zb |
| Mẫu Sơn Mount Paths | 13SY-_MjP5Z5yiMEEyiX91nH0_uNz8Wo8 |
| Fansipan Sky Paths (FSP2023) | 1STi1jfkjBS1vMXOThDazEPm7ZetUpneZ |
| Fastest X Cát Bà | 11frwiESRQL-9ttyaEOoiLoKIlUoXQ_sW |
| Cầu Đất Farm Ultra Trail | 1Wu9YVBXlLiDkRwho-Rod09zkHGFxG5cH |
| Ảnh đăng báo (chung) | 1Nyw7TT67jsujf3wddhJQLNHKu_nOmQQc |
| Album Highlight các giải (MKTxSale) | 1X4FEkIZdZiiO-g8SpSjPjw4s_e8FQUyM |

### Khối D (quyền lợi chi tiết) — TÌM ảnh trên Kho Ảnh theo ngữ cảnh
Mỗi trang quyền lợi cần 1 ảnh MINH HOẠ ĐÚNG nội dung (POSM/cổng, phát mẫu dùng thử/trạm, KOL, booth, trao giải, đường chạy…). **Tìm trong Kho Ảnh** `RJ - Kho Anh Giai` (gốc `1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco`, cấu trúc *Tên Giải / (Năm+Mã) / chủ đề*; ảnh nghiệm thu NTT ở thư mục con **"Nghiem thu NTT"**):
- `search_files` với `parentId = '<folder giải/chủ đề>' and mimeType contains 'image/'`, hoặc `fullText contains '<từ khoá>'` (ví dụ "trao giải", "booth", "cổng").
- Ưu tiên ảnh đúng giải được đề xuất; chọn ảnh khớp từng quyền lợi (đừng đặt 1 ảnh cho mọi trang).
- `download_file_content` → base64 → thêm khoá vào `assets.json` (ví dụ `qposm`, `qsampling`, `qkol`, `qbooth`, `qaward`) rồi đặt vào cột ảnh của BENEFITS.

### Cách lấy ảnh cho bộ trang (thay cho quét thư mục trên máy)
1. `search_files` với `parentId = '<folder giải>' and mimeType contains 'image/'` để liệt kê ảnh.
2. Chọn 8–12 ảnh đẹp/đúng ngữ cảnh (cổng, sân khấu, đường chạy, KOL, trạm dịch vụ). `download_file_content(fileId, ...)` → base64 → ghi ra tệp tạm.
3. Chạy `scripts/build_assets.py` trỏ `PHOTOS` vào các tệp vừa tải (hoặc sửa script đọc thẳng thư mục tải về). Logo 4 giải + logo RJ: lấy từ thư mục logo trên Drive (mục dưới) hoặc dùng bản đã nhúng nếu có.

## RJ Sponsor & tài liệu — TRÊN MẠNG
Thư mục **RJ Sponsor** (thẻ CRM từng nhãn, hợp đồng, KHUNG, hồ sơ tài trợ cũ, báo cáo) đặt trên Drive (Tổng giám đốc chia sẻ thư mục cho máy nhân viên). Tìm bằng `search_files title contains 'RJ Sponsor'` hoặc mở thư mục được chia sẻ. Logo đối tác + logo giải: tìm `title contains 'logo'` trong Drive, hoặc thư mục `00 Race Jungle/Logo & Avatar` nếu đã chia sẻ.

## Logo hệ sinh thái đối tác (3 trang Khối B) — trích từ trang đối tác
Logo đối tác nằm sẵn ở `…/_Partner Web (partner.racejungle.com)/public/assets/partners/<stem>.png` (~112 tệp). Phân nhóm 3 trang (Trang bị&CN / Tài chính·Y tế·Dinh dưỡng / Truyền thông·Chuẩn QT·Cơ quan) theo đúng `window.RJ.PLOGOS` của trang đối tác (8 nhóm nhỏ → gộp A=nhóm[0], B=[1..3], C=[4..7]).

**Đổ nhanh:** chạy `scripts/partner_logos.py <assets/partners> <assets.json>` → nhúng mỗi PNG thành khoá `p_<stem>` (base64) vào assets.json + in sẵn `PARTNER_GROUPS` để dán vào `build_<nhãn>.py`.

**Làm mới khi trang đối tác đổi:** mở partner.racejungle.com bằng Chrome, chạy đoạn JavaScript `var G=window.RJ.PLOGOS.map(g=>g.items.map(it=>it[0]));JSON.stringify({A:G[0],B:[].concat(G[1],G[2],G[3]),C:[].concat(G[4],G[5],G[6],G[7])})` rồi thay 3 mảng trong `partner_logos.py`.

## Đoạn phim nghiệm thu — kênh YouTube RJ (cho trang "Album ảnh + đoạn phim riêng")
Kênh chính thức: **https://www.youtube.com/@RaceJungle** (thẻ `/videos`). Có nhiều **đoạn phim tổng kết đồng thương hiệu theo từng nhà tài trợ** ("BRAND × TÊN GIẢI …") — nhúng khung iframe làm **mẫu minh hoạ trả quyền lợi "album ảnh + đoạn phim riêng"** thay ô ảnh tĩnh (đoạn phim thật thuyết phục hơn).

Trong `assets/build_template.py`: đặt hình minh hoạ của trang quyền lợi = `"yt:<VIDEO_ID>"` → bộ dựng tự hiển thị khung iframe (hàm phụ `_vis()`), không cần base64. Khi IN ra tệp tài liệu di động, khung iframe hiện trắng nên `_vis()` tự chèn ảnh dự phòng — `assets.json` **bắt buộc có khoá `artalbum`**.

Đoạn phim theo giải **Cát Tiên Jungle Paths 2026** (dùng khi nhãn tài trợ giải Cát Tiên hoặc làm mẫu chung):
| Đoạn phim | Mã video |
|---|---|
| REVIVE × Cát Tiên 2026 (mặc định đang dùng) | `MVwvakoghkk` |
| ACTIVE FOX × Cát Tiên 2026 | `VqidM-P1CBU` |
| [OFFICIAL HIGHLIGHT] Cát Tiên 2026 | `xuUeEhzSHtQ` |
| REVIVE × Hà Giang Discovery Marathon 2026 | `DOMzsuLA6XM` |

Chọn đoạn phim **đúng ngữ cảnh nhãn/giải** nếu có; không có thì dùng đoạn phim Cát Tiên mặc định `MVwvakoghkk`.

**Tìm đoạn phim theo nhãn:** mở `youtube.com/@RaceJungle/search?query=<từ khoá>` bằng Chrome, chờ ~3 giây, quét `a[href*="/watch?v="]` lấy mã + tiêu đề (ô tìm kiếm của kênh hay rớt từ khoá trên đường dẫn nhưng JavaScript vẫn ra kết quả sau khi tải xong).

## Deploy — KHÔNG thuộc skill này (từ 03/08/2026)
⛔ Bỏ `vercel deploy --prod`. ✅ Skill này chỉ **đặt HTML đã dựng vào mã đường dẫn bí mật** rồi bàn giao skill **`deploy-git-to-vercel`** (3 cổng: Tổng giám đốc soát trên máy → chốt phiên bản `vN.M` → đẩy lên Git, kho `racejungle/rj-partner-web` ↔ dự án Vercel `partner`). Người khác muốn deploy được thì cần quyền đẩy lên kho — không cần thêm vào dự án Vercel nữa. Xem `deploy.md` (đã thành tệp chỉ đường) và `deploy-git-to-vercel/SKILL.md`.

## Ưu tiên
Nếu máy có sẵn thư mục RJ trên máy (đồng bộ Drive for Desktop) → dùng thư mục trên máy cho nhanh. Nếu không → dùng bộ kết nối Drive theo trên. Luôn giữ nguyên tắc: không bịa, đúng sản phẩm nhãn, số liệu chuẩn (các tài liệu tham khảo khác).
