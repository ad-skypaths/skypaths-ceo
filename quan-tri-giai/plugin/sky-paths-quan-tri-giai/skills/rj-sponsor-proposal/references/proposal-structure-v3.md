# Khung PROPOSAL v3.1 — trộn trang partner vào đề xuất từng nhãn

Trộn các màn NĂNG LỰC của trang `partner.racejungle.com` (giữ GIỐNG HỆT) vào bản đề xuất riêng cho một nhãn. Builder: `assets/build_template.py` (đã bake dữ liệu chuẩn RJ).

## Thiết kế (design tokens)
- **Một bề rộng nội dung duy nhất cho cả trang:** mọi màn canh trong `.fullwrap` (`max-width:1180px; margin:0 auto`) bên trong `section{padding:64px 7vw}`. Cách kiểm chứng ở cuối `rules.md`.
- Nền tối, chữ sáng. `ACCENT` = màu logo nhãn (đối tác) → scale ra gradient hero, nhấn tiêu đề `<em>`, viền ô nhấn. `ACCENT_RGB` = RGB để tạo nền mờ `rgba(var(--gr),…)`.
- Màu RJ (cam `--rj` #F26522) dùng RẤT ÍT: gạch nhỏ trước eyebrow + đúng 1 ô số liệu (ô đầu).
- Ô logo (nhãn hiệu & đối tác): nền trắng + `box-shadow: inset 0 0 0 1px rgba(0,0,0,.07)` + shadow ngoài → logo tối/sáng đều nổi, không chìm; `object-fit:contain` chống méo/tràn; padding đủ để không sát mép.

## Thứ tự page (đã CEO duyệt)
**A** · 01 Hero — ảnh thiên nhiên hùng vĩ (`HERO_IMG`).

**B — Năng lực RJ (GIỐNG partner, số liệu chuẩn, KHÔNG bịa)**
- 02 **Hệ sinh thái** — ma trận 12 ô (4 ô nhấn to: 12+/35.000+/2M+/50+; 1 ô màu RJ).
- 03 **Sân khấu thiên nhiên** — 4 ảnh, **BỐN ĐỊA ĐIỂM KHÁC NHAU, mỗi giải một toàn cảnh**: Cao Bằng → thác Bản Giốc · Cúc Phương → rừng nguyên sinh, cây chò ngàn năm · Hà Giang → sông Nho Quế dưới hẻm Tu Sản · Fansipan → toàn cảnh đỉnh. Ưu tiên ảnh KHÔNG có người. Chi tiết ở `image-rules.md` — ba tài liệu trước đây mô tả ba bộ ảnh khác nhau cho cùng một màn, nay thống nhất theo `image-rules.md`.
- 04 **Lịch sử tổ chức** — portfolio 12 giải (tên · cự ly · số lần · lượt VĐV · quốc tịch) như partner.
- 05 **Nhãn hiệu & SHTT** — 13 nhãn hiệu (logo `t_<stem>` + tên + **Số bằng** thật) như partner.
- 06-07-08 **Đối tác ×3** — Trang bị & Công nghệ / Tài chính·Y tế·Dinh dưỡng / Truyền thông·Chuẩn QT·Cơ quan (logo `p_<stem>`, phân nhóm theo `window.RJ.PLOGOS`).
- 09 **An tâm & Quy trình** — 6 thẻ an tâm + 6 bước quy trình (GIỐNG partner "Hợp tác an tâm").
- 10 **Đề xuất tài trợ mùa giải** — Training Camp + 4 thẻ giải (giữ; nếu nhãn chỉ chọn 1 giải thì rút còn giải đó).

**C — Riêng nhãn (research; KHÔNG bịa, không gán nhầm ngành)**
- 11 **Giới thiệu nhãn** — CÔNG THỨC 5 bước: Sản phẩm (từ hãng) → Đánh giá của chuyên gia RJ → Điểm phù hợp ở đâu → Vì sao runner & khán giả quan tâm → Kết luận (nhiều điểm phù hợp).
- 12 **Vì sao hợp tác** — SYNERGY: điểm mạnh chung cộng hưởng thành sự kiện WOW hơn & bệ phóng chiến dịch truyền thông. **Chưa nói nhãn làm gì / RJ làm gì.**
- 13 **Danh vị** — hiển thị LỚN danh vị RJ đề xuất.
- 14 **Give-Get** — tóm tắt gói gồm gì, RJ mang lại lợi ích gì, kéo dài bao lâu; nói rõ chi tiết được làm rõ bằng các hoạt động có chỉ số ở phần sau.

**D** · 15+ **Hoạt động** — mỗi quyền lợi 1 trang: mô tả + "RJ vận hành" ↔ "<nhãn> nhận được" + ảnh Kho Ảnh đúng ngữ cảnh + chỉ số/đầu tư. Trang album nhúng clip `yt:<id>` (mặc định `yt:MVwvakoghkk`).

**E** · Tuyên ngôn "Cùng nhau, mỗi ngọn núi là một cột mốc" + CTA + cam kết · **Liên hệ ĐÚNG 2 đầu mối** (Mr Đặng Đức — Tổng giám đốc · Ms Đông Anh — Giám đốc marketing).

## Làm mới dữ liệu chuẩn khi trang partner đổi
Mở partner.racejungle.com bằng Chrome, đọc `window.RJ`: `PORTFOLIO`/`portfolio`, `TMLOGOS` (logo/name/no), `CALM` (tVi/dVi), `PROC` (vi), `T.vi` (header). Cập nhật lại các mảng tương ứng trong `build_template.py`. Logo: `scripts/partner_logos.py`.
