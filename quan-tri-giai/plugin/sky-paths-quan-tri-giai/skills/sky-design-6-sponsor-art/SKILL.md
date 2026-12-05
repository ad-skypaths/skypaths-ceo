---
name: "sky-design-6-sponsor-art"
description: "Lớp Thiết kế 6 — Sponsor Art của một giải chạy: thiết kế riêng cho từng nhà tài trợ theo ma trận quyền lợi, báo cáo trả quyền lợi, album, trang tổng hợp."
---

# Lớp Thiết kế 6 — Sponsor Art (task "[skill] RJ D - Layer: Design 6-Sponsor Art")

Khung chung: đọc `sky-bo-thiet-ke-giai-chay` (mục 3 Ma trận quyền lợi nhà tài trợ, mục 4 Sponsor Art). Lớp này sở hữu ma trận (lưu trong thư mục Sponsor Art của giải) và các thiết kế RIÊNG cho từng nhãn.

## 1. Sản phẩm
- Trang tổng hợp (artifact, in được A4 ngang): đầu trang là Bộ đầu vào chung, tiếp theo là ma trận chép nguyên văn kèm giải nghĩa mọi chữ viết tắt của bảng gốc; thẻ thiết kế mã `SA-<nhóm>.<số>`, mỗi thẻ ghi quyền lợi hợp đồng nó thực hiện, dòng ma trận nguồn, người duyệt bên nhãn, trạng thái (Đang làm / Cần chốt / Bên khác làm / Tạm dừng / Xong); bảng đếm theo nhãn và trạng thái.
- Bộ thiết kế riêng từng nhãn lớn (ví dụ bộ Coolmate có phiên bản riêng).
- Báo cáo trả quyền lợi sau giải và album ảnh nghệ thuật cho từng nhãn — đúng Key Visual.

## 2. Luật
- Mỗi ấn phẩm đúng tập nhãn ma trận, không thiếu không thừa. Nhãn không có quyền hoặc chưa ký thì bỏ khỏi mọi ấn phẩm chung và bỏ thẻ riêng của nhãn đó.
- Việc thuộc lớp khác (trang sổ tay, tin Zalo, bài đăng → lớp 5; gian hàng, cờ, biển dựng → lớp 3 làm hạng mục, lớp này làm mẫu): ghi "Bên khác làm", không làm trùng.
- Logo nhãn giữ màu gốc. Riêng nhãn đồng hành trong cụm logo giải (ví dụ Coolmate ở Cao Bằng 2026): chữ nhãn được CÁCH ĐIỆU và phối với Key Visual, không dán bản đen trắng gốc trên nền trắng.
- Danh vị lệch giữa ma trận, hợp đồng và lời Giám đốc: tạm theo ma trận, liệt kê đủ ba nguồn trong "Cần chốt". Không tự sửa bảng của bộ phận bán hàng.
- Không gửi gì cho nhãn hay nhà in; soạn sẵn, Giám đốc duyệt.

## 3. Agent soát lỗi độc lập (luôn hai lượt)
- **Lượt một**: mở trang bằng Playwright, đọc dữ liệu `const DATA=`, so tập nhãn từng thẻ với ma trận (đọc bằng openpyxl), kiểm ma trận chép lại khớp từng ô, cộng lại bảng đếm, soi logo có bị đổi màu, danh vị, chữ viết tắt chưa giải nghĩa.
- **Lượt hai**: chỉ kiểm các lỗi lượt một đã sửa + đếm lại toàn bộ.
Mẫu lệnh: chỉ đọc, tiếng Việt, không viết tắt, ngắn gọn, kết luận một dòng ĐẠT/CHƯA ĐẠT kèm danh sách lỗi.

## 4. Ví dụ — Ultra Trail Cao Bằng 2026
Ma trận `RJ NEW LOOK/2026 UTCB Sponsor Art/UTCB2026 - Ma tran quyen loi hien thi nha tai tro v2 20261107.xlsx` (9 nhãn có quyền hiển thị; Nagen, PandaFit chưa đặt). Trang tổng hợp bản 3 (74 thiết kế), bộ Coolmate bản 7.0. Còn chờ chốt danh vị Coolmate, Revive, BBetter, H-Mosaic.

## Thay đổi bản này
- 08/11/2026: bản đầu, đúc kết từ task Sponsor Art Ultra Trail Cao Bằng 2026.