# CHUẨN RACE-CARD (thẻ giải / ô chọn giải) — dùng cho MỌI trang chủ & khối chọn giải RJ

Chốt 14/7 (Đức duyệt trên ultratrail.vn). Đây là kiểu MẶC ĐỊNH khi đặt "các ô mô tả & lựa chọn giải" — KHÔNG dùng thẻ ảnh nền nữa.

## Hình thức (thẻ dọc, nền TRẮNG)
- Thẻ nền trắng, bo góc ~18px, đổ bóng nhẹ, **viền TRÊN 6px màu nhấn theo giải**.
- **Màu nhấn theo giải** (biến CSS `--ac`): mỗi giải 1 màu nhận diện (ví dụ Cao Bằng xanh `#2E7D32`, Hà Giang cam `#E0611C`). Huy hiệu, số người, nút kêu gọi, viền, nhãn bo tròn đều dùng màu nhấn này.
- Thứ tự trong thẻ, TỪ TRÊN XUỐNG:
  1. **Nhãn tháng** (viền màu nhấn): "THÁNG 11" / "THÁNG 3".
  2. **Logo giải** (PNG trong suốt, cao ~44px, canh trái) — LẤY LOGO CHÍNH THỨC TRÊN MÁY (ví dụ `11 UTCB/Logo/UTCB-logo-01.png`, `03 UTHG/Logo/Logo_UTHG_new-02.png`).
  3. **Địa điểm** (xám): "Bản Giốc, Cao Bằng".
  4. **Ngày** (đậm, đen, ~26px): "27–29/11/2026".
  5. **Mô tả** 1–2 câu (điểm nhấn cảnh/đặc trưng): ví dụ "Về đích giữa thác Bản Giốc kỳ vĩ — cung biên giới mùa lá đỏ, công viên địa chất UNESCO."
  6. **Cự ly** (xám, đậm nhẹ): "ULTRA 160/100 · TRAIL 70/42/25 · FUN 10".
  7. **Huy hiệu** (nhãn bo tròn đặc màu nhấn, chữ trắng): "ITRA 5" · "UTMB 100M".
  8. **Số người** (màu nhấn, to ~30px): "2.000" + <small>người</small>.
  9. **Nút kêu gọi** (đặc màu nhấn, rộng hết thẻ): giải đang mở → "Mua vé →"; giải sắp mở → "Hé lộ →" (trỏ landing giải).
- Nhiều thẻ xếp ngang, tự xuống dòng; nền phần chứa thẻ nên là kem `#FCEFE3` cho thẻ trắng nổi.

## CSS mẫu (đã dùng, có trong build_site.py của ultratrail)
`.rcard{background:#fff;border-radius:18px;border-top:6px solid var(--ac);padding:26px;...gap:10px}`
`.rcard .month{border:1.5px solid var(--ac);color:var(--ac);...}` · `.bdg{background:var(--ac);color:#fff}` · `.ppl{color:var(--ac)}` · `.cta{background:var(--ac);color:#fff;...}` · đặt `--ac` riêng cho từng giải.

## Nguyên tắc
- Mỗi giải 1 màu nhấn riêng (nhận diện). Dữ liệu (ngày/cự ly/ITRA/UTMB/quy mô) chỉ dùng số CHUẨN (bộ nhớ lịch giải), không bịa.
- Logo giải lấy bản chính thức TRÊN MÁY (nền trong suốt), không cắt tay.
- Luôn có **nút kêu gọi** trên mỗi thẻ.
