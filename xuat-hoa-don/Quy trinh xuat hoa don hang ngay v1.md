# Quy trình xuất hoá đơn hằng ngày của Sky Paths — bản 1 (11/12/2026, bản nháp)

Chủ kho dạy ngày 11/12/2026, giờ Việt Nam. **Bản nháp: còn các câu hỏi ở mục 4 chưa trả lời, chưa được chạy.**

## 1. Lịch chạy
- Mỗi ngày lúc **00 giờ 00** (giờ Việt Nam).
- Kết quả cuối: các hoá đơn ở trạng thái **nháp** trên phần mềm hoá đơn Viettel; **chị Ngoan** kiểm tra và **ký số phát hành lúc 8 giờ 30 sáng hôm sau**.

## 2. Các bước chủ kho dạy
1. Mở Chrome (đã đăng nhập sẵn) vào trang hoá đơn nháp của Viettel: https://vinvoice.viettel.vn/invoice-management/invoice-draft
2. Chọn **Import hoá đơn**.
3. Chọn mẫu (chỉ có một): **1/001 - Hoá đơn giá trị gia tăng**, ký hiệu **C26TSP**. Ô "Hàng hoá đặc trưng" để trống.
4. Bấm **Tải file mẫu** để lấy tệp mẫu import (bản đã lưu: `mau/Mau import Viettel 1-001 C26TSP tai ngay 20261211 v1.xls`).
5. Vào **Haravan**, lấy danh sách **đơn hàng đã thanh toán thành công**. **Loại đơn thử nghiệm** (đơn thử nghiệm được ghi trong phần ghi chú của đơn).
6. **Khớp với CRM** (hệ quản trị Sky Paths) xem có đúng không.
7. Đơn nào đúng và chuẩn thì đó là **hoá đơn cần xuất của hôm nay**.
8. Ghi **nội dung hoá đơn**: "Phí tham gia giải chạy", kèm mã ở trường `race_jungle_ref` của đơn, tên giải, cự ly, số tiền, mã đơn hàng.
9. Điền dữ liệu vào tệp mẫu import.
10. Quay lại trang hoá đơn → **Chọn file** → tải lên → **Import**.
11. **Nhắn Zalo cho chị Ngoan** vào kiểm tra và ký số phát hành lúc 8 giờ 30 sáng hôm sau.

## 3. Tệp mẫu import Viettel (mẫu 1/001, ký hiệu C26TSP)
- Một trang tên "Thông tin hóa đơn". Dòng 1 đến 7 là tiêu đề và lưu ý; dòng 8 nhóm cột; dòng 9 tên cột tiếng Việt; dòng 10 tên cột kỹ thuật; dòng 11 là dòng ví dụ của Viettel (dữ liệu giả, phải xoá khi điền).
- Trường bắt buộc (có dấu sao): Nhóm hoá đơn, Hình thức thanh toán, Thanh toán, Loại tiền, Tên hàng hoá hoặc dịch vụ, Thành tiền, Thuế giá trị gia tăng (phần trăm). Bắt buộc một trong hai: Họ tên hoặc Tên đơn vị.
- Thuế suất nhận các giá trị: -5, -4, -3, -2, -1, 0, 5, 8, 10.
- Có cột Tên Tỉnh/Thành phố và Tên Xã/Phường (theo đơn vị hành chính mới, không còn cấp huyện).

## 4. Câu hỏi còn mở (chờ chủ kho trả lời)
Xem tin nhắn trong phiên ngày 11/12/2026. Trả lời xong sẽ ghi vào bản 2.

## 5. Liên quan
- Skill nền `sky-xuat-vat` (lập danh sách tiền thật đã về tài khoản, gửi kế toán qua thư). Quan hệ giữa quy trình này và skill đó: chờ chủ kho trả lời.
- Haravan: skill `sky-haravan-api` (luật kho: đi API trước, Chrome là đường dự phòng).
- CRM: skill `sky-crm-skypaths` (admin.skypaths.vn).
- Zalo: skill `sky-zalo`.
