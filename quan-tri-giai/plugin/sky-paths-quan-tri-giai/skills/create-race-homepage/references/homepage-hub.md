# Homepage CHUỖI giải (path-based hub) — case ultratrail.vn

Ngoài landing 1 giải, skill dùng để dựng **1 domain = hub chuỗi giải**, mỗi giải 1 path:
`ultratrail.vn/` (homepage chọn giải) + `ultratrail.vn/caobang` (bán vé) + `ultratrail.vn/hagiang` (teaser).

## Cấu trúc repo (path-based, ảnh nhúng base64)
- Root: `index.html` (homepage) + `vercel.json` (no-store).
- Mỗi giải 1 folder: `caobang/index.html`, `hagiang/index.html`.
- **Ảnh nhúng base64 trong từng index.html** (xem deploy-git-to-vercel/references/troubleshooting.md mục 2) → không có file ảnh rời trên bản live.
- Vercel serve `/caobang/` → `caobang/index.html` tự động (không cần rewrite).

## Homepage (trang gốc)
- **Hero + LOCKUP LOGO** thay vì chữ: tổ hợp **"ULTRA TRAIL by RACE JUNGLE"** = logo giải/chuỗi (bản ngang, PNG trong suốt) + dòng "by" + logo Race Jungle. Trên nền ảnh tối, thêm **viền outline sáng** cho logo nổi: nhiều `drop-shadow(±1px 0 0 #fff…)` 4 hướng + quầng `drop-shadow(0 0 10px rgba(255,255,255,.45))` + bóng đổ tối. Giữ 1 `<h1>` chữ (tagline) cho SEO.
- Logo lấy LOCAL: chuỗi Ultra Trail `RJ Sponsor/_Partner Web/public/assets/trademarks/tm-ultra-trail-ngang.png`; RJ `00 Race Jungle/Logo & Avatar/Logo Race Jungle/logo RJ - 01 FINAL-TRANPERANT-01.png`. Cắt sát lề trong suốt trước khi dùng (alpha getbbox).
- **Khối chọn giải = race-card** (xem `race-card.md`): thẻ trắng, viền accent theo giải, pill tháng/logo/ngày/mô tả/cự ly/badge ITRA·UTMB/số người + **CTA** ("Mua vé →" / "Hé lộ →").
- Dải uy tín cuối (số CHUẨN từ credibility-stats). Nhãn dưới iTRA·UTMB dùng **"Index performance"** (không dùng "chuẩn quốc tế").

## Landing bán vé (path giải đang mở, vd /caobang)
- Giống landing 1 giải đầy đủ (hero → dải số → giới thiệu+video recap → bảng cự ly & giá → gallery "Khoảnh khắc …" → iTRA/UTMB → quyền lợi → FAQ → CTA cuối).
- **Promobar mã ưu đãi kiểu Cúc Phương** (nếu có mã): dải màu accent giải, chữ trắng, **mã trong pill** viền trắng mờ: `🌿 Nhập mã <span class="code">NEWCB15</span> — ưu đãi giảm 15% khi thanh toán · số lượng có hạn`. Đồng bộ mã ở meta description, ghi chú bảng giá, FAQ, CTA cuối.
- Giá bảng = giá giai đoạn thực (Haravan); mã % áp ở checkout — KHÔNG cộng dồn số/không bịa giá sau mã.

## Teaser / coming-soon (path giải sắp mở, vd /hagiang)
- Hero tối (brightness ~.5) + cự ly chủ lực lớn ("ULTRA 125K") + dòng "Bí mật — tiết lộ vài ngày tới" + chips ngày/địa điểm/iTRA·UTMB.
- **Khối mô tả cự ly chủ lực** (đá tai mèo/Mã Pí Lèng/Nho Quế… — chỉ đặc trưng có thật, không bịa số gain/cutoff).
- **Video highlight mùa gần nhất** (YouTube kênh Race Jungle — tìm bằng Chrome, lấy đúng ID official highlight; vd UTHG 2026 `u1jkPDCKmm0`). Nhúng iframe `.video` (padding-bottom 56.25%).
- Khối gallery "Khoảnh khắc …" (ảnh cảnh SẠCH, không watermark/logo giải khác).
- CTA teaser: **"Theo dõi để nhận tin sớm"** → fanpage giải (vd `fb.com/trailhagiang`), KHÔNG phải form/# tạm.

## Cạm bẫy đã gặp (tránh lặp)
- **Nhầm ảnh giữa các giải:** kiểm md5/xem ảnh trước khi gán; ảnh Bản Giốc (Cao Bằng) từng lọt vào hero Hà Giang. Mỗi giải 1 bộ ảnh riêng, verify bằng vision.
- **Watermark baked-in:** ảnh flycam Kho Ảnh thường có logo giải góc phải → trên homepage chuỗi/độ giải khác sẽ lấn; chọn ảnh sạch hoặc crop.
- **Đừng dựa cache-bust `?v=`** để sửa lỗi ảnh cho khách — luôn nhúng base64 (deploy-git-to-vercel/references/troubleshooting.md mục 2).
