---
name: create-race-homepage
description: >-
  Dựng LANDING PAGE (trang chủ bán vé) cho MỘT giải chạy / camp của Race Jungle — trang HTML
  standalone hướng chuyển đổi (cuộn dọc, hero ảnh lớn, CTA mua vé, mã ưu đãi, lịch trình, cung
  đường, quyền lợi, FAQ), deploy tự động qua Git lên subdomain riêng (vd skypaths.vn,
  tengiai.racejungle.com). Dùng skill này BẤT CỨ KHI NÀO người dùng muốn làm "landing page / trang
  chủ / homepage / trang bán vé / microsite" cho một giải hoặc camp (vd "làm landing cho FSP Camp",
  "dựng trang bán vé giải UTCB", "trang chủ Cúc Phương"), kể cả khi chỉ nói tên giải + subdomain.
  Song song với skill create-sponsor-proposal (proposal cho NHÃN); skill này là trang CÔNG KHAI bán vé
  cho RUNNER. Bao gồm cả HOMEPAGE CHUỖI nhiều giải trên 1 domain (path-based, vd ultratrail.vn +
  /caobang + /hagiang), trang teaser/hé lộ, thẻ chọn giải (race-card), lockup logo, mã ưu đãi.
  Skill tự chọn ảnh thật, dựng khung content và build HTML (ảnh nhúng base64 chống lỗi cache).
  DỪNG Ở BẢN BUILD — việc đưa lên production do skill `deploy-git-to-vercel` làm (review local → chốt version
  → Git → deploy).
---

# Dựng Landing Page Giải Race Jungle (create-race-homepage) — v7

> **CHUẨN v7 (03/08/2026): SKILL NÀY KHÔNG DEPLOY.** Đầu ra là **bản build đã sẵn sàng** (`site_inline/`). Đưa lên production là việc của skill **`deploy-git-to-vercel`** — cổng golive duy nhất của RJ, với 3 cổng bắt buộc: CEO review local → CEO chốt version `vN.M` → Git deploy. Chưa review + chưa chốt version thì **không có gì được lên production**. Kết thúc skill này bằng cách bàn giao bản build cho `deploy-git-to-vercel` (Bước 5).

> **CHUẨN v6 (21/07/2026): TRACKING BẮT BUỘC 100%.** Mọi landing PHẢI gắn Meta Pixel dùng chung RJ `2459104560989038` + Vercel Web Analytics (xem Bước 4c). Snippet là việc của skill này; bước Enable trên Vercel + verify endpoint 200 là việc của `deploy-git-to-vercel`. Không bàn giao landing thiếu tracking.

> **CHUẨN v5 (công thức "land-story", đọc `references/land-story-sections.md`):** khi CEO muốn landing GIÀU storytelling (như /hagiang, Cúc Phương v5) — không chỉ bán vé mà KỂ câu chuyện vùng đất để tạo khát khao "độc đáo, đáng để quay lại". RESEARCH kiểm chứng (WebSearch + doc RJ, ghi nguồn) rồi chèn xen các section: câu chuyện riêng vùng đất · đặc điểm thiên nhiên · địa hình & kỹ thuật · sứ mệnh/bảo tồn (gắn phí BIB) · vùng đất & con người · thời tiết & không khí lễ hội (vd Noel + pizza 4P's) · ẩm thực · điểm mới cung đường (chỉ điểm CEO xác nhận) · **LÁ THƯ NGỎ 400–500 chữ ký CEO**. Dùng **thẻ icon TO & CUTE** (`.fcard`) — không cần ảnh mới. Giá **2 cột** (Regular gạch → giai đoạn đang bán) + **hook mua sớm** với mốc ngày lấy từ khung Đại lý.

> **CHUẨN v4 (bài học UTHG /hagiang, đọc `references/landing-craft-lessons.md`):** (1) mọi TITLE hướng CTA, gọn–hấp dẫn–đáng khao khát, KHÔNG ẩn dụ tối nghĩa; (2) HỎI CEO duyệt câu chữ TỪNG section, không tự chế hàng loạt; (3) dữ kiện vùng đất kiểm chứng (vd HG = "địa đầu Tổ quốc" ~1.200–1.500m, KHÔNG "nóc nhà"; đèo 1959–65); (4) giá web niêm yết Regular 100% / Noon −12% / Early Bird −25% / Priority −40%, hiển thị "VND ($USD)", KHÁC giá đại lý; (5) gallery 20 ảnh art-layout (10 flycam + 5 KOL trail + 5 không khí); (6) section band ảnh-nền ngắn → thêm thẻ icon kính mờ `.bandcards` cho đủ cao; (7) **test mobile**: thẻ `.hcard.feat img{height:100%}` gây chữ đè ảnh — fix `height:auto;max-height:280px` + `.tx{background:#fff}`; (8) ảnh ngoài: Chrome chặn auto-download & chặn base64 → nhờ CEO tải vào Downloads rồi `cp`, ghi nguồn.

Gói quy trình đã kiểm chứng (case FSP Camp → skypaths.vn; UTCB → ultratrail.vn/caobang; UTHG → ultratrail.vn/hagiang) để biến một brief ngắn ("làm landing bán vé giải X, subdomain Y") thành **trang chủ bán vé hoàn chỉnh, deploy sẵn, tự cập nhật qua Git**.

Triết lý: landing là **trang cuộn dọc hướng chuyển đổi** — mọi khối đẩy về CTA "Đăng ký / Mua vé". Ảnh phải **THẬT, chưa chỉnh sửa, không logo/chữ** (khác ảnh gallery đã gắn logo). Số liệu **chỉ dùng thông tin kiểm chứng được** (không bịa) — theo `references/rules.md` của RJ.

> **Khác với proposal:** proposal (create-sponsor-proposal) = deck riêng cho 1 NHÃN tài trợ, deploy partner.racejungle.com. Landing này = trang CÔNG KHAI bán vé cho RUNNER, deploy subdomain giải (skypaths.vn…), nút mua trỏ product Haravan.

## Đầu ra
1. **Bản build sẵn sàng golive** — `site_inline/index.html` (HTML tự chứa) + `vercel.json`, đã gắn tracking. **Chưa lên production** — bàn giao cho `deploy-git-to-vercel`.
2. **Bộ nguồn local** trong folder giải: `Landing page/` (khung content .md + template + `deploy/` + `deploy_flat/` + `Anh da chon/`), đặt version, không ghi đè (theo quy ước RJ).

---

## Bước 0 — Chốt brief (AskUserQuestion nếu thiếu)
Cần: **giải/camp nào** (+ năm), **subdomain đích** (vd skypaths.vn, utcb.racejungle.com), **link mua vé** (product Haravan `racejungle.com/products/<slug>`), **giá vé công khai**, **mã ưu đãi + thời hạn** (nếu có), **album ảnh** của giải nằm đâu.
Không tự bịa giá/mã/số liệu — thiếu thì hỏi. FAN100=100k từng là suy đoán theo tên → luôn xác nhận con số.

## Bước 1 — Nạp dữ liệu giải (không bịa)
Đọc `references/rules.md` + memory `reference-rj-race-calendar-2026-27` để lấy CHUẨN: ngày, địa điểm, cự ly, gain/loss, đỉnh, đơn vị tổ chức, quy mô. Đọc doc nội dung giải nếu có (vd "RJ - 08 FSP Camp - Noi dung WEB (full, song ngu).md"): mô tả, lịch trình, quyền lợi, cung đường, GPS link, clip YouTube (kênh RJ), FAQ, đồ bắt buộc.

## Bước 2 — CHỌN ẢNH THẬT (quan trọng — xem `references/photo-selection.md`)
- Dựng **contact sheet** từ album ảnh giải (HEIC→JPG), XEM bằng vision, chọn ~10–13 ảnh **cảm xúc mạnh, đúng ngữ cảnh**.
- **Ưu tiên ảnh của người chụp chủ đích** (vd Vàng A Tung) — phân theo EXIF Make/Model để tách cụm máy chụp chủ đích; ảnh **RAW, chưa qua Snapseed/edit, KHÔNG logo/chữ** (loại ảnh gallery đã gắn logo).
- Copy vào `Landing page/Anh da chon/`, đặt tên theo vị trí dùng (01_HERO_…, 05_muavang_…). Xuất preview để CEO duyệt.

## Bước 3 — DỰNG KHUNG CONTENT TRƯỚC (bắt buộc, CEO duyệt rồi mới build)
Theo `references/content-framework-template.md`: viết file .md liệt kê từng khối (top bar ưu đãi → hero → dải số → dẫn chuyện+video → 6 quyền lợi → "dành cho bạn" → gallery → lịch trình → cung đường+GPS → vé bao gồm → đơn vị tổ chức → FAQ → CTA cuối → footer → CTA mobile), mỗi khối ghi **ảnh chỉ định + headline + body + CTA + gợi ý layout**. CEO thường muốn xem khung này trước khi thấy design.
- **Nếu làm bản GIÀU storytelling** (mặc định cho landing chính): thêm bộ section land-story theo `references/land-story-sections.md` (research vùng đất trước, thẻ icon to & cute, tâm thư 400–500 chữ, giá 2 cột + hook mua sớm). CEO có thể uỷ quyền "tự dựng câu chữ trước" — khi đó dựng full copy rồi build luôn, CEO review trên bản live/khung.

## Bước 4 — Build HTML
- Template: `assets/landing-template.html` (placeholder `@@KEY@@` cho ảnh + `@@BUY@@ @@GPX@@ @@FB@@ @@YT@@`; nội dung FSP là VÍ DỤ — sửa copy theo giải).
- Script: `assets/build_landing.py` — sửa CONFIG (map ảnh→key, các text find/replace theo giải), chạy để xuất `deploy/` (index.html + img/).
- Thiết kế: font **Be Vietnam Pro**; màu RJ cam `#E0611C`, xanh `#2E7D32`, kem `#FCEFE3`, mực `#161616`; hero ảnh full + overlay tối; header dính + CTA; thanh CTA dính mobile; mã ưu đãi ở top bar/hero/CTA cuối. Chi tiết: `references/section-spec.md`.
- **Khối chọn giải / thẻ giải** → dùng chuẩn **race-card** (`references/race-card.md`). Nếu là **homepage chuỗi nhiều giải** (1 domain, path /giaiA /giaiB) hoặc trang **teaser/coming-soon** hoặc có **mã ưu đãi/lockup logo/video highlight** → theo `references/homepage-hub.md`.
- **Giá công khai đúng**, KHÔNG lộ giá đại lý. Nút mua → product Haravan.

## Bước 4b — NHÚNG ẢNH BASE64 (bắt buộc, chống lỗi cache ảnh)
Chạy **`assets/inline_build.py`** trên `deploy/` → xuất `site_inline/` (index.html **tự chứa**, ảnh đã base64 + resize) + `vercel.json` (no-store). **Bản LIVE là site_inline, KHÔNG deploy ảnh rời.** Lý do: bài học ultratrail 13/07 — `?v=` cache-bust KHÔNG cứu được máy khách đã cache HTML cũ; base64 mới dứt điểm.

⚠️ **ĐÁNH ĐỔI phải báo CEO:** base64 làm ảnh phình +33% và không cache riêng được → mỗi lượt xem tải lại toàn bộ trang. Đo 03/08/2026: `/hagiang` 6.21 MB, `/caobang` 4.33 MB một lượt — đây là nguyên nhân Vercel Hobby chạm 90.98/100 GB băng thông. **Sau khi inline, luôn đo `ls -lh site_inline/index.html` và báo CEO nếu > 3 MB.** Chi tiết: `deploy-git-to-vercel/references/troubleshooting.md` mục 2 + memory `project-rj-vercel-bandwidth-risk`.

## Bước 4c — GẮN MÃ THEO DÕI (BẮT BUỘC 100% — không có ngoại lệ)
Mọi trang (concept-home + race-home) PHẢI có, chèn ngay trước `</head>` trong builder:
1. **Meta Pixel dùng chung RJ** — ID `2459104560989038`:
```html
<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','2459104560989038');fbq('track','PageView');</script>
<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id=2459104560989038&ev=PageView&noscript=1"/></noscript>
```
2. **Vercel Web Analytics**:
```html
<script>window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments);};</script>
<script defer src="/_vercel/insights/script.js"></script>
```
- Chèn snippet vào **builder** (không chỉ file build) để rebuild sau vẫn giữ. Idempotent: chỉ thêm nếu chưa có `fbevents.js` / `_vercel/insights`.
- Việc **Enable Web Analytics trên Vercel + verify endpoint 200** thuộc `deploy-git-to-vercel` (vì phải bật XONG rồi mới redeploy). Skill này chỉ chịu trách nhiệm có đủ snippet trong HTML.

## Bước 5 — BÀN GIAO cho `deploy-git-to-vercel` (kết thúc skill này)
Skill này **KHÔNG deploy**. Khi bản build xong, gọi skill **`deploy-git-to-vercel`** và bàn giao:
1. Đường dẫn bản build: `…/Landing page/site_inline/index.html` + `vercel.json`.
2. Đích deploy (tra `deploy-git-to-vercel/references/targets.md`): repo + Vercel project + domain/path.
3. **Danh sách thay đổi so với bản đang chạy** — từng dòng một việc, để CEO review.
4. **Dung lượng** `index.html` (báo nếu > 3 MB).
5. **Đề xuất số version `vN.M`** kèm lý do minor/major.

`deploy-git-to-vercel` sẽ lo: CEO review local (ảnh desktop + mobile) → CEO chốt version → commit + tag + push → Vercel auto-build → verify. **Không tự deploy, không tự chốt version, không upload qua GitHub web.**

## Quy tắc bắt buộc
- **TRACKING 100%**: mọi landing PHẢI có Meta Pixel `2459104560989038` + Vercel Web Analytics snippet (Bước 4c). Không bàn giao landing thiếu tracking.
- **Không bịa** số liệu/giá/mã/quyền lợi — thiếu thì hỏi (theo `references/rules.md`).
- Ảnh **thật, raw, không logo/chữ**; ưu tiên tác giả chủ đích.
- **Dựng khung content trước, CEO duyệt**, rồi mới design.
- **Lưu version, không ghi đè**; file cũ move vào "Old + chủ đề" (quy ước RJ).
- **KHÔNG chạm production.** Mọi thứ lên web đi qua `deploy-git-to-vercel`.

## Điều kiện máy chạy skill
Python + PIL (build/inline ảnh). Chrome đăng nhập sẵn nếu cần research ảnh/nội dung. Không cần quyền deploy — việc đó ở `deploy-git-to-vercel`.
