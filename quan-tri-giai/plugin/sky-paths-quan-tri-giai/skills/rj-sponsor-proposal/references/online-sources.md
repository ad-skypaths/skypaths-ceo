# Nguồn ONLINE (Google Drive) — dùng khi chạy skill trên máy khác

Skill này được cấu hình chạy **online-first**: dữ liệu lấy từ Google Drive qua connector Drive (tools `mcp__…__search_files`, `download_file_content`, `read_file_content`), KHÔNG phụ thuộc thư mục local của một máy cụ thể. Máy chạy skill cần: **connector Google Drive đã kết nối** (quyền đọc Drive của Race Jungle) + **tài khoản Vercel** đã được add vào project partner web (CEO add sau).

## Kho ẢNH giải (đã chọn) — folder gốc
`1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco` (Drive). Subfolder theo giải (dùng để lấy ảnh minh hoạ cho deck):
| Giải | Folder ID |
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
Mỗi trang quyền lợi cần 1 ảnh MINH HOẠ ĐÚNG nội dung (POSM/cổng, sampling/trạm, KOL, booth, trao giải, đường chạy…). **Tìm trong Kho Ảnh** `RJ - Kho Anh Giai` (root `1bCF1c-3HkgXgId1DT9SABf7yzKeCeBco`, cấu trúc *Tên Giải / (Năm+Mã) / chủ đề*; ảnh nghiệm thu NTT ở subfolder **"Nghiem thu NTT"**):
- `search_files` với `parentId = '<folder giải/chủ đề>' and mimeType contains 'image/'`, hoặc `fullText contains '<từ khoá>'` (vd "trao giải", "booth", "cổng").
- Ưu tiên ảnh đúng giải được đề xuất; chọn ảnh khớp từng quyền lợi (đừng đặt 1 ảnh cho mọi trang).
- `download_file_content` → base64 → thêm key vào `assets.json` (vd `qposm`, `qsampling`, `qkol`, `qbooth`, `qaward`) rồi đặt vào cột ảnh của BENEFITS.

### Cách lấy ảnh cho deck (thay cho quét local)
1. `search_files` với `parentId = '<folder giải>' and mimeType contains 'image/'` để liệt kê ảnh.
2. Chọn 8–12 ảnh đẹp/đúng ngữ cảnh (cổng, sân khấu, đường chạy, KOL, trạm dịch vụ). `download_file_content(fileId, ...)` → base64 → ghi ra file tạm.
3. Chạy `scripts/build_assets.py` trỏ `PHOTOS` vào các file vừa tải (hoặc sửa script đọc thẳng thư mục tải về). Logo 4 giải + logo RJ: lấy từ folder logo trên Drive (mục dưới) hoặc dùng bản đã nhúng nếu có.

## RJ Sponsor & tài liệu — ONLINE
Thư mục **RJ Sponsor** (CRM card từng nhãn, hợp đồng, KHUNG, proposal cũ, báo cáo) đặt trên Drive (CEO share folder cho máy nhân viên). Tìm bằng `search_files title contains 'RJ Sponsor'` hoặc mở folder được share. Logo đối tác + logo giải: tìm `title contains 'logo'` trong Drive, hoặc thư mục `00 Race Jungle/Logo & Avatar` nếu đã share.

## Logo hệ sinh thái đối tác (3 trang Khối B) — trích từ trang partner
Logo đối tác nằm sẵn ở `…/_Partner Web (partner.racejungle.com)/public/assets/partners/<stem>.png` (~112 file). Phân nhóm 3 trang (Trang bị&CN / Tài chính·Y tế·Dinh dưỡng / Truyền thông·Chuẩn QT·Cơ quan) theo đúng `window.RJ.PLOGOS` của trang partner (8 nhóm nhỏ → gộp A=nhóm[0], B=[1..3], C=[4..7]).

**Đổ nhanh:** chạy `scripts/partner_logos.py <assets/partners> <assets.json>` → nhúng mỗi PNG thành key `p_<stem>` (base64) vào assets.json + in sẵn `PARTNER_GROUPS` để dán vào `build_<nhãn>.py`.

**Làm mới khi trang partner đổi:** mở partner.racejungle.com bằng Chrome, chạy JS `var G=window.RJ.PLOGOS.map(g=>g.items.map(it=>it[0]));JSON.stringify({A:G[0],B:[].concat(G[1],G[2],G[3]),C:[].concat(G[4],G[5],G[6],G[7])})` rồi thay 3 mảng trong `partner_logos.py`.

## Clip nghiệm thu — kênh YouTube RJ (cho trang "Album ảnh + clip riêng")
Kênh chính thức: **https://www.youtube.com/@RaceJungle** (tab `/videos`). Có nhiều **clip recap co-branded theo từng nhà tài trợ** ("BRAND × TÊN GIẢI …") — nhúng iframe làm **demo trả quyền lợi "album ảnh + clip riêng"** thay ô ảnh tĩnh (clip thật thuyết phục hơn).

Trong `assets/build_template.py`: đặt visual của trang quyền lợi = `"yt:<VIDEO_ID>"` → builder tự render iframe (helper `_vis()`), không cần base64. Khi IN ra tệp tài liệu di động, iframe hiện trắng nên `_vis()` tự chèn ảnh dự phòng — `assets.json` **bắt buộc có khoá `artalbum`**.

Clip theo giải **Cát Tiên Jungle Paths 2026** (dùng khi nhãn tài trợ giải Cát Tiên hoặc làm demo chung):
| Clip | Video ID |
|---|---|
| REVIVE × Cát Tiên 2026 (mặc định đang dùng) | `MVwvakoghkk` |
| ACTIVE FOX × Cát Tiên 2026 | `VqidM-P1CBU` |
| [OFFICIAL HIGHLIGHT] Cát Tiên 2026 | `xuUeEhzSHtQ` |
| REVIVE × Hà Giang Discovery Marathon 2026 | `DOMzsuLA6XM` |

Chọn clip **đúng ngữ cảnh nhãn/giải** nếu có; không có thì dùng clip Cát Tiên mặc định `MVwvakoghkk`.

**Tìm clip theo nhãn:** mở `youtube.com/@RaceJungle/search?query=<từ khoá>` bằng Chrome, chờ ~3s, quét `a[href*="/watch?v="]` lấy id + tiêu đề (channel search hay rớt query trên URL nhưng JS vẫn ra kết quả sau khi load).

## Deploy — KHÔNG thuộc skill này (từ 03/08/2026)
⛔ Bỏ `vercel deploy --prod`. ✅ Skill này chỉ **đặt HTML build vào slug bí mật** rồi bàn giao skill **`deploy-git-to-vercel`** (3 cổng: CEO review local → chốt version `vN.M` → Git push, repo `racejungle/rj-partner-web` ↔ Vercel project `partner`). Người khác muốn deploy được thì cần quyền push vào repo — không cần add vào Vercel project nữa. Xem `deploy.md` (đã thành file trỏ đường) và `deploy-git-to-vercel/SKILL.md`.

## Ưu tiên
Nếu máy có sẵn thư mục local RJ (đồng bộ Drive for Desktop) → dùng local cho nhanh. Nếu không → dùng Drive connector theo trên. Luôn giữ nguyên tắc: không bịa, đúng sản phẩm nhãn, số liệu chuẩn (các reference khác).
