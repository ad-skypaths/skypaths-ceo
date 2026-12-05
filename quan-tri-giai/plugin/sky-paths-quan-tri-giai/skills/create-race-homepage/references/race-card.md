# CHUẨN RACE-CARD (thẻ giải / ô chọn giải) — dùng cho MỌI homepage & khối chọn giải RJ

Chốt 14/7 (Đức duyệt trên ultratrail.vn). Đây là style MẶC ĐỊNH khi đặt "các ô mô tả & lựa chọn giải" — KHÔNG dùng thẻ ảnh-nền nữa.

## Hình thức (thẻ dọc, nền TRẮNG)
- Card nền trắng, bo góc ~18px, shadow nhẹ, **viền TRÊN 6px màu accent theo giải**.
- **Accent theo giải** (biến CSS `--ac`): mỗi giải 1 màu nhận diện (vd Cao Bằng xanh `#2E7D32`, Hà Giang cam `#E0611C`). Badge, số người, CTA, viền, pill đều dùng accent này.
- Thứ tự trong card, TỪ TRÊN XUỐNG:
  1. **Pill tháng** (outline accent): "THÁNG 11" / "THÁNG 3".
  2. **Logo giải** (PNG trong suốt, cao ~44px, canh trái) — LẤY LOGO CHÍNH THỨC LOCAL (vd `11 UTCB/Logo/UTCB-logo-01.png`, `03 UTHG/Logo/Logo_UTHG_new-02.png`).
  3. **Địa điểm** (xám): "Bản Giốc, Cao Bằng".
  4. **Ngày** (đậm, đen, ~26px): "27–29/11/2026".
  5. **Mô tả** 1–2 câu (điểm nhấn cảnh/đặc trưng): vd "Về đích giữa thác Bản Giốc kỳ vĩ — cung biên giới mùa lá đỏ, công viên địa chất UNESCO."
  6. **Cự ly** (xám, đậm nhẹ): "ULTRA 160/100 · TRAIL 70/42/25 · FUN 10".
  7. **Badge** (pill đặc accent, chữ trắng): "ITRA 5" · "UTMB 100M".
  8. **Số người** (accent, to ~30px): "2.000" + <small>người</small>.
  9. **Nút CTA** (đặc accent, full width): giải đang mở → "Mua vé →"; giải sắp mở → "Hé lộ →" (trỏ landing giải).
- Nhiều card xếp flex ngang, wrap; nền section nên là kem `#FCEFE3` cho card trắng nổi.

## CSS mẫu (đã dùng, có trong build_site.py ultratrail)
`.rcard{background:#fff;border-radius:18px;border-top:6px solid var(--ac);padding:26px;...gap:10px}`
`.rcard .month{border:1.5px solid var(--ac);color:var(--ac);...}` · `.bdg{background:var(--ac);color:#fff}` · `.ppl{color:var(--ac)}` · `.cta{background:var(--ac);color:#fff;...}` · set `--ac` per giải.

## Nguyên tắc
- Mỗi giải 1 màu accent riêng (nhận diện). Data (ngày/cự ly/ITRA/UTMB/quy mô) chỉ dùng số CHUẨN (memory lịch giải), không bịa.
- Logo giải lấy bản chính thức LOCAL (transparent), không cắt tay.
- Luôn có **CTA** trên mỗi card.
