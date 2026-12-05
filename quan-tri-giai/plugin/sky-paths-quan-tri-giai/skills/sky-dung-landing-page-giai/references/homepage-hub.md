# Trang chủ CHUỖI giải (chia theo đường dẫn con) — trường hợp ultratrail.vn

Ngoài landing 1 giải, skill dùng để dựng **1 tên miền = trang trung tâm của chuỗi giải**, mỗi giải 1 đường dẫn con:
`ultratrail.vn/` (trang chủ chọn giải) + `ultratrail.vn/caobang` (bán vé) + `ultratrail.vn/hagiang` (hé lộ).

## Cấu trúc kho (chia theo đường dẫn con, ảnh nhúng base64)
- Gốc: `index.html` (trang chủ) + `vercel.json` (no-store).
- Mỗi giải 1 thư mục: `caobang/index.html`, `hagiang/index.html`.
- **Ảnh nhúng base64 trong từng index.html** (xem deploy-git-to-vercel/references/troubleshooting.md mục 2) → không có tệp ảnh rời trên bản đang chạy.
- Vercel tự phục vụ `/caobang/` → `caobang/index.html` (không cần cấu hình chuyển hướng).

## Trang chủ (trang gốc)
- **Ảnh đầu trang + CỤM LOGO GHÉP** thay vì chữ: tổ hợp **"ULTRA TRAIL by RACE JUNGLE"** = logo giải/chuỗi (bản ngang, PNG trong suốt) + dòng "by" + logo Race Jungle. Trên nền ảnh tối, thêm **viền sáng** cho logo nổi: nhiều `drop-shadow(±1px 0 0 #fff…)` 4 hướng + quầng `drop-shadow(0 0 10px rgba(255,255,255,.45))` + bóng đổ tối. Giữ 1 `<h1>` chữ (khẩu hiệu) cho tìm kiếm (SEO).
- Logo lấy TRÊN MÁY: chuỗi Ultra Trail `RJ Sponsor/_Partner Web/public/assets/trademarks/tm-ultra-trail-ngang.png`; RJ `00 Race Jungle/Logo & Avatar/Logo Race Jungle/logo RJ - 01 FINAL-TRANPERANT-01.png`. Cắt sát lề trong suốt trước khi dùng (alpha getbbox).
- **Khối chọn giải = race-card** (xem `race-card.md`): thẻ trắng, viền màu nhấn theo giải, nhãn tháng/logo/ngày/mô tả/cự ly/huy hiệu ITRA·UTMB/số người + **nút kêu gọi** ("Mua vé →" / "Hé lộ →").
- Dải uy tín cuối (số CHUẨN từ credibility-stats). Nhãn dưới iTRA·UTMB dùng **"Index performance"** (không dùng "chuẩn quốc tế").

## Landing bán vé (đường dẫn giải đang mở, ví dụ /caobang)
- Giống landing 1 giải đầy đủ (ảnh đầu trang → dải số → giới thiệu+video tổng kết → bảng cự ly & giá → bộ ảnh "Khoảnh khắc …" → iTRA/UTMB → quyền lợi → câu hỏi thường gặp → nút kêu gọi cuối).
- **Thanh mã ưu đãi kiểu Cúc Phương** (nếu có mã): dải màu nhấn của giải, chữ trắng, **mã trong nhãn bo tròn** viền trắng mờ: `🌿 Nhập mã <span class="code">NEWCB15</span> — ưu đãi giảm 15% khi thanh toán · số lượng có hạn`. Đồng bộ mã ở mô tả meta, ghi chú bảng giá, câu hỏi thường gặp, nút kêu gọi cuối.
- Giá bảng = giá giai đoạn thực (Haravan); mã % áp ở bước thanh toán — KHÔNG cộng dồn số/không bịa giá sau mã.

## Trang hé lộ / sắp mở (đường dẫn giải sắp mở, ví dụ /hagiang)
- Ảnh đầu trang tối (độ sáng ~.5) + cự ly chủ lực lớn ("ULTRA 125K") + dòng "Bí mật — tiết lộ vài ngày tới" + nhãn nhỏ ngày/địa điểm/iTRA·UTMB.
- **Khối mô tả cự ly chủ lực** (đá tai mèo/Mã Pí Lèng/Nho Quế… — chỉ đặc trưng có thật, không bịa số độ cao leo/giờ cắt).
- **Video nổi bật mùa gần nhất** (YouTube kênh Race Jungle — tìm bằng Chrome, lấy đúng mã số video nổi bật chính thức; ví dụ UTHG 2026 `u1jkPDCKmm0`). Nhúng iframe `.video` (padding-bottom 56.25%).
- Khối bộ ảnh "Khoảnh khắc …" (ảnh cảnh SẠCH, không dấu chìm/logo giải khác).
- Nút kêu gọi trang hé lộ: **"Theo dõi để nhận tin sớm"** → trang Facebook của giải (ví dụ `fb.com/trailhagiang`), KHÔNG phải biểu mẫu/# tạm.

## Cạm bẫy đã gặp (tránh lặp)
- **Nhầm ảnh giữa các giải:** kiểm md5/xem ảnh trước khi gán; ảnh Bản Giốc (Cao Bằng) từng lọt vào ảnh đầu trang Hà Giang. Mỗi giải 1 bộ ảnh riêng, kiểm bằng mắt.
- **Dấu chìm in sẵn trong ảnh:** ảnh flycam Kho Ảnh thường có logo giải góc phải → trên trang chủ chuỗi/độ giải khác sẽ lấn; chọn ảnh sạch hoặc cắt.
- **Đừng dựa vào phá bộ nhớ đệm `?v=`** để sửa lỗi ảnh cho khách — luôn nhúng base64 (deploy-git-to-vercel/references/troubleshooting.md mục 2).
