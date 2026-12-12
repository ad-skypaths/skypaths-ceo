---
name: skill-ket-thuc-chien-dich
description: "[skill] ket thuc chien dich — Đóng một chiến dịch bán vé giải chạy Race Jungle / Sky Paths sau ngày kết thúc: rà tồn dư (mã giảm giá còn áp được, quảng cáo Meta còn chạy, thư và tin hẹn giờ còn treo, tác vụ hẹn giờ, trang và ảnh công khai, khoá đã dùng, câu chữ khuyến mại trên trang bán vé và máy trả lời tự động), đề xuất tắt từng mục, làm khi được duyệt, rồi viết báo cáo tổng kết bốn nhóm số (chi phí, tiếp cận, chuyển đổi, hiệu quả mã) và bài học. Dùng khi nghe 'đóng chiến dịch', 'kết thúc chiến dịch', 'tổng kết chiến dịch'."
---

# [skill] ket thuc chien dich — phiên bản 1.0 (12/12/2026)

Luồng 4 trong nhóm "chiến dịch".

## 0. Hợp đồng

**LÀM:** rà tồn dư → báo cáo → khi được duyệt từng mục thì tắt, dừng, huỷ → đọc lại xác nhận → tổng kết.
**KHÔNG LÀM:** không tắt, xoá, huỷ thứ gì khi chưa có duyệt cho **đúng mục đó**. Không xoá dữ liệu khách.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `TEN_CHIEN_DICH` + `TIEN_TO_MA` | `KM29` |
| 2 | `NGAY_BAT_DAU`, `NGAY_KET_THUC` (giờ Việt Nam) | 31/08/2026 – 09/09/2026 |
| 3 | `DANH_SACH_GIAI` (mã + mã định danh trên hệ quản trị) | |
| 4 | Kế hoạch và nhật ký chạy của chiến dịch | |

### Đầu ra
Tệp `<TEN_CHIEN_DICH>_TongKet_<năm tháng ngày>_v<số>.md` trong `RJ Marketing/RJ M - <TEN_CHIEN_DICH>/`. Không ghi đè; bản cũ vào `Old <TEN_CHIEN_DICH> TongKet/`. Bố cục: 1) việc cần làm ngay (🔴 mất tiền hoặc mất giá · 🟡 rác vận hành · 🟢 đã sạch) · 2) số liệu tổng kết · 3) bài học · 4) phụ lục lệnh đã chạy.

## 1. Rà tám vùng tồn dư

| # | Vùng | Cách rà | Bẫy |
|---|---|---|---|
| 1 | **Mã giảm giá** (nguy hiểm nhất) | đọc mọi mã khớp tiền tố trên hệ quản trị (lật hết trang) và Haravan; chia ba rổ: còn hiệu lực · quá hạn nhưng còn "active" · đã tắt; ghi lượt dùng từng mã | trạng thái "active" trên hệ quản trị không nói mã còn dùng được hay không; kiểm Haravan |
| 2 | **Quảng cáo Meta** | cả hai tài khoản: chiến dịch đang chạy, chi tiêu hôm nay, chi tiêu cả đợt theo chiến dịch; lọc riêng chiến dịch đang chạy **không có ngày dừng** | chi tiêu rơi vào ngày sau ngày kết thúc ở tài khoản giờ Singapore là bình thường; lấy mã số chiến dịch đầy đủ, không ghép từ số đuôi |
| 3 | **Thư hẹn giờ** | Resend: broadcast trạng thái hẹn giờ sau ngày kết thúc; thư từng người chưa đi | |
| 4 | **Tin Zalo hẹn giờ, lô đang chạy** | tiến trình gửi lô, tác vụ hẹn giờ gửi ZNS | |
| 5 | **Tác vụ hẹn giờ** | danh sách tác vụ hẹn giờ; tác vụ mang tên chiến dịch đề nghị **xoá** (không chỉ tắt); tác vụ thường ngày đang tắt thì ghi số ngày đã lỡ | lịch dạng `0 1 7 9 *` là **mỗi năm** chạy lại, không phải một lần |
| 6 | **Trang, ảnh công khai** | đo mã trả về của cả thư mục **và** một tệp bên trong | thư mục trả 404 chưa chắc tệp bên trong đã gỡ |
| 7 | **Khoá đã dùng** | liệt kê tên khoá và nơi có thể lộ (trò chuyện, kho mã, nhật ký); không ghi giá trị | báo cáo không được chứa chuỗi bắt đầu `EAA`, `xkeysib`, `re_` |
| 8 | **Trang bán vé và máy trả lời tự động** | mở trang bán của từng giải tìm câu chữ khuyến mại sót; hỏi máy trả lời tự động một câu thật "giờ đăng ký có ưu đãi gì không", chép nguyên văn câu trả lời | không kết luận "đã sạch" khi chưa hỏi thật |

## 2. Xử lý tồn dư
1. Gửi bảng tồn dư cho chủ giải, mỗi mục một đề xuất: tắt / dừng / huỷ / xoá / giữ.
2. Chủ giải duyệt mục nào làm mục đó:
   - Mã: `scripts/haravan_api.py tat-ma --id <ID> --yes` (script trong `[skill] tao ma giam gia`), chạy bản xem trước trước.
   - Quảng cáo: tạm dừng chiến dịch; không xoá để giữ số liệu.
   - Thư hẹn giờ: `cancel-broadcast` hoặc `cancel-email`.
   - Tác vụ hẹn giờ: xoá tác vụ của chiến dịch.
   - Trang, ảnh: gỡ qua quy trình triển khai của kho tĩnh.
   - Khoá lộ: báo chủ giải tự xoay khoá.
3. **Đọc lại sau mỗi việc** để xác nhận đã đổi (mã tắt thật trên Haravan, quảng cáo trạng thái tạm dừng...).

## 3. Số liệu tổng kết — đủ bốn nhóm

| Nhóm | Nguồn | Chỉ số |
|---|---|---|
| Chi phí | Meta (cả hai tài khoản) · số tin Zalo × giá · gói thư | chi từng kênh + tổng |
| Tiếp cận | Meta (tiếp cận, lượt bấm) · Resend (tới nơi) · tiến độ Zalo (thành công) | số người chạm tới từng kênh |
| Chuyển đổi | hệ quản trị `/orders`, `/registrations` trong khoảng chiến dịch (đổi giờ Việt Nam sang giờ quốc tế); Haravan cho tiền thực thu | số đơn · số người · số đã thanh toán · tiền thực thu |
| Hiệu quả mã | lượt dùng từng mã | mã nào ăn, mã nào không ai dùng |

Thêm: chi phí mỗi lượt bấm · chi phí mỗi người đăng ký · so với mục tiêu ban đầu.

🔴 Tổng tiền trên hệ quản trị là **giá niêm yết** (đơn web ghi đủ giá web, mã áp bên Haravan; đơn đại lý ghi giá đại lý; đơn chờ ghi 0). Không gọi đó là doanh thu. Tiền thực thu lấy từ Haravan hoặc sao kê.

## 4. Cổng kiểm
- Số mã ba rổ cộng lại = tổng mã đọc được.
- Đã rà cả hai tài khoản quảng cáo; tổng chi theo chiến dịch khớp tổng tài khoản (lệch dưới 1%).
- Đơn đã thanh toán + chờ + hết hạn + huỷ = tổng đơn.
- Mọi số tiền có nhãn "giá niêm yết" hoặc "tiền thực thu".
- Mỗi mục tồn dư có mức 🔴/🟡/🟢 và trạng thái sau xử lý.
- Báo cáo không chứa khoá.

## 5. Phiếu nghiệm thu gửi chủ giải
Chấm 1 đến 5, kèm lý do nếu dưới 4: 1) đủ vùng rà chưa · 2) số liệu tin được không · 3) mức khẩn xếp đúng không · 4) bài học dùng được không · 5) độ sâu đã vừa chưa. Câu nào dưới 4 thì sửa phần đó; câu 2 dưới 4 thì làm lại toàn bộ phần số liệu.

## 6. Bài học — ghi lại cho chiến dịch sau
Ghi vào cuối báo cáo: điều gì hiệu quả (kênh, câu móc, mã), điều gì lãng phí, lỗi vận hành nào đã mắc, đề xuất sửa kỹ năng nào trong bộ 9 luồng.
