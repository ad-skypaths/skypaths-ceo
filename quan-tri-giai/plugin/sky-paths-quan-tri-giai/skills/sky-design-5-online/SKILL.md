---
name: "sky-design-5-online"
description: "Lớp Thiết kế 5 — ấn phẩm trực tuyến của một giải chạy: danh mục theo nền tảng, trang tổng hợp có hình mẫu, lịch đăng tính ngược, nhãn nhà tài trợ theo ma trận."
---

# Lớp Thiết kế 5 — Ấn phẩm trực tuyến (task "[skill] RJ D - Layer: Design 5-Online")

Khung chung: đọc `sky-bo-thiet-ke-giai-chay`. Chỉ ấn phẩm xuất bản trực tuyến quanh giải; tách hẳn khỏi ấn phẩm in (lớp 4). Thiết kế bài đăng đơn lẻ thì dùng thêm `sky-thiet-ke-poster-mang-xa-hoi`.

## 1. Sản phẩm
- Danh mục (Excel): mã, tên, nền tảng, kích thước, vùng an toàn, số bản, ngày đăng tính ngược từ ngày giải, nhãn tài trợ, người làm nội dung, trạng thái. Tab đầu: Bộ đầu vào chung.
- Trang tổng hợp (artifact): mỗi ấn phẩm một thẻ có hình mẫu đúng kích thước, trang tự đếm logo trên từng mẫu, không tràn ngang trên điện thoại; cuối trang "Các quyết định tự đưa ra".
- Lưu `RJ NEW LOOK/<MaGiai><Nam> Ấn phẩm Online/`, bản cũ vào Old.

## 2. Nhóm ấn phẩm thường có
Ảnh bìa trang, nhóm, sự kiện Facebook · bài thông báo, đếm ngược, lịch trình, cung đường · sổ tay trực tuyến (bản đầy đủ và bản điện thoại) · đầu thư điện tử và mẫu thư · tin Zalo (mẫu phải chờ Zalo duyệt, để dư ngày) · khối nhà tài trợ trên web · khung ảnh đại diện · màn LED · khung cuối video · ảnh kết quả, chúc mừng về đích · bài giới thiệu và cảm ơn nhà tài trợ.

## 3. Luật
- Nhãn tài trợ ĐÚNG ma trận từng hạng mục (ảnh bìa, web, sổ tay có tập nhãn riêng). Bài giới thiệu: mỗi nhãn một thẻ, đúng số bài hợp đồng. Nhãn có bài cảm ơn riêng thì không vào bài cảm ơn chung.
- Dải nhà tài trợ trên ảnh bìa nằm trong vùng hiện trên điện thoại (không bị cắt).
- Chữ in hoa có dấu mũ PHẢI dùng phông của giải; phông thân bài (ví dụ Montserrat) viết in hoa sẽ hiện dấu mũ thường → nhãn nhỏ chuyển sang chữ thường.
- Hoạ tiết trang trí không được che dấu chữ; danh vị không đè lên logo.
- Nền tối chỉ ở ấn phẩm quy chuẩn cho phép (màn LED, khung cuối video); ngoài ra xin ngoại lệ từ lớp 1.
- Không tự đăng, không tự gửi thư, không tự chạy quảng cáo.

## 4. Agent soát lỗi độc lập
- **Soát ấn phẩm trực tuyến**: kích thước từng nền tảng, vùng an toàn, chữ có dấu, màu, tỷ lệ tối (đọc tệp số đo), tràn trang trên điện thoại.
- **Soát nhà tài trợ**: đọc ma trận bằng openpyxl, đếm tay logo trên từng ảnh mẫu, so với trường nhãn yêu cầu, kiểm số bài từng nhãn và danh vị.
Mẫu lệnh: chỉ đọc, tiếng Việt, không viết tắt, kết luận ĐẠT/CHƯA ĐẠT kèm danh sách lỗi. CHƯA ĐẠT → sửa → BẮT BUỘC gọi lượt hai (đã từng bỏ sót).

## 5. Ví dụ — Ultra Trail Cao Bằng 2026
Bản 2 ngày 07/11: 64 ấn phẩm, `UTCB2026_AnPhamOnline_TongHop_20261107_v2.html`. Ảnh bìa, web, sổ tay: 8 nhãn (không có Revive). Bài cảm ơn riêng Coolmate; cảm ơn chung 7 nhãn.

## Thay đổi bản này
- 08/11/2026: bản đầu, đúc kết từ task ấn phẩm trực tuyến Ultra Trail Cao Bằng 2026.