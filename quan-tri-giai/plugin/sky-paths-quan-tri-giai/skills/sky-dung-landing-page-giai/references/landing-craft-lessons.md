# Bài học làm landing (đúc từ UTHG /hagiang, 07/2026)

Áp dụng cho MỌI landing giải RJ. Đọc cùng `land-story-sections.md` + `rules.md`.

## 1. TIÊU ĐỀ mọi phần — hướng về nút kêu gọi
Tiêu đề phải **gọn, hấp dẫn, đáng khao khát, đẩy dần về hành động (đăng ký)** — KHÔNG ẩn dụ tối nghĩa.
- ❌ "Những con đèo mà con đường chỉ dám mơ" (tối nghĩa)
- ✅ "Cung trail đá vôi độc nhất Việt Nam" / "Chọn cự ly — giữ giá Early Bird" / "Ghi điểm iTRA & UTMB Index ngay giải này" / "Đến vì giải, ở lại vì cao nguyên"
Rà soát cả trang 1 vòng tiêu đề trước khi chạy quảng cáo. Song ngữ Anh+Việt cùng phong cách.

## 2. HỎI CEO duyệt câu chữ TỪNG phần — không tự chế hàng loạt
Bản tự viết đầu tiên hay bị chê "câu chữ quá dở". Với mỗi phần: trình **bảng rà câu chữ hiện tại + đề xuất mới** cho CEO chọn/sửa, rồi mới deploy. (bộ nhớ [[feedback-rj-landing-section-highlight]], [[feedback-rj-hagiang-facts-copy]])

## 3. DỮ KIỆN vùng đất — kiểm chứng, không bịa
Sai điển hình đã mắc ở Hà Giang: "nóc nhà VN" (sai — đó là Fansipan; Hà Giang là **địa đầu Tổ quốc**, cao ~1.200–1.500m), "đèo xây 65 năm" (đúng: **1959–1965, ~6 năm**), Lũng Cú = **điểm cực Bắc** (không nói "đỉnh/cao nhất"). Tuổi công viên địa chất: dùng con số CEO chốt (Hà Giang >200 triệu năm; số chính thức UNESCO ~550tr — hỏi nếu lệch). Nếu không chắc → hỏi/bỏ.

## 4. GIÁ web niêm yết (KHÁC giá đại lý)
Công thức mốc giá web: **Regular = 100% · Noon = −12% · Early Bird = −25% · (Priority = −40% nếu có)**. Lấy giá niêm yết chính thức của giải, KHÔNG lấy giá đại lý (sai). Hiển thị "VND ($USD)" (tỉ giá ~26.000), không ký hiệu ₫. Ví dụ UTHG 125KM giá Regular 6.900.000 → Noon 6.072.000 → Early Bird 5.175.000.

## 5. BỘ ẢNH 20 ảnh bố cục nghệ thuật, ảnh lớn
Bố cục xếp gạch so le `.art{columns:3}` (điện thoại 2). Cơ cấu ảnh ấn tượng đa dạng: **10 flycam hùng vĩ** (sông+cầu, hẻm vực, vách đá, chóp karst, bình minh/hoàng hôn, ruộng bậc thang, vận động viên trên sống núi, đèo uốn lượn) + **5 KOL chạy trail có mặt** (lấy từ Kho ảnh `UTHG2026 Highlights/UTHG2026 KOLs/<tên>`) + **5 không khí** (xuất phát đêm, cổng đích, đèn pin, bục cổ vũ — có trong thư mục Flycam & Lễ Bế Mạc). Chọn qua tờ ảnh thu nhỏ (ảnh nhỏ trước, tránh ghép ảnh tràn bộ nhớ đệm: thu nhỏ bằng PIL 300px rồi mới ghép).

## 6. PHẦN dải ảnh (ảnh nền tràn khung) phải đủ CAO
Phần dùng `background-image` mà nội dung quá ngắn → ảnh nền bị cắt. Thêm hàng **thẻ biểu tượng kính mờ** để dàn nội dung + kéo cao phần đó:
```css
.bandcards{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:26px}
@media(max-width:820px){.bandcards{grid-template-columns:repeat(2,1fr)}}
.bcard{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.28);border-radius:14px;padding:16px 14px}
.bcard .ic{font-size:24px}.bcard b{display:block;color:#fff;margin-top:8px;line-height:1.35}
```

## 7. LỖI ĐIỆN THOẠI ở thẻ nổi bật (ảnh + chữ) — PHẢI thử trên điện thoại
Thẻ `.hcard.feat` (lưới ảnh|chữ) với `img{height:100%}` → trên điện thoại (1 cột) ảnh tràn hết ô, **chữ đè lên ảnh (chìm)**. Sửa bắt buộc trong khối @media cho điện thoại:
```css
@media(max-width:820px){.hcard.feat{grid-template-columns:1fr}.hcard.feat img{height:auto;max-height:280px;min-height:0}.hcard.feat .tx{background:#fff}}
```
→ Luôn thu cửa sổ ~402px để kiểm giao diện điện thoại trước khi báo xong.

## 8. TÂM THƯ (phần bảo tồn/kêu gọi)
Có thể trình 1 phần dạng thư ngỏ ký tên CEO (Đặng Đức — Race Jungle): nhiều đoạn ngắn, giãn cách gấp đôi (`margin:0 0 2em;line-height:1.9`), rộng tối đa ~780px, kết bằng nút kêu gọi đăng ký.

## 9. ẢNH NGOÀI (internet) — quy trình & bản quyền
- Nhúng base64 hết. Ưu tiên ảnh RJ sở hữu (Kho ảnh); ảnh ngoài chỉ khi CEO duyệt, **ghi nguồn** ("Ảnh: Internet / motogo.vn", "CC BY-SA … / Wikimedia").
- Nguồn giấy phép CC: API của Wikimedia Commons (`action=query&generator=search&gsrnamespace=6&prop=imageinfo`). Kiểm giấy phép + XEM ảnh trước (nhiều ảnh CC tối/nghiệp dư → không đạt chuẩn quảng cáo).
- **TẢI ẢNH: Chrome CHẶN tự tải về & hệ thống CHẶN trả base64.** → Nhờ CEO tải thẳng vào ~/Downloads rồi Claude `cp` vào hg_src. (Lệnh fetch trong trang chỉ chạy cùng nguồn; CORS chặn khác nguồn.)

## 10. DEPLOY — KHÔNG còn thuộc skill này (từ 03/08/2026)
⛔ **Cách cũ đã BỎ:** tải lên qua GitHub bản web `…/upload/main/<giai>` + bấm "Commit changes". Không dùng nữa.

✅ **Cách hiện hành:** bàn giao bản dựng cho skill **`deploy-git-to-vercel`** — 3 cổng bắt buộc: CEO soát trên máy → CEO chốt phiên bản `vN.M` → `git commit` + `git tag` + `git push` (Vercel nối Git tự dựng). Đọc `deploy-git-to-vercel/SKILL.md`.

**Kinh nghiệm kiểm vẫn còn giá trị (deploy-git-to-vercel làm):**
- Kiểm từ **tab cùng nguồn**: `fetch('/<giai>/?v='+Date.now(),{cache:'no-store'})` — CORS chặn khác nguồn.
- Chụp màn hình sau deploy phải **mở lại/tải lại trang**, DOM cũ còn lưu đệm.
- Vercel dựng landing tĩnh ~30–40 giây.
- Trang 5–6 MB chạy được nhưng **ngốn băng thông** — nén bộ ảnh nếu cần. Xem `deploy-git-to-vercel/references/troubleshooting.md` mục 2 + bộ nhớ `project-rj-vercel-bandwidth-risk`.
