---
name: skill-theo-doi-chien-dich
description: "[skill] theo doi chien dich — Theo dõi một chiến dịch bán vé giải chạy Race Jungle / Sky Paths đang chạy: đọc số đơn và vé đã thanh toán (hệ quản trị, Haravan), lượt dùng mã, kết quả thư Resend, kết quả tin Zalo ZNS, chi tiêu và lượt bấm quảng cáo Meta; so với mục tiêu ngày và ngưỡng trong kế hoạch; đề xuất điều chỉnh giữa chừng. Dùng khi nghe 'chiến dịch đang thế nào', 'báo cáo chiến dịch hôm nay', 'mã dùng bao nhiêu rồi', 'quảng cáo có ăn không'. Chỉ đọc và đề xuất."
---

# [skill] theo doi chien dich — phiên bản 1.0 (12/12/2026)

Luồng 3 trong nhóm "chiến dịch".

## 0. Hợp đồng

**LÀM:** đọc số, so mục tiêu, báo cáo, đề xuất điều chỉnh.
**KHÔNG LÀM:** không tự tắt mã, không tự dừng hay đổi ngân sách quảng cáo, không tự gửi thêm. Điều chỉnh nào được duyệt thì chuyển `[skill] chay chien dich` (gửi, bật) hoặc `[skill] tao ma giam gia` (mã).

### Đầu vào — thiếu thì DỪNG và hỏi
Kế hoạch chiến dịch (mục tiêu, tiền tố, ngày bắt đầu, ngày kết thúc, ngưỡng) · danh sách giải và mã hệ quản trị · nhật ký chạy.

### Đầu ra
Báo cáo ngắn mỗi lần (mặc định mỗi ngày 18:00 giờ Việt Nam, hoặc khi được hỏi), lưu `THEO DOI - <TEN_CHIEN_DICH> - <năm tháng ngày>_v<số>.md`.

## 1. Nguồn số

| Số | Nguồn | Cách đọc | Bẫy |
|---|---|---|---|
| Vé, đơn | hệ quản trị (`admin.racejungle.com` hoặc `admin.skypaths.vn`): `/orders`, `/registrations` | lọc ngày tạo trong khoảng chiến dịch; ngày tạo lưu giờ quốc tế (00:00 giờ Việt Nam = 17:00 hôm trước giờ quốc tế); vé "đã đăng ký" chỉ tính trạng thái CONFIRMED, đơn chỉ tính đã thanh toán | tổng tiền trên hệ quản trị là **giá niêm yết**, không phải tiền thực thu; đơn web chờ thanh toán ghi 0 đồng |
| Tiền thực thu | Haravan, đơn đã thanh toán (`haravan_api.py don --tu <ngày> --thanh-toan paid`) | cộng tiền thực trả | đối chiếu sao kê ngân hàng khi chốt |
| Lượt dùng mã | Haravan (`ma-giam-gia --code`), hệ quản trị (`timesUsed`) | theo tiền tố chiến dịch | mã hết hạn vẫn hiện "active" trên hệ quản trị |
| Thư | Resend: `list-broadcasts`, `get-broadcast`, `list-emails` lọc thẻ chiến dịch, `get-email-metrics` | tới nơi, trả về cứng, chậm tới nơi, báo thư rác, huỷ nhận | tên miền skypaths.vn chưa bật theo dõi mở và bấm (tính tới 05/12/2026): ghi "chưa đo", không ghi 0 |
| Tin Zalo | tệp tiến độ lô và `GET /message/quota` | số thành công, phân bổ mã lỗi | |
| Quảng cáo | Meta, **cả hai** tài khoản (đuôi 9097 giờ Singapore, đuôi 2768 giờ Việt Nam) | chi tiêu, lượt tiếp cận, lượt bấm đường dẫn, chi phí mỗi lượt bấm, theo từng chiến dịch | tài khoản 9097 đặt lại ngày lúc 23:00 giờ Việt Nam |

Script đọc dùng chung với `[skill] tao ma giam gia` (thư mục `scripts/` của kỹ năng đó), chỉ dùng lệnh đọc.

## 2. Các bước
1. Đọc số từ mọi nguồn ở mục 1. Nguồn nào lỗi → ghi "chưa đọc được" và lý do, không bỏ trống.
2. Tính: vé hôm nay · vé luỹ kế · % mục tiêu · tốc độ cần mỗi ngày cho số ngày còn lại · chi phí mỗi vé từng kênh (chi tiêu ÷ vé có mã hoặc nguồn của kênh đó).
3. So ngưỡng trong kế hoạch. Đánh dấu 🔴 chạm ngưỡng xấu · 🟡 đang tụt · 🟢 đúng hướng.
4. Đề xuất tối đa 3 điều chỉnh, mỗi điều có: làm gì, vì sao (số nào), tốn bao nhiêu, ai làm. Ví dụ: dồn ngân sách sang nhóm quảng cáo có chi phí mỗi lượt bấm thấp nhất; gửi nhắc hạn cho người đã mở thư mà chưa mua; đổi câu móc.
5. Một lượt soát số độc lập trước khi gửi.
6. Gửi báo cáo cho chủ giải; chờ duyệt từng điều chỉnh.

## 3. Mẫu báo cáo
```
[Chiến dịch <TEN>] ngày <dd/mm> — <ngày thứ x / tổng y>
Vé đã thanh toán: hôm nay A · luỹ kế B / mục tiêu C (D%) · cần E vé mỗi ngày
Tiền thực thu (Haravan): ... · Giá niêm yết (hệ quản trị): ...
Mã: <mã> dùng N lượt ...
Thư: gửi · tới nơi · trả về cứng % · báo thư rác %
Zalo: thành công · lỗi (mã lỗi chính)
Quảng cáo: chi · lượt bấm · chi phí mỗi lượt bấm · chi phí mỗi vé
Đánh giá: 🔴/🟡/🟢 ...
Đề xuất: 1) ... 2) ... 3) ...
```

## 4. Cổng kiểm
- Đơn đã thanh toán + chờ + hết hạn + huỷ = tổng đơn.
- Tổng chi từng chiến dịch quảng cáo khớp tổng tài khoản (lệch dưới 1%).
- Mọi số tiền có nhãn "giá niêm yết" hoặc "tiền thực thu".
- Đã đọc cả hai tài khoản quảng cáo.
- Báo cáo không chứa token hay mật khẩu.
