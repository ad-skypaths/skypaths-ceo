# Quy trình xuất hoá đơn hằng ngày của Sky Paths — bản 4 (12/12/2026)

## 0. Quyết định của chủ kho ngày 12/12/2026 (giờ Việt Nam)
- Việc xuất hoá đơn hằng ngày **tách thành một dự án mới, chỉ chạy trên máy Mac của chủ kho**. Không chạy trên máy ảo đám mây.
- **Tệp hoá đơn tạo ra lưu riêng, tách bạch** trên Shared Drive đã đồng bộ về máy:
  `/Users/haividai/Library/CloudStorage/GoogleDrive-1@ultratrail.vn/Bộ nhớ dùng chung/SKY HR & FINANCE/01 FINANCE/01 Kế toán/01 Hoá đơn`
- Bản quy trình đầy đủ mới nhất trước quyết định này là **bản 8, nằm trên máy Mac** (`Documents/Sky Paths/[DẠY AI]/xuat-hoa-don/Quy trinh xuat hoa don hang ngay v8.md`), do luồng "Xuất hoá đơn hằng ngày" viết. Kho mới có bản 2. Dự án mới lấy **bản 8 làm gốc**.
- Lịch 00 giờ 00 trên đám mây (tên "Xuất hoá đơn hằng ngày") đã tắt từ 12/12/2026 khoảng 11 giờ 38; giữ nguyên, không bật lại.

## 1. Hệ quả cần biết
- **Chủ kho chốt 12/12/2026: máy Mac mở liên tục** (cắm sạc, không gập nắp) để lịch 00 giờ 00 chạy. Bật tuỳ chọn không cho máy tự ngủ khi cắm sạc (System Settings, Battery hoặc Energy).
- Bước Haravan và CRM vẫn dùng API (chạy được trên máy Mac).
- Viettel vInvoice và Zalo làm qua Chrome đã đăng nhập trên máy Mac.

## 2. Chỗ lưu tệp (chủ kho chốt 12/12/2026)
- Thư mục riêng trong `01 Hoá đơn`: `00 Xuất hoá đơn Viettel/<năm>.<tháng>/`
  ví dụ `.../01 Hoá đơn/00 Xuất hoá đơn Viettel/2026.12/`
- Tách khỏi các thư mục ngày `<năm>.<tháng>.<ngày>` mà skill `sky-xuat-vat` dùng để lưu ảnh giao dịch ngân hàng. Không ghi vào, không đổi tên, không xoá gì trong các thư mục ngày đó.
- Tên tệp theo ngày của đơn hàng, số phiên bản ở cuối, không ghi đè:
  - Đơn Haravan tải về: `Don Haravan da thanh toan <năm>.<tháng>.<ngày> v1.xlsx`
  - Tệp đã khớp để import: `Xuat hoa don Sky Paths <năm>.<tháng>.<ngày> v1.xls`
  - Bản cũ chuyển vào `Old Xuat hoa don <năm>.<tháng>` ngay cạnh.
- Nhật ký chạy hằng ngày: `00 Xuất hoá đơn Viettel/Nhat ky xuat hoa don.md`.

## 3. Các bước (giữ như bài dạy ngày 11/12/2026, chi tiết theo bản 8 trên máy Mac)
1. Lúc 00 giờ 00, lấy đơn Haravan đã thanh toán của ngày hôm trước, loại đơn thử nghiệm.
2. Khớp với CRM Sky Paths.
3. Điền tệp mẫu import Viettel (mẫu 1/001, ký hiệu C26TSP), nội dung "Phí tham gia giải chạy" kèm mã `race_jungle_ref`, giải, cự ly, số tiền, mã đơn.
4. Lưu tệp vào chỗ ở mục 2.
5. Import lên trang hoá đơn nháp Viettel.
6. Nhắn Zalo kèm tệp đã khớp cho chị Ngoan (hoặc nhóm Kế toán nội bộ, theo bản 8) để kiểm tra và ký số lúc 8 giờ 30.
7. Ghi nhật ký.

## 4. Việc còn treo
- Đơn ngày 11/12/2026 (3 đơn) chưa import, chưa báo: dự án mới chạy bù ngày đầu tiên.
- Đẩy bản 8 và công cụ trên máy Mac về kho để lưu lâu dài (mục 3 của CLAUDE.md).
- Đường dẫn Shared Drive trong skill `sky-xuat-vat` đang ghi `Shared drives/`, còn trên máy chủ kho là `Bộ nhớ dùng chung/`: đã gửi yêu cầu cho phiên HỆ THỐNG ngày 12/12/2026 (thư mục `yeu-cau-lien-phien/`).
