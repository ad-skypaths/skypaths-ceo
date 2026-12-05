---
name: "sky-livescore-orches"
description: "Khối Kết quả trực tiếp (LIVESCORE-ORCHES) của giải chạy Race Jungle / Sky Paths: trang Live nội bộ, trang kết quả công khai không số điện thoại, tin về đích cho vận động viên."
---

# Khối Kết quả trực tiếp (LIVESCORE-ORCHES)

Chữ dùng: DNF = bỏ cuộc · DNS = không xuất phát · DSQ = bị loại · giờ COT = giờ muộn nhất phải RỜI trạm.

## 0. Luật
- Không viết tắt khi báo chủ giải; giải thích chữ tắt ở lần đầu.
- Trang nội bộ có số điện thoại: chỉ chia theo tên người, không mở công khai.
- Trang công khai: KHÔNG có số điện thoại, thư, căn cước, hộ chiếu, lý do y tế.
- Không tự sửa dữ liệu trên hệ thống tính giờ. Kết quả chính thức là của đơn vị tính giờ sau khi trọng tài trưởng ký.
- Mọi tin gửi vận động viên chỉ gửi khi chủ giải bảo gửi.
- Đóng tab trình duyệt sau mỗi việc.

## 1. Đầu vào
- Hồ sơ giải: mã giải trên hệ thống tính giờ, bảng trạm bản đang dùng, lịch xuất phát, giờ đóng đích từng cự ly.
- Tệp xuất dữ liệu chip mỗi lượt (do skill sky-timing-live-quan-tri lấy).

## 2. Trang Live nội bộ
Dùng nguyên quy trình của sky-timing-live-quan-tri (lấy dữ liệu, đăng artifact, cảnh báo an toàn). Khối này chỉ giữ lịch và kiểm trang chạy.

## 3. Trang kết quả công khai
1. Từ cùng tệp dữ liệu, lọc ra: số đeo, tên, cự ly, giới, nhóm tuổi, quốc gia, đội, giờ qua từng trạm có máy đo, trạng thái (đang chạy / về đích / DNF / DSQ / DNS).
2. Bỏ người quét cuối, người dẫn tốc độ khỏi bảng xếp hạng.
3. Xếp hạng tạm thời theo cự ly, giới, nhóm tuổi; ghi rõ "kết quả tạm thời" cho đến khi đơn vị tính giờ chốt.
4. Đăng thành artifact riêng (khác trang nội bộ); trước khi đăng, kiểm không còn cột nhạy cảm.
5. Chủ giải tự chia sẻ đường dẫn.

## 4. Tin về đích
1. Mẫu tin: chúc mừng, cự ly, giờ về đích tạm thời, hạng tạm thời, đường dẫn kết quả, lịch trao giải.
2. Tạo bản nháp qua sky-gui-zns-oa hoặc sky-gui-mail-hang-loat-resend; chủ giải duyệt mới gửi.
3. Không gửi cho người DNF, DSQ.

## 5. Sau giải
- Khi đơn vị tính giờ chốt: thay trang công khai bằng kết quả chính thức, bỏ chữ "tạm thời".
- Lưu tệp kết quả cuối vào hồ sơ giải, bản cũ vào thư mục "Old Ket qua".

## 6. Báo cáo
Mỗi lượt: giờ cập nhật, số đang chạy / về đích / DNF theo cự ly, trang nào đã cập nhật, lỗi gặp phải.