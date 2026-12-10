---
name: sky-dung-landing-page-giai
description: Dựng LANDING PAGE (trang bán vé) cho MỘT giải chạy / trại chạy (camp) Race Jungle — trang HTML tự chứa hướng chuyển đổi (ảnh đầu trang lớn, nút kêu gọi mua vé, mã ưu đãi, lịch trình, cung đường, quyền lợi, câu hỏi thường gặp), deploy qua Git lên tên miền phụ riêng (ví dụ skypaths.vn). Dùng skill này BẤT CỨ KHI NÀO người dùng muốn làm "landing page / trang chủ / homepage / trang bán vé / microsite" cho một giải hoặc trại chạy (ví dụ "làm landing cho FSP Camp", "dựng trang bán vé UTCB", "trang chủ Cúc Phương"), kể cả khi chỉ nói tên giải + tên miền phụ. Gồm cả TRANG CHỦ CHUỖI nhiều giải trên 1 tên miền (chia theo đường dẫn con, ví dụ ultratrail.vn + /caobang), trang hé lộ, thẻ chọn giải (race-card), cụm logo ghép. Song song create-sponsor-proposal (hồ sơ đề xuất cho NHÃN HÀNG); skill này là trang CÔNG KHAI bán vé cho VẬN ĐỘNG VIÊN. Tự chọn ảnh thật, dựng khung nội dung, dựng HTML (ảnh nhúng base64). DỪNG Ở BẢN DỰNG — đưa lên bản chạy thật do skill deploy-git-to-vercel làm.
---

# Dựng Landing Page Giải Race Jungle (sky-dung-landing-page-giai) — v7

> **CHUẨN v7 (03/08/2026): SKILL NÀY KHÔNG DEPLOY.** Đầu ra là **bản dựng đã sẵn sàng** (`site_inline/`). Đưa lên bản chạy thật là việc của skill **`deploy-git-to-vercel`** — cổng đưa lên chạy thật duy nhất của RJ, với 3 cổng bắt buộc: CEO soát trên máy → CEO chốt phiên bản `vN.M` → deploy qua Git. Chưa soát + chưa chốt phiên bản thì **không có gì được lên bản chạy thật**. Kết thúc skill này bằng cách bàn giao bản dựng cho `deploy-git-to-vercel` (Bước 5).

> **CHUẨN v6 (21/07/2026): ĐO LƯỜNG BẮT BUỘC 100%.** Mọi landing PHẢI gắn Meta Pixel dùng chung RJ `2459104560989038` + Vercel Web Analytics (xem Bước 4c). Đoạn mã là việc của skill này; bước bật trên Vercel + kiểm đường dẫn API trả 200 là việc của `deploy-git-to-vercel`. Không bàn giao landing thiếu đo lường.

> **CHUẨN v5 (công thức "land-story", đọc `references/land-story-sections.md`):** khi CEO muốn landing GIÀU tính kể chuyện (như /hagiang, Cúc Phương v5) — không chỉ bán vé mà KỂ câu chuyện vùng đất để tạo khát khao "độc đáo, đáng để quay lại". TÌM HIỂU có kiểm chứng (WebSearch + tài liệu RJ, ghi nguồn) rồi chèn xen các phần: câu chuyện riêng vùng đất · đặc điểm thiên nhiên · địa hình & kỹ thuật · sứ mệnh/bảo tồn (gắn phí BIB) · vùng đất & con người · thời tiết & không khí lễ hội (ví dụ Noel + pizza 4P's) · ẩm thực · điểm mới cung đường (chỉ điểm CEO xác nhận) · **LÁ THƯ NGỎ 400–500 chữ ký CEO**. Dùng **thẻ biểu tượng TO & DỄ THƯƠNG** (`.fcard`) — không cần ảnh mới. Giá **2 cột** (giá Regular gạch → giai đoạn đang bán) + **câu móc mua sớm** với mốc ngày lấy từ khung Đại lý.

> **CHUẨN v4 (bài học UTHG /hagiang, đọc `references/landing-craft-lessons.md`):** (1) mọi TIÊU ĐỀ hướng về nút kêu gọi, gọn–hấp dẫn–đáng khao khát, KHÔNG ẩn dụ tối nghĩa; (2) HỎI CEO duyệt câu chữ TỪNG phần, không tự chế hàng loạt; (3) dữ kiện vùng đất kiểm chứng (ví dụ Hà Giang = "địa đầu Tổ quốc" ~1.200–1.500m, KHÔNG "nóc nhà"; đèo 1959–65); (4) giá web niêm yết Regular 100% / Noon −12% / Early Bird −25% / Priority −40%, hiển thị "VND ($USD)", KHÁC giá đại lý; (5) bộ ảnh 20 ảnh bố cục nghệ thuật (10 flycam + 5 KOL chạy trail + 5 không khí); (6) phần dải ảnh nền mà ngắn → thêm thẻ biểu tượng kính mờ `.bandcards` cho đủ cao; (7) **thử trên điện thoại**: thẻ `.hcard.feat img{height:100%}` gây chữ đè ảnh — sửa `height:auto;max-height:280px` + `.tx{background:#fff}`; (8) ảnh ngoài: Chrome chặn tự tải về & chặn base64 → nhờ CEO tải vào Downloads rồi `cp`, ghi nguồn.

Gói quy trình đã kiểm chứng (trường hợp FSP Camp → skypaths.vn; UTCB → ultratrail.vn/caobang; UTHG → ultratrail.vn/hagiang) để biến một yêu cầu ngắn ("làm landing bán vé giải X, tên miền phụ Y") thành **trang chủ bán vé hoàn chỉnh, deploy sẵn, tự cập nhật qua Git**.

Triết lý: landing là **trang cuộn dọc hướng chuyển đổi** — mọi khối đẩy về nút kêu gọi "Đăng ký / Mua vé". Ảnh phải **THẬT, chưa chỉnh sửa, không logo/chữ** (khác ảnh bộ ảnh đã gắn logo). Số liệu **chỉ dùng thông tin kiểm chứng được** (không bịa) — theo `references/rules.md` của RJ.

> **Khác với hồ sơ đề xuất:** hồ sơ đề xuất (create-sponsor-proposal) = bộ trình chiếu riêng cho 1 NHÃN HÀNG tài trợ, deploy partner.racejungle.com. Landing này = trang CÔNG KHAI bán vé cho VẬN ĐỘNG VIÊN, deploy lên tên miền phụ của giải (skypaths.vn…), nút mua trỏ sản phẩm Haravan.

## Đầu ra
1. **Bản dựng sẵn sàng đưa lên chạy thật** — `site_inline/index.html` (HTML tự chứa) + `vercel.json`, đã gắn đo lường. **Chưa lên bản chạy thật** — bàn giao cho `deploy-git-to-vercel`.
2. **Bộ nguồn trên máy** trong thư mục giải: `Landing page/` (khung nội dung .md + khuôn mẫu + `deploy/` + `deploy_flat/` + `Anh da chon/`), đặt phiên bản, không ghi đè (theo quy ước RJ).

---

## Bước 0 — Chốt yêu cầu (AskUserQuestion nếu thiếu)
Cần: **giải/trại chạy nào** (+ năm), **tên miền phụ đích** (ví dụ skypaths.vn, utcb.racejungle.com), **đường dẫn mua vé** (sản phẩm Haravan của cửa hàng bán giải đó: `racejungle.com/products/<slug>`, hoặc `skypaths.vn/products/<slug>` với các giải Sky Paths như UTHG2027; hỏi nếu chưa rõ. Sửa nội dung trang sản phẩm: skill `sky-sua-trang-ban-ve-haravan`), **giá vé công khai**, **mã ưu đãi + thời hạn** (nếu có), **album ảnh** của giải nằm đâu.
Không tự bịa giá/mã/số liệu — thiếu thì hỏi. FAN100=100k từng là suy đoán theo tên → luôn xác nhận con số.

## Bước 1 — Nạp dữ liệu giải (không bịa)
Đọc `references/rules.md` + bộ nhớ `reference-rj-race-calendar-2026-27` để lấy CHUẨN: ngày, địa điểm, cự ly, độ cao leo/xuống, đỉnh, đơn vị tổ chức, quy mô. Đọc tài liệu nội dung giải nếu có (ví dụ "RJ - 08 FSP Camp - Noi dung WEB (full, song ngu).md"): mô tả, lịch trình, quyền lợi, cung đường, đường dẫn GPS, clip YouTube (kênh RJ), câu hỏi thường gặp, đồ bắt buộc.

## Bước 2 — CHỌN ẢNH THẬT (quan trọng — xem `references/photo-selection.md`)
- Dựng **tờ ảnh thu nhỏ** từ album ảnh giải (HEIC→JPG), XEM bằng khả năng nhìn ảnh, chọn ~10–13 ảnh **cảm xúc mạnh, đúng ngữ cảnh**.
- **Ưu tiên ảnh của người chụp chủ đích** (ví dụ Vàng A Tung) — phân theo EXIF Make/Model để tách cụm máy chụp chủ đích; ảnh **RAW, chưa qua Snapseed/chỉnh sửa, KHÔNG logo/chữ** (loại ảnh bộ ảnh đã gắn logo).
- Chép vào `Landing page/Anh da chon/`, đặt tên theo vị trí dùng (01_HERO_…, 05_muavang_…). Xuất bản xem trước để CEO duyệt.

## Bước 3 — DỰNG KHUNG NỘI DUNG TRƯỚC (bắt buộc, CEO duyệt rồi mới dựng)
Theo `references/content-framework-template.md`: viết tệp .md liệt kê từng khối (thanh ưu đãi trên cùng → ảnh đầu trang → dải số → dẫn chuyện+video → 6 quyền lợi → "dành cho bạn" → bộ ảnh → lịch trình → cung đường+GPS → vé bao gồm → đơn vị tổ chức → câu hỏi thường gặp → nút kêu gọi cuối → chân trang → nút kêu gọi trên điện thoại), mỗi khối ghi **ảnh chỉ định + tiêu đề + thân bài + nút kêu gọi + gợi ý layout**. CEO thường muốn xem khung này trước khi thấy thiết kế.
- **Nếu làm bản GIÀU tính kể chuyện** (mặc định cho landing chính): thêm bộ phần land-story theo `references/land-story-sections.md` (tìm hiểu vùng đất trước, thẻ biểu tượng to & dễ thương, tâm thư 400–500 chữ, giá 2 cột + câu móc mua sớm). CEO có thể uỷ quyền "tự dựng câu chữ trước" — khi đó dựng đủ câu chữ rồi dựng trang luôn, CEO soát trên bản đang chạy/khung.

## Bước 4 — Dựng HTML
- Khuôn mẫu: `assets/landing-template.html` (ô thay thế `@@KEY@@` cho ảnh + `@@BUY@@ @@GPX@@ @@FB@@ @@YT@@`; nội dung FSP là VÍ DỤ — sửa câu chữ theo giải).
- Script: `assets/build_landing.py` — sửa CONFIG (gán ảnh→khoá, các đoạn chữ tìm/thay theo giải), chạy để xuất `deploy/` (index.html + img/).
- Thiết kế: phông **Be Vietnam Pro**; màu RJ cam `#E0611C`, xanh `#2E7D32`, kem `#FCEFE3`, mực `#161616`; ảnh đầu trang tràn khung + lớp phủ tối; đầu trang dính + nút kêu gọi; thanh nút kêu gọi dính trên điện thoại; mã ưu đãi ở thanh trên cùng/ảnh đầu trang/nút kêu gọi cuối. Chi tiết: `references/section-spec.md`.
- **Khối chọn giải / thẻ giải** → dùng chuẩn **race-card** (`references/race-card.md`). Nếu là **trang chủ chuỗi nhiều giải** (1 tên miền, đường dẫn con /giaiA /giaiB) hoặc trang **hé lộ/sắp mở** hoặc có **mã ưu đãi/cụm logo ghép/video nổi bật** → theo `references/homepage-hub.md`.
- **Giá công khai đúng**, KHÔNG lộ giá đại lý. Nút mua → sản phẩm Haravan.

## Bước 4b — NHÚNG ẢNH BASE64 (bắt buộc, chống lỗi bộ nhớ đệm ảnh)
Chạy **`assets/inline_build.py`** trên `deploy/` → xuất `site_inline/` (index.html **tự chứa**, ảnh đã base64 + thu nhỏ) + `vercel.json` (no-store). **Bản đang chạy là site_inline, KHÔNG deploy ảnh rời.** Lý do: bài học ultratrail 13/07 — phá bộ nhớ đệm bằng `?v=` KHÔNG cứu được máy khách đã lưu đệm HTML cũ; base64 mới dứt điểm.

⚠️ **ĐÁNH ĐỔI phải báo CEO:** base64 làm ảnh phình +33% và không lưu đệm riêng được → mỗi lượt xem tải lại toàn bộ trang. Đo 03/08/2026: `/hagiang` 6.21 MB, `/caobang` 4.33 MB một lượt — đây là nguyên nhân gói Vercel Hobby chạm 90.98/100 GB băng thông. **Sau khi nhúng, luôn đo `ls -lh site_inline/index.html` và báo CEO nếu > 3 MB.** Chi tiết: `deploy-git-to-vercel/references/troubleshooting.md` mục 2 + bộ nhớ `project-rj-vercel-bandwidth-risk`.

## Bước 4c — GẮN MÃ THEO DÕI (BẮT BUỘC 100% — không có ngoại lệ)
Mọi trang (trang chủ chuỗi + trang giải) PHẢI có, chèn ngay trước `</head>` trong bộ dựng:
1. **Meta Pixel dùng chung RJ** — mã số `2459104560989038`:
```html
<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','2459104560989038');fbq('track','PageView');</script>
<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id=2459104560989038&ev=PageView&noscript=1"/></noscript>
```
2. **Vercel Web Analytics**:
```html
<script>window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments);};</script>
<script defer src="/_vercel/insights/script.js"></script>
```
- Chèn đoạn mã vào **bộ dựng** (không chỉ tệp đã dựng) để dựng lại sau vẫn giữ. Chạy lại không bị trùng: chỉ thêm nếu chưa có `fbevents.js` / `_vercel/insights`.
- Việc **bật Web Analytics trên Vercel + kiểm đường dẫn API trả 200** thuộc `deploy-git-to-vercel` (vì phải bật XONG rồi mới deploy lại). Skill này chỉ chịu trách nhiệm có đủ đoạn mã trong HTML.

## Bước 5 — BÀN GIAO cho `deploy-git-to-vercel` (kết thúc skill này)
Skill này **KHÔNG deploy**. Khi bản dựng xong, gọi skill **`deploy-git-to-vercel`** và bàn giao:
1. Đường dẫn bản dựng: `…/Landing page/site_inline/index.html` + `vercel.json`.
2. Đích deploy (tra `deploy-git-to-vercel/references/targets.md`): kho + dự án Vercel + tên miền/đường dẫn.
3. **Danh sách thay đổi so với bản đang chạy** — mỗi dòng một việc, để CEO soát.
4. **Dung lượng** `index.html` (báo nếu > 3 MB).
5. **Đề xuất số phiên bản `vN.M`** kèm lý do đổi nhỏ/đổi lớn.

`deploy-git-to-vercel` sẽ lo: CEO soát trên máy (ảnh máy tính + điện thoại) → CEO chốt phiên bản → lưu + gắn thẻ + đẩy lên → Vercel tự dựng → kiểm. **Không tự deploy, không tự chốt phiên bản, không tải lên qua GitHub bản web.**

## Quy tắc bắt buộc
- **ĐO LƯỜNG 100%**: mọi landing PHẢI có đoạn mã Meta Pixel `2459104560989038` + Vercel Web Analytics (Bước 4c). Không bàn giao landing thiếu đo lường.
- **Không bịa** số liệu/giá/mã/quyền lợi — thiếu thì hỏi (theo `references/rules.md`).
- Ảnh **thật, gốc, không logo/chữ**; ưu tiên tác giả chủ đích.
- **Dựng khung nội dung trước, CEO duyệt**, rồi mới thiết kế.
- **Lưu phiên bản, không ghi đè**; tệp cũ chuyển vào "Old + chủ đề" (quy ước RJ).
- **KHÔNG chạm bản chạy thật.** Mọi thứ lên web đi qua `deploy-git-to-vercel`.

## Điều kiện máy chạy skill
Python + PIL (dựng/nhúng ảnh). Chrome đăng nhập sẵn nếu cần tìm ảnh/nội dung. Không cần quyền deploy — việc đó ở `deploy-git-to-vercel`.
