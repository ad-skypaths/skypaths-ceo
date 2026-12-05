---
name: "sky-design-3-posm"
description: "Lớp Thiết kế 3 — hạng mục thi công dựng tại sự kiện của một giải chạy: danh mục từ hợp đồng cũ, gói mời báo giá, soát thiết kế thi công theo Key Visual và ma trận nhà tài trợ."
---

# Lớp Thiết kế 3 — POSM, hạng mục thi công (task "[skill] RJ D - Layer: Design 3-POSM")

POSM (Point of Sale Materials — vật phẩm trưng bày tại điểm sự kiện) ở đây là mọi hạng mục đơn vị thi công dựng: cổng, phông, bảng đứng, biển, trán lều, gian hàng, cờ, nhà giàn. Khung chung: đọc `sky-bo-thiet-ke-giai-chay` (mục 4 "Thi công"). Lớp này KHÔNG tự vẽ thiết kế; nó lập danh mục, làm gói báo giá và soát bản người thiết kế vẽ.

## 1. Danh mục thi công
1. Lấy danh mục năm trước từ HỢP ĐỒNG và báo giá cũ (kích thước, số lượng, chất liệu) → Giám đốc điền thêm.
2. Chia theo khu và mã của lớp 2-Layout; mỗi dòng: mã, tên, kích thước, số lượng, chất liệu, vị trí, nhãn tài trợ được đặt, ghi chú.
3. Trán lều vẽ NGANG; cổng theo bản vẽ Giám đốc.
4. Số liệu thay đổi chỉ báo "Chênh lệch cần báo Leader", không tự sửa danh sách kiểm tổng.

## 2. Gói mời báo giá gửi đơn vị thi công
- Excel: ô đơn giá tô vàng cho họ điền, thành tiền bằng công thức, dòng ghi "Kích thước và số lượng lấy theo bảng này".
- PDF mặt bằng kẹp danh mục.
- SẠCH chữ nội bộ: tên tệp nội bộ, "cần chốt" (đổi thành "Đơn vị thi công đề xuất"), "dự toán", "Giám đốc vẽ", tên tab, mã cũ, số dòng, khổ năm cũ. Chữ ẩn trong PDF: vẽ đè rồi chuyển trang thành ảnh 220 điểm ảnh mỗi inch.
- Một đầu mối "Mr Đặng Đức — Giám đốc". Soạn sẵn; Giám đốc duyệt mới gửi.
- Việc phát sinh sau khi đã gửi báo giá: ghi "hạng mục bổ sung", KHÔNG sửa bản đã gửi.

## 3. Soát thiết kế thi công của người thiết kế
Gom bản người thiết kế gửi vào một PDF soát, mỗi hạng mục một khung gồm: hình, đúng Key Visual chưa (cụm logo, phông, màu, tỷ lệ tối, chữ có dấu cách điệu), hài hoà với các hạng mục khác chưa, khung "Logo nhà tài trợ theo ma trận" (phải có / hiện trạng / thiếu / thừa).
- Nhận xét chưa đạt ghi là **"Cần sửa" bằng chữ đỏ** — tệp này gửi thẳng cho người thiết kế.
- Mỗi thiết kế phải đúng tập nhãn của ma trận: thiếu thì yêu cầu thêm, thừa (ô trống dành cho nhà tài trợ ở hạng mục không có trong ma trận) thì yêu cầu bỏ; hạng mục không có trong ma trận chỉ đặt cụm logo giải.
- Có trang "So với lần soát trước" để người thiết kế thấy lỗi còn tồn.
- Quyết định xếp loại tự đưa ra (ví dụ phông ký tên thuộc "phông chụp ảnh") ghi rõ cho Giám đốc xem.
- Danh vị trong ma trận trái quy chuẩn nhận diện → giữ cụm logo chính thức, đưa vào "Cần chốt".

## 4. Agent soát lỗi độc lập
- **Soi lỗi bảng danh mục**: cộng lại số lượng, công thức, mã khớp mặt bằng, chữ nội bộ sót trong bản gửi ra ngoài.
- **Soát logo theo ma trận**: đưa cho agent danh sách nhãn từng hạng mục (nguồn chuẩn) và danh sách nhãn cấm; agent đọc văn bản PDF và xem ảnh trang, báo từng khung sai.
Mẫu lệnh: chỉ đọc, tiếng Việt, không viết tắt, mỗi lỗi có vị trí và bằng chứng, kết luận ĐẠT/CHƯA ĐẠT. Sửa xong gọi lượt hai.

## 5. Ví dụ — Ultra Trail Cao Bằng 2026
Gói mời báo giá v5.1 đã gửi (để làm mốc), danh sách kiểm tổng v6.0 `RJ NEW LOOK/UTCB2026 - Checklist Khối Thi công v6.0 20261106.xlsx`, tệp soát thiết kế thi công bản 6 (22 trang). Cổng và phông sân khấu 9 nhãn; phông khu nhận bộ vật phẩm 4 nhãn.

## Thay đổi bản này
- 08/11/2026: bản đầu, đúc kết từ task danh mục thi công và gói báo giá Ultra Trail Cao Bằng 2026.