---
name: "sky-de-xuat-tam-ung"
description: "Khối Tài chính (FINANCE-ORCHES) dựng tờ Đề xuất tạm ứng hoặc Đề xuất thanh toán gửi Ban Giám đốc Sky Paths theo biểu mẫu Đức chốt 23/11/2026: đúng thứ tự mục, đúng bộ nhận diện, một trang A4, không số phiên bản."
---

# sky-de-xuat-tam-ung — Dựng tờ Đề xuất tạm ứng / Đề xuất thanh toán

Dùng khi anh Đức bảo "làm tạm ứng cho…", "làm đề nghị thanh toán cho…", "làm tờ đề xuất…". Biểu mẫu này anh Đức chốt ngày 23/11/2026 để dùng lâu dài.

## 0. Luật cứng

- KHÔNG tự dựng khung khác (không dựng bằng HTML, không vẽ lại). Chỉ dựng từ mẫu Word và công cụ ở mục 2.
- Chỉ đổi Key Visual (bộ nhận diện) theo giải hoặc theo công ty. Các thành phần của biểu mẫu chỉ đổi khi anh Đức yêu cầu.
- KHÔNG đưa bất kỳ số phiên bản nào vào nội dung tài liệu gửi ra ngoài. Số phiên bản chỉ nằm ở cuối tên tệp.
- Không ghi đè tệp cũ: tệp mới thêm số phiên bản ở cuối tên, bản cũ chuyển vào thư mục "Old …" cùng chỗ.
- Không viết tắt. Không ghi "anh Đức chốt" trong tài liệu.
- Không bao giờ ghi, lưu, nhắc số tài khoản ngân hàng. Ô "Số tài khoản" và "Ngân hàng" của người nhận để trống bằng hàng chấm, kế toán tự hỏi người nhận.
- Không gửi ra ngoài khi anh Đức chưa duyệt từng tờ.

## 1. Thứ tự các mục trên biểu mẫu (giữ nguyên)

1. Tên công ty: CÔNG TY CỔ PHẦN SKY PATHS
2. Tiêu đề: ĐỀ XUẤT TẠM ỨNG (hoặc ĐỀ XUẤT THANH TOÁN khi trả toàn bộ)
3. Về việc: …
4. Giải: …
5. Kính gửi: Ban Giám đốc Công ty Cổ phần Sky Paths
6. Người đề nghị: Đặng Quang Đức — Cố vấn
7. Người nhận: … · Số tài khoản: … · Ngân hàng: … (hai ô sau để trống)
8. Cho công việc: các gạch đầu dòng (việc 1, việc 2, việc 3)
9. Số người tham gia: …
10. Các khoản phải chi: bảng bốn cột — STT, Khoản chi, Diễn giải, Thành tiền (đồng); hai hàng cuối là TỔNG CỘNG và ĐỀ NGHỊ TẠM ỨNG … (hoặc ĐỀ NGHỊ THANH TOÁN)
11. Số tiền đề nghị tạm ứng: … đồng (một dòng riêng)
12. Bằng chữ: … (một dòng riêng)
13. Ghi chú: …
14. Dòng ngày, căn phải, nằm ngay trên ô ký. KHÔNG có dòng ngày ở phía trên.
15. Ba ô ký: NGƯỜI ĐỀ NGHỊ (Ký, ghi rõ họ tên) · KẾ TOÁN (Ký, ghi rõ họ tên) · GIÁM ĐỐC (không ghi "duyệt", không có dòng "Ký, ghi rõ họ tên" bên dưới)

Trình bày: khổ A4, đúng MỘT trang; bảng cân cột, mép phải sát lề phải; chữ trong mọi ô và hàng tiêu đề rộng rãi, căn giữa theo chiều dọc; không có logo mờ ở nền. Riêng biểu mẫu trống để ghi tay: các hàng chấm kéo sát lề phải, dòng bằng số, bằng chữ, ghi chú giãn rộng, ghi chú có ba hàng chấm.

## 2. Mẫu và công cụ (trên máy anh Đức)

Thư mục: `Documents/Claude/Projects/Race Jungle/RJ BD - Business Director/Finance-Orches/Mau de xuat tam ung/`

- Biểu mẫu trống bản chốt: `MAU - De xuat tam ung - form trong_20261123_v10` (Word và PDF)
- Công cụ dựng: `dung_de_xuat_tam_ung_20261123_v28.py` (python-docx dựng từ mẫu Word, rồi LibreOffice chuyển sang PDF)
- Mẫu Word gốc có Key Visual Sky Paths: `Tien tram UTCB T11-2026 - De xuat tam ung - 20261112_v5.docx` (đường dẫn ghi trong công cụ, biến MAU)

Luôn dùng bản công cụ có số phiên bản lớn nhất trong thư mục. Nếu không thấy thư mục hoặc tệp, dừng và báo anh Đức, không dựng lại từ đầu.

## 3. Các bước

1. **Làm rõ trước khi dựng.** Cần đủ: người nhận, về việc gì, giải nào, các việc phải làm, số người, từng khoản chi (tên, diễn giải có phép tính, số tiền), tạm ứng hay thanh toán, tỷ lệ. Thiếu thì hỏi anh Đức, không tự đoán. Số tiền lấy từ thoả thuận anh Đức đã chốt với người nhận hoặc bảng kinh phí trong thẻ giao việc; nếu hai nguồn lệch nhau, hỏi.
2. **Mặc định đã biết:** tạm ứng cho các đội là 50% tổng đã chốt ("đang tương tác thế nào thì làm tạm ứng như thế"). Nước bình: 50% tiền nước và 50% tiền cược vỏ bình; tiền nước vào tài khoản công ty để có hoá đơn giá trị gia tăng, tiền cược vào tài khoản cá nhân và được trả lại — ghi rõ điều này ở Ghi chú.
3. **Sao công cụ thành bản mới** (tăng số phiên bản ở cuối tên), sửa danh sách `DS`: mỗi tờ là một bộ gồm mã ngắn, loại ("TẠM ỨNG" hoặc "THANH TOÁN"), về việc, người nhận, danh sách việc, số người, danh sách khoản (tên, diễn giải, số tiền), số tiền đề nghị, nhãn dòng cuối bảng, ghi chú. Sửa ngày ở dòng ngày và số phiên bản ở tên tệp đầu ra.
4. **Chạy công cụ** trên máy anh Đức. Công cụ in ra cho từng tờ: tổng, số đề nghị, số trang.
5. **Kiểm độc lập trước khi giao** (bắt buộc với mọi bảng số):
   - Cộng lại từng khoản bằng một phép tính riêng, khớp TỔNG CỘNG.
   - Số đề nghị khớp tỷ lệ; số bằng chữ khớp số bằng số.
   - Mỗi tờ đúng một trang. Nếu tràn sang trang hai: rút gọn diễn giải hoặc ghi chú, không thu nhỏ biểu mẫu, không bỏ mục.
   - Soát lại: kính gửi Ban Giám đốc, chức danh Cố vấn, ô ký Giám đốc, không có số phiên bản trong nội dung, không có số tài khoản.
6. **Dọn tệp:** bản cũ vào thư mục "Old …"; tệp tạm của LibreOffice (đuôi .tmp) vào `_to_delete`.
7. **Trình anh Đức duyệt:** mở PDF ở ô bên, kèm đường dẫn bấm được tới tệp Word và PDF, liệt kê từng tờ với tổng và số đề nghị.
8. **Chỉ gửi khi anh Đức bảo gửi.** Nơi gửi mặc định: Zalo "Chị Ngoan Kế Toán Sky" (Zalo cá nhân Đặng Đức trên Chrome) và thư tới ketoan@skypaths.vn, đồng gửi {{SKY_SEC:EMAIL_GD_SKYPATHS}}. Nếu tờ mới thay một tờ đã gửi, nói rõ tờ nào thay tờ nào.

## 4. Nơi lưu tờ đã dựng

Trong thư mục dự toán của giải thuộc `Finance-Orches`, ví dụ Ultra Trail Cao Bằng 2026: `Finance-Orches/UTCB2026 Du toan va tam ung 20261121/De xuat tam ung <ngày>/`. Tên tệp: `<mã giải> - De xuat tam ung - <người nhận> - <ngày>_v<số>` hoặc `… - De xuat thanh toan - …`.

## 5. Lỗi đã mắc, không lặp lại

- Tự dựng khung riêng thay vì dùng mẫu: bị trả về vì sai khung và sai bộ nhận diện.
- Ghi "Giám đốc duyệt", ghi chức danh cũ của anh Đức, kính gửi sai nơi nhận.
- Thêm khoảng cách làm tờ tràn sang trang hai mà không kiểm số trang.
- Mẫu gốc để khổ Letter; công cụ từ bản 28 đã đổi sang A4 và giữ nguyên bề rộng phần chữ — không quay lại bản công cụ cũ hơn.