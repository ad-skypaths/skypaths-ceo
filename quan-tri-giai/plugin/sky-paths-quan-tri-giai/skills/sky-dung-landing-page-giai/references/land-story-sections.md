# Bộ PHẦN KỂ CHUYỆN vùng đất (sky-dung-landing-page-giai) — công thức "land-story"

Đúc từ Cúc Phương v5 (18/07/2026). Áp dụng khi CEO muốn landing GIÀU nội dung như /hagiang: không chỉ bán vé mà **kể câu chuyện vùng đất** để tạo khát khao "độc đáo, đáng để quay lại". Chèn các phần này XEN GIỮA phần bán vé (sau ảnh đầu trang/dẫn chuyện, trước/sau giá & bộ ảnh).

## Nguyên tắc
- **Tìm hiểu có kiểm chứng trước** (WebSearch + tài liệu RJ), ghi nguồn; KHÔNG bịa. Dữ kiện vùng đất phải đúng (xem rules.md, landing-craft-lessons #3).
- Mỗi phần 1 TIÊU ĐỀ hướng cảm xúc/nút kêu gọi + 1 đoạn dẫn ngắn + **thẻ biểu tượng TO & DỄ THƯƠNG** (`.fcard`: emoji 38px trong vòng tròn màu phấn 76px, bo góc 20, rê chuột thì nhấc lên) hoặc **dải ảnh nền + bandcards**.
- Ảnh vùng đất/con người/ẩm thực/động vật thường KHÔNG có trong kho ảnh giải → **mặc định dùng thẻ biểu tượng** (đẹp, gọn, deploy ngay, không cần ảnh mới). Chỉ nhúng ảnh thật khi CEO gửi (Chrome chặn tự tải về — nhờ CEO tải vào Downloads rồi cp).
- Dải ảnh nền: dùng lại ảnh giải (rừng/đêm/đá) làm nền tối + chữ sáng.

## Bộ phần gợi ý (chọn theo giải, xen kẽ nền trắng/kem/dải ảnh)
1. **Câu chuyện riêng của vùng đất** — điều làm nơi này ĐỘC NHẤT (ví dụ Cúc Phương = vườn quốc gia đầu tiên Việt Nam 1962, 22.000ha). Chia đôi ảnh + video.
2. **Đặc điểm thiên nhiên/khu rừng** — 3 thẻ biểu tượng (rừng nguyên sinh / cổ thụ ngàn năm / đa dạng sinh học…).
3. **Địa hình & kỹ thuật** — dải ảnh: nền địa hình đặc trưng (đá tai mèo karst, độ cao leo/xuống, đòi hỏi kỹ thuật) → bandcards. Tôn "thử thách xứng đáng".
4. **Sứ mệnh/ý nghĩa** — cứu hộ động vật, bảo tồn, cộng đồng; GẮN "phí BIB ủng hộ bảo tồn". Thẻ biểu tượng.
5. **Vùng đất & con người** — dân tộc bản địa, văn hoá, di sản (ví dụ người Mường, cồng chiêng, di chỉ khảo cổ). Dải ảnh + bandcards.
6. **Thời tiết & mùa / không khí lễ hội** — thời điểm giải (ví dụ cuối tháng 12 = se lạnh, sương, **không khí Giáng sinh**), phần thưởng về đích (ví dụ **pizza 4P's**, tiệc về đích). Thẻ biểu tượng.
7. **Ẩm thực** — đặc sản địa phương (thẻ biểu tượng: món 1/2/3). "Về đích, thưởng vị núi rừng".
8. **Điểm mới cung đường mùa này** — CHỈ ghi điểm mới CEO xác nhận (ví dụ "42 & 25KM vào rừng nhiều hơn"). Dải ảnh + bandcards. KHÔNG bịa "mới".
9. **LÁ THƯ NGỎ (tâm thư) 400–500 chữ** — dải ảnh nền tối, `.letter` (max-width 780, p margin 1.5–2em, line-height 1.95), nhiều đoạn ngắn, ký **Đặng Đức — Nhà sáng lập Race Jungle**, kết bằng nút kêu gọi "Đăng ký & cùng giữ rừng". Giọng: mộc, xúc động, không sáo. (Chủ đề tuỳ giải: bảo tồn "lá phổi xanh", giữ cao nguyên đá, giữ biển…).

## CSS thẻ biểu tượng to & dễ thương (chuẩn)
```css
.fcards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}@media(max-width:820px){.fcards{grid-template-columns:1fr 1fr}}@media(max-width:520px){.fcards{grid-template-columns:1fr}}
.fcard{background:#fff;border-radius:20px;padding:28px 22px;box-shadow:0 10px 30px rgba(20,40,25,.08);text-align:center;transition:.2s}
.fcard:hover{transform:translateY(-4px);box-shadow:0 16px 38px rgba(20,40,25,.14)}
.fcard .ic{width:76px;height:76px;margin:0 auto 14px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:38px;background:radial-gradient(circle at 30% 30%,#eafbe9,#d8f0d6)}
.fcard.o .ic{background:radial-gradient(circle at 30% 30%,#ffe9d6,#ffd6b8)} /* biến thể cam */
```

## GIÁ 2 cột (giá Regular gạch → giai đoạn đang bán) + câu móc mua sớm
- Nguồn mốc giá + NGÀY từng giai đoạn = **tệp khung Đại lý** (Google Sheet «(Gom Nhóm RJ) Bảng giá…», mục "Bảng giá website 2026–2027" — giá cho KHÁCH, KHÔNG phải giá đại lý). Lấy cột Regular + giai đoạn đang chạy + mốc ngày.
- Web: Priority −40% · Early Bird −25% · Noon −12% · Regular/Niêm yết = 100%.
- Bảng: cột Regular (`text-decoration:line-through`, xám) → cột giá đang bán (đậm xanh) → cột "Xuất phát & COT". KHÔNG ghi "% giảm".
- Câu móc cạnh bảng: "🔥 Giá [GĐ] áp dụng đến hết [ngày] — mua sớm trước khi giá tăng." (ví dụ Cúc Phương Noon đến 10/11).

## Nguồn ý thêm
Khi cần thêm phần/ý: đọc tài liệu **CONTENT 2026 -RJ** (Drive) + bộ nhớ `reference-rj-race-calendar-2026-27`, `reference-rj-credibility-stats`. Vẫn giữ nguyên tắc kiểm chứng.
