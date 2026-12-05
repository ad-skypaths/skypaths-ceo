# Bài học craft landing (đúc từ UTHG /hagiang, 07/2026)

Áp dụng cho MỌI landing giải RJ. Đọc cùng `land-story-sections.md` + `rules.md`.

## 1. TITLE mọi section — hướng CTA
Tiêu đề phải **gọn, hấp dẫn, đáng khao khát, đẩy dần về hành động (đăng ký)** — KHÔNG ẩn dụ tối nghĩa.
- ❌ "Những con đèo mà con đường chỉ dám mơ" (tối nghĩa)
- ✅ "Cung trail đá vôi độc nhất Việt Nam" / "Chọn cự ly — giữ giá Early Bird" / "Ghi điểm iTRA & UTMB Index ngay giải này" / "Đến vì giải, ở lại vì cao nguyên"
Rà soát cả trang 1 vòng title trước khi chạy ads. Song ngữ EN+VN cùng phong cách.

## 2. HỎI CEO duyệt câu chữ TỪNG section — không tự chế hàng loạt
Bản tự viết đầu tiên hay bị chê "câu chữ quá dở". Với mỗi section: trình **audit bảng câu chữ hiện tại + đề xuất mới** cho CEO chọn/sửa, rồi mới deploy. (memory [[feedback-rj-landing-section-highlight]], [[feedback-rj-hagiang-facts-copy]])

## 3. DỮ KIỆN vùng đất — kiểm chứng, không bịa
Sai điển hình đã mắc ở Hà Giang: "nóc nhà VN" (sai — đó là Fansipan; HG là **địa đầu Tổ quốc**, cao ~1.200–1.500m), "đèo xây 65 năm" (đúng: **1959–1965, ~6 năm**), Lũng Cú = **điểm cực Bắc** (không nói "đỉnh/cao nhất"). Tuổi geopark: dùng con số CEO chốt (HG >200 triệu năm; số chính thức UNESCO ~550tr — hỏi nếu lệch). Nếu không chắc → hỏi/bỏ.

## 4. GIÁ web niêm yết (KHÁC giá đại lý)
Công thức mốc giá web: **Regular = 100% · Noon = −12% · Early Bird = −25% · (Priority = −40% nếu có)**. Lấy giá niêm yết chính thức của giải, KHÔNG lấy giá đại lý (sai). Hiển thị "VND ($USD)" (tỉ giá ~26.000), không ký hiệu ₫. Vd UTHG 125KM regular 6.900.000 → Noon 6.072.000 → EB 5.175.000.

## 5. GALLERY 20 ảnh art-layout, ảnh lớn
Bố cục masonry `.art{columns:3}` (mobile 2). Cơ cấu ảnh ấn tượng đa dạng: **10 flycam hùng vĩ** (sông+cầu, gorge, vách đá, chóp karst, bình minh/hoàng hôn, ruộng bậc thang, runner trên sống núi, đèo uốn lượn) + **5 KOL chạy trail có mặt** (lấy từ Kho ảnh `UTHG2026 Highlights/UTHG2026 KOLs/<tên>`) + **5 không khí** (xuất phát đêm, cổng finish, đèn pin, bục cổ vũ — có trong folder Flycam & Lễ Bế Mạc). Chọn qua contact sheet (thumbnail nhỏ trước, tránh montage tràn cache: resize PIL 300px rồi mới montage).

## 6. SECTION band (ảnh nền full) phải đủ CAO
Section dùng `background-image` mà nội dung quá ngắn → ảnh nền bị cắt. Thêm hàng **thẻ icon kính mờ** để dàn nội dung + kéo cao section:
```css
.bandcards{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:26px}
@media(max-width:820px){.bandcards{grid-template-columns:repeat(2,1fr)}}
.bcard{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.28);border-radius:14px;padding:16px 14px}
.bcard .ic{font-size:24px}.bcard b{display:block;color:#fff;margin-top:8px;line-height:1.35}
```

## 7. LỖI MOBILE thẻ featured (ảnh + chữ) — PHẢI test mobile
Thẻ `.hcard.feat` (grid ảnh|chữ) với `img{height:100%}` → trên mobile (1 cột) ảnh tràn full ô, **chữ đè lên ảnh (chìm)**. Fix bắt buộc trong media query mobile:
```css
@media(max-width:820px){.hcard.feat{grid-template-columns:1fr}.hcard.feat img{height:auto;max-height:280px;min-height:0}.hcard.feat .tx{background:#fff}}
```
→ Luôn resize cửa sổ ~402px kiểm mobile trước khi báo xong.

## 8. TÂM THƯ (section bảo tồn/kêu gọi)
Có thể trình 1 section dạng thư ngỏ ký tên CEO (Đặng Đức — Race Jungle): nhiều đoạn ngắn, giãn cách gấp đôi (`margin:0 0 2em;line-height:1.9`), max-width ~780px, kết bằng CTA đăng ký.

## 9. ẢNH NGOÀI (internet) — quy trình & bản quyền
- Base64 nhúng hết. Ảnh RJ sở hữu (Kho ảnh) ưu tiên; ảnh ngoài chỉ khi CEO duyệt, **ghi nguồn** ("Ảnh: Internet / motogo.vn", "CC BY-SA … / Wikimedia").
- Nguồn CC: Wikimedia Commons API (`action=query&generator=search&gsrnamespace=6&prop=imageinfo`). Kiểm giấy phép + XEM ảnh trước (nhiều ảnh CC tối/nghiệp dư → không đạt chuẩn ads).
- **TẢI ẢNH: Chrome CHẶN auto-download & hệ thống CHẶN trả base64.** → Nhờ CEO tải thẳng vào ~/Downloads rồi Claude `cp` vào hg_src. (Fetch trong trang chỉ same-origin; CORS chặn cross-origin.)

## 10. DEPLOY — KHÔNG còn thuộc skill này (từ 03/08/2026)
⛔ **Cách cũ đã BỎ:** upload qua GitHub web `…/upload/main/<giai>` + click "Commit changes". Không dùng nữa.

✅ **Cách hiện hành:** bàn giao bản build cho skill **`deploy-git-to-vercel`** — 3 cổng bắt buộc: CEO review local → CEO chốt version `vN.M` → `git commit` + `git tag` + `git push` (Vercel git-connected auto-build). Đọc `deploy-git-to-vercel/SKILL.md`.

**Kinh nghiệm verify vẫn còn giá trị (deploy-git-to-vercel làm):**
- Verify từ **tab cùng origin**: `fetch('/<giai>/?v='+Date.now(),{cache:'no-store'})` — CORS chặn cross-origin.
- Screenshot sau deploy phải **navigate/reload lại**, DOM cũ còn cache.
- Vercel build landing tĩnh ~30–40s.
- Trang 5–6 MB chạy được nhưng **ngốn băng thông** — nén gallery nếu cần. Xem `deploy-git-to-vercel/references/troubleshooting.md` mục 2 + memory `project-rj-vercel-bandwidth-risk`.
