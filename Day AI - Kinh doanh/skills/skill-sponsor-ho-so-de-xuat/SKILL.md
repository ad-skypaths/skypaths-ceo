---
name: skill-sponsor-ho-so-de-xuat
description: "[skill] sponsor ho so de xuat — Dựng hồ sơ đề xuất tài trợ riêng cho MỘT nhãn hàng tài trợ giải hoặc chuỗi giải Race Jungle / Sky Paths: tệp khung đề bài, tìm hiểu nhãn, gom ảnh, dựng trang web cuộn dọc (đường dẫn bí mật trên partner.racejungle.com), bản PDF ảnh phẳng để gửi và in. Có sẵn bộ dựng, kho tài liệu chuẩn và script kiểm tra trong thư mục của kỹ năng. Dùng khi nghe 'làm hồ sơ tài trợ', 'proposal cho nhãn', 'đề xuất tài trợ', 'báo giá tài trợ cho nhãn X'."
---

# [skill] sponsor ho so de xuat — phiên bản 1.0 (12/12/2026)

Luồng 3 trong nhóm "[skill] sponsor". Bản tự đủ: toàn bộ bộ dựng, tài liệu chuẩn và script của kỹ năng gốc `sky-ho-so-tai-tro` bản 6.5 (23/10/2026) đã chép vào thư mục này. Quy trình gốc đầy đủ, nguyên văn: `references/quy-trinh-goc-sky-ho-so-tai-tro-v6.5.md`. **Đọc tệp đó trước khi dựng**; tệp này là bản tóm tắt các bước và cổng.

## 0. Hợp đồng

**LÀM:** tệp khung đề bài → tìm hiểu nhãn → gom ảnh → dựng trang → tự kiểm → bàn giao triển khai → PDF.
**KHÔNG LÀM:** không tự đưa lên mạng (việc triển khai đi qua quy trình triển khai riêng, chủ giải soát và chốt phiên bản), không gửi cho nhãn, không bịa số liệu hay quyền lợi.

### Đầu vào — thiếu thì DỪNG và hỏi
Nhãn · giải hoặc chuỗi giải áp dụng · danh vị · mức tài trợ (tiền mặt + hiện vật) · danh sách quyền lợi đã tích (từ `[skill] sponsor goi quyen loi`).

### Ba đầu ra bắt buộc
1. **Tệp khung đề bài** `RJ Sponsor/(20xx) <NHÃN>/01 · Tiếp cận & Đề xuất/KHUNG PROPOSAL — <NHÃN> (<DANH VỊ>).md` (khuôn: `references/brand-brief-template.md`).
2. **Trang web** đặt sẵn vào thư mục đường dẫn bí mật `rj-<năm>-<nhãn>-<6 số ngẫu nhiên>`, chờ triển khai lên `partner.racejungle.com/<đường dẫn>`.
3. **Bản PDF ảnh phẳng** để gửi và in (`references/print-pdf.md`).

## 1. Các bước và cổng duyệt

| Bước | Việc | Tài liệu trong thư mục này |
|---|---|---|
| -1 | Tạo thư mục nhãn và tệp khung (nhãn đã có thì cập nhật tệp cũ, không tạo trùng) | `references/brand-brief-template.md` |
| 0 | Chốt đề bài: nhãn, giải, danh vị, mức, quyền lợi. Mục chưa có ghi `CHƯA CHỐT` | `references/benefits-catalog.md` |
| **Cổng 1** | Gửi tệp khung cho chủ giải duyệt. **Chưa duyệt thì không dựng** | |
| 1 | Tìm hiểu nhãn trên trang chính thức: sản phẩm thật, định vị, logo màu và trắng, màu thương hiệu. Ghi nguồn và ngày truy cập vào tệp khung | `references/online-sources.md` |
| 2 | Nạp số liệu chuẩn: 12 chỉ số uy tín, lịch giải, quyền lợi, quy tắc | `references/credibility-stats.md`, `race-calendar.md`, `rules.md` |
| 3 | Gom ảnh đúng ngữ cảnh từng trang từ kho ảnh trên Drive; cắt bỏ logo lạ; nhúng logo đối tác | `scripts/build_assets.py`, `scripts/crop_images.py`, `scripts/partner_logos.py`, `references/image-rules.md` |
| **Cổng 2** | Gửi bảng ảnh ghép có nhãn từng trang cho chủ giải duyệt; **ảnh trang đầu duyệt riêng**. Chưa duyệt thì không dựng | |
| 4 | Chép `assets/build_template.py` thành `_build/build_<nhãn>.py`, chỉ sửa phần cấu hình nhãn; vá các luật CSS thẻ giải ghi trong quy trình gốc Bước 4 | `assets/build_template.py`, `references/proposal-structure-v3.md` |
| 5 | Đặt vào thư mục đường dẫn bí mật, có thẻ `noindex, nofollow`; bàn giao quy trình triển khai kèm dung lượng tệp và số phiên bản theo nhãn `<nhãn>-vN.M` | `references/deploy.md` |
| 5b | Đọc kết quả tự kiểm của bộ dựng (bộ dựng dừng khi thiếu ảnh, thiếu logo, sót tên nhãn mẫu...) | |
| 5c | Soi ảnh trên điện thoại: ảnh còn dưới 70% thì đặt điểm neo hoặc cắt lại; đo thẻ giải ở cửa sổ 390, 510, 800, 1440 điểm ảnh | `scripts/mobile_check.py` |
| 6 | Xuất PDF hai bước ảnh phẳng; tự xem lại | `references/print-pdf.md` |
| 7 | Cập nhật đường dẫn đang chạy, ngày, phiên bản vào tệp khung | |

## 2. Luật cứng (đã bị chủ giải bắt lỗi)
- **Không bịa:** chỉ dùng thông tin nhãn đã kiểm, quyền lợi công ty làm được, số liệu chuẩn. Không gán sai ngành.
- **Mỗi hồ sơ một nhãn.** Ngoại lệ duy nhất: ba trang "Hệ sinh thái đối tác".
- **Ảnh trang đầu:** toàn cảnh thiên nhiên **không có người**. Cấm khoá ảnh `q_hero` ở mọi trang và phải xoá khỏi `assets.json`. Mặc định `q_hg_nhoque` (sông Nho Quế).
- **Một bề rộng nội dung cho cả trang** (khung `.fullwrap`, tối đa 1180 điểm ảnh). Đo khung bên trong từng màn ở cửa sổ 1920, không đo thẻ `section`.
- **Thẻ giải:** nhãn tháng và logo giải hai dòng riêng; không tràn mép trên điện thoại.
- **Gian hàng nhãn tự trả tiền:** ghi giá theo mỗi giải, mỗi gian; không liệt kê như quyền lợi.
- **Số:** không dùng "~", "≈"; dùng "600+"; tiền ghi "triệu", "tr".
- **Liên hệ trang cuối:** quy trình gốc bản 6.5 (23/10/2026) chốt **một đầu mối: Mr Đặng Đức — Giám đốc**; tệp `references/rules.md` còn ghi bảng hai đầu mối cũ. **Theo bản mới hơn (một đầu mối)**; hỏi chủ giải nếu có đổi. Số điện thoại lấy từ thư mục Sky's SEC, không ghi thẳng vào kỹ năng.
- Hồ sơ nặng (khoảng 25 MB mỗi lượt): luôn báo dung lượng khi bàn giao.

## 3. Cổng kiểm cuối
- Tệp khung có đủ: nhãn + nguồn, danh vị, phạm vi giải, cho – nhận, quyền lợi, chỉ số nghiệm thu, điểm chưa chốt.
- Đã qua Cổng 1 và Cổng 2.
- Bộ dựng tự kiểm không báo lỗi; soi điện thoại đạt.
- `grep -c 'HERO_IMG *= *"q_hero"' build_<nhãn>.py` ra 0.
- Không còn chữ "CHƯA CHỐT" trong bản gửi khách.

## 4. Bước tiếp theo
Đường dẫn và PDF đã duyệt → `[skill] sponsor tiep can va dam phan`.
