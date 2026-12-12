---
name: skill-sponsor-bao-cao-nghiem-thu
description: "[skill] sponsor bao cao nghiem thu — Làm báo cáo nghiệm thu tài trợ gửi từng nhãn sau giải chạy Race Jungle / Sky Paths: đối chiếu từng quyền lợi trong phụ lục với bằng chứng (ảnh, đường dẫn, số liệu tiếp cận), số liệu giải chuẩn, album ảnh, đánh giá hiệu quả, biên bản nghiệm thu, đề nghị thanh toán đợt cuối, và thư mời tái ký mùa sau. Dùng khi nghe 'nghiệm thu tài trợ', 'báo cáo cho nhà tài trợ', 'biên bản nghiệm thu', 'mời tái ký'. Chỉ soạn; gửi khi chủ giải duyệt."
---

# [skill] sponsor bao cao nghiem thu — phiên bản 1.0 (12/12/2026)

Luồng 7 trong nhóm "[skill] sponsor".

## 0. Hợp đồng

**LÀM:** báo cáo nghiệm thu từng nhãn, biên bản nghiệm thu, đề nghị thanh toán, thư mời tái ký.
**KHÔNG LÀM:** không gửi cho nhãn khi chưa duyệt; không bịa hay làm tròn lên số liệu; không đưa dữ liệu cá nhân vận động viên vào báo cáo.

### Đầu vào — thiếu thì DỪNG và hỏi
Hợp đồng và phụ lục quyền lợi của nhãn · bảng theo dõi quyền lợi và bằng chứng (`[skill] sponsor thuc hien quyen loi`) · số liệu giải (số vận động viên thực tế, quốc tịch, lượt tiếp cận các bài) · album ảnh và phim của nhãn.

### Đầu ra
- `NGHIEM THU - <MÃ GIẢI> - <NHÃN> - <năm tháng ngày>_v<số>` (bản trình bày + PDF).
- `BIEN BAN NGHIEM THU - <MÃ GIẢI> - <NHÃN>_v<số>.docx`.
- Thư mời tái ký (nháp).
Lưu `RJ Sponsor/(20xx) <NHÃN>/03 · Nghiệm thu/`. Không ghi đè.

## 1. Khuôn đã có trên Drive
- `Race Jungle - Khung Báo cáo Nghiệm thu Nhà tài trợ (chuẩn nâng cấp)` (bản Word và PDF, 02/06/2026) — dùng làm khung chính.
- `Tổng hợp hồ sơ nghiệm thu nhà tài trợ (demo).pdf` — bản mẫu.
- `📌 ĐỌC TRƯỚC — Tài liệu Tài trợ chung 2026 (v2) & Hồ sơ nghiệm thu` — đọc trước khi làm.
- Thư mục "NGHIỆM THU TÀI TRỢ- GIẢI DV", "Kết quả nghiệm thu bib tài trợ" — bản cũ để tham khảo cách trình bày.

## 2. Bố cục báo cáo
1. Trang đầu: logo giải + logo nhãn, danh vị, tên giải, ngày.
2. Tóm tắt giải: số vận động viên thực tế, số quốc tịch, cự ly, điểm ITRA và hạng UTMB Index (đúng số của giải, không dùng số dự kiến).
3. **Bảng nghiệm thu quyền lợi:** mỗi dòng phụ lục một dòng — cam kết · đã thực hiện · tỉ lệ · bằng chứng (ảnh hoặc đường dẫn) · ghi chú.
4. Hình ảnh hiện diện thương hiệu theo từng hạng mục.
5. Số liệu truyền thông: bài đăng (tiếp cận, tương tác, đường dẫn), thư và Zalo (số tới nơi), báo chí (đường dẫn), người có ảnh hưởng.
6. Hiệu quả cho nhãn (nếu có): số lượt dùng mã ưu đãi của nhãn, số khách ghé gian hàng, số mẫu đã phát.
7. Quyền lợi chưa đạt (nếu có): lý do và phương án bù.
8. Album ảnh và phim riêng (đường dẫn).
9. Lời cảm ơn và đề xuất mùa sau.

## 3. Các bước
1. Gom bằng chứng, đối chiếu từng dòng phụ lục. Dòng nào thiếu bằng chứng → ghi "chưa có bằng chứng", hỏi khối phụ trách, không tự coi là đạt.
2. Lấy số liệu thật: số vận động viên đã xác nhận từ hệ quản trị (chỉ số tổng, không danh sách); số tiếp cận lấy từ công cụ thống kê của từng kênh, chụp màn hình làm bằng chứng. Số nào không đo được ghi "chưa đo".
3. Quyền lợi chưa đạt: đề xuất bù (thêm bài đăng, thêm thư, quyền lợi ở giải sau) → chủ giải duyệt.
4. Dựng báo cáo theo bố cục mục 2 và khuôn trên Drive; đúng bộ nhận diện của giải.
5. Biên bản nghiệm thu: danh sách quyền lợi đã thực hiện, ý kiến hai bên, chữ ký; kèm đề nghị thanh toán đợt cuối nếu hợp đồng có (báo khối Tài chính xuất hoá đơn). Ô tài khoản ngân hàng để trống để người phụ trách điền.
6. Thư mời tái ký: cảm ơn · 3 kết quả nổi bật · lịch mùa sau · đề nghị gặp trong 30 ngày · ưu đãi giữ danh vị (nếu chủ giải duyệt).
7. Trình chủ giải duyệt cả bộ; gửi khi có câu duyệt.
8. Cập nhật sổ theo dõi tài trợ: trạng thái "Đã nghiệm thu", hạn mời tái ký; chuyển nhãn vào danh sách ưu tiên của `[skill] sponsor tim nha tai tro` mùa sau.

## 4. Cổng kiểm
- Mỗi dòng phụ lục có trạng thái và bằng chứng hoặc lý do thiếu.
- Mọi số liệu có nguồn; không có "~", "≈"; số dự kiến không bị trình bày như số thực tế.
- Không có dữ liệu cá nhân vận động viên.
- Logo nhãn đúng màu gốc; không có nhãn khác cùng ngành trong báo cáo của nhãn này.
