# Bộ SECTION STORYTELLING vùng đất (create-race-homepage) — công thức "land-story"

Đúc từ Cúc Phương v5 (18/07/2026). Áp dụng khi CEO muốn landing GIÀU nội dung như /hagiang: không chỉ bán vé mà **kể câu chuyện vùng đất** để tạo khát khao "độc đáo, đáng để quay lại". Chèn các section này XEN GIỮA phần bán vé (sau hero/dẫn chuyện, trước/sau giá & gallery).

## Nguyên tắc
- **Research kiểm chứng trước** (WebSearch + doc RJ), ghi nguồn; KHÔNG bịa. Dữ kiện vùng đất phải đúng (xem rules.md, landing-craft-lessons #3).
- Mỗi section 1 TITLE hướng cảm xúc/CTA + 1 lead ngắn + **thẻ icon TO & CUTE** (`.fcard`: emoji 38px trong vòng tròn pastel 76px, radius 20, hover nhấc) hoặc **band ảnh-nền + bandcards**.
- Ảnh vùng đất/con người/ẩm thực/động vật thường KHÔNG có trong kho ảnh race → **mặc định dùng thẻ icon** (đẹp, gọn, deploy ngay, không cần ảnh mới). Chỉ nhúng ảnh thật khi CEO gửi (Chrome chặn auto-download — nhờ CEO tải Downloads rồi cp).
- Band ảnh-nền: dùng lại ảnh race (rừng/đêm/đá) làm nền tối + text sáng.

## Bộ section gợi ý (chọn theo giải, xen kẽ nền trắng/kem/band)
1. **Câu chuyện riêng của vùng đất** — điều làm nơi này ĐỘC NHẤT (vd Cúc Phương = VQG đầu tiên VN 1962, 22.000ha). Split ảnh + video.
2. **Đặc điểm thiên nhiên/khu rừng** — 3 thẻ icon (rừng nguyên sinh / cổ thụ ngàn năm / đa dạng sinh học…).
3. **Địa hình & kỹ thuật** — band: nền địa hình đặc trưng (đá tai mèo karst, gain/loss, đòi hỏi kỹ thuật) → bandcards. Tôn "thử thách xứng đáng".
4. **Sứ mệnh/ý nghĩa** — cứu hộ động vật, bảo tồn, cộng đồng; GẮN "phí BIB ủng hộ bảo tồn". Thẻ icon.
5. **Vùng đất & con người** — dân tộc bản địa, văn hoá, di sản (vd người Mường, cồng chiêng, di chỉ khảo cổ). Band + bandcards.
6. **Thời tiết & mùa / không khí lễ hội** — thời điểm race (vd cuối 12 = se lạnh, sương, **không khí Giáng sinh**), phần thưởng về đích (vd **pizza 4P's**, tiệc finish). Thẻ icon.
7. **Ẩm thực** — đặc sản địa phương (thẻ icon: món 1/2/3). "Về đích, thưởng vị núi rừng".
8. **Điểm mới cung đường mùa này** — CHỈ ghi điểm mới CEO xác nhận (vd "42 & 25KM vào rừng nhiều hơn"). Band + bandcards. KHÔNG bịa "mới".
9. **LÁ THƯ NGỎ (tâm thư) 400–500 chữ** — band ảnh-nền tối, `.letter` (max-width 780, p margin 1.5–2em, line-height 1.95), nhiều đoạn ngắn, ký **Đặng Đức — Nhà sáng lập Race Jungle**, kết bằng CTA "Đăng ký & cùng giữ rừng". Giọng: mộc, xúc động, không sáo. (Chủ đề tuỳ giải: bảo tồn "lá phổi xanh", giữ cao nguyên đá, giữ biển…).

## CSS thẻ icon to & cute (chuẩn)
```css
.fcards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}@media(max-width:820px){.fcards{grid-template-columns:1fr 1fr}}@media(max-width:520px){.fcards{grid-template-columns:1fr}}
.fcard{background:#fff;border-radius:20px;padding:28px 22px;box-shadow:0 10px 30px rgba(20,40,25,.08);text-align:center;transition:.2s}
.fcard:hover{transform:translateY(-4px);box-shadow:0 16px 38px rgba(20,40,25,.14)}
.fcard .ic{width:76px;height:76px;margin:0 auto 14px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:38px;background:radial-gradient(circle at 30% 30%,#eafbe9,#d8f0d6)}
.fcard.o .ic{background:radial-gradient(circle at 30% 30%,#ffe9d6,#ffd6b8)} /* biến thể cam */
```

## GIÁ 2 cột (Regular gạch → giai đoạn đang bán) + hook mua sớm
- Nguồn mốc giá + NGÀY từng giai đoạn = **file khung Đại lý** (Google Sheet «(Gom Nhóm RJ) Bảng giá…», mục "Bảng giá website 2026–2027" — giá cho KHÁCH, KHÔNG phải giá đại lý). Lấy cột Regular + giai đoạn đang chạy + mốc ngày.
- Web: Priority −40% · Early Bird −25% · Noon −12% · Regular/Niêm yết = 100%.
- Bảng: cột Regular (`text-decoration:line-through`, xám) → cột giá đang bán (đậm xanh) → cột "Xuất phát & COT". KHÔNG ghi "% giảm".
- Hook cạnh bảng: "🔥 Giá [GĐ] áp dụng đến hết [ngày] — mua sớm trước khi giá tăng." (vd Cúc Phương Noon đến 10/11).

## Nguồn ý thêm
Khi cần thêm section/insight: đọc doc **CONTENT 2026 -RJ** (Drive) + memory `reference-rj-race-calendar-2026-27`, `reference-rj-credibility-stats`. Vẫn giữ nguyên tắc kiểm chứng.
