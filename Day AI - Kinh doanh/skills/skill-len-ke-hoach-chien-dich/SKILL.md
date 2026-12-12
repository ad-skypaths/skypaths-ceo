---
name: skill-len-ke-hoach-chien-dich
description: "[skill] len ke hoach chien dich — Lên kế hoạch một chiến dịch bán vé giải chạy Race Jungle / Sky Paths: mục tiêu đo được, khách nhắm tới, thông điệp, khuyến mại đi kèm, kênh (thư Resend, Zalo ZNS, quảng cáo Meta, bài mạng xã hội, đại lý, KOL), ngân sách từng kênh, lịch theo ngày, người phụ trách, chỉ số theo dõi và ngưỡng điều chỉnh. Dùng khi nghe 'lên kế hoạch chiến dịch', 'kế hoạch đẩy bán', 'chiến dịch Tết', 'chiến dịch hết đợt giá'. Chỉ lập kế hoạch, không phát hành."
---

# [skill] len ke hoach chien dich — phiên bản 1.0 (12/12/2026)

Luồng 1 trong nhóm "chiến dịch". Kế hoạch đã duyệt đi tiếp sang `[skill] chay chien dich`.

## 0. Hợp đồng

**LÀM:** viết kế hoạch chiến dịch một trang tổng + bảng lịch chi tiết.
**KHÔNG LÀM:** không tạo mã, không gửi, không đăng, không bật quảng cáo, không cam kết chi tiền.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `TEN_CHIEN_DICH` + `TIEN_TO` (dùng chung cho mã, thẻ theo dõi, tên quảng cáo, tên tác vụ hẹn giờ) | `TET27` |
| 2 | `GIAI` | một hoặc nhiều giải, kèm mã hệ quản trị |
| 3 | `MUC_TIEU` — con số | 300 vận động viên đã thanh toán từ 20/01 đến 05/02/2027 |
| 4 | `NGAN_SACH` tổng | 20 triệu đồng |
| 5 | `KHUYEN_MAI` | phiếu đã duyệt từ `[skill] thiet ke khuyen mai`, hoặc "không có" |
| 6 | `Y_TUONG` | thẻ ý tưởng đã chọn từ `[skill] y tuong` |

### Đầu ra
Tệp `KE HOACH - <TEN_CHIEN_DICH> - <năm tháng ngày>_v<số>.md` trong `RJ Marketing/RJ M - <TEN_CHIEN_DICH>/`. Không ghi đè.

## 1. Kênh và chi phí tham khảo (kiểm lại số mới nhất trước khi dùng)

| Kênh | Chi phí | Giới hạn | Ghi chú |
|---|---|---|---|
| Thư Resend từ `Sky Paths <support@skypaths.vn>` | trong gói | 50.000 thư mỗi tháng (tính lại ngày 05); chế độ gửi theo danh sách tối đa 1.000 người lưu | lượt lớn đầu tiên phải gửi tăng dần theo lô; gọi `get-usage` trước |
| Zalo ZNS từ Official Account Race Jungle | khoảng 800 đồng mỗi tin (mẫu khuyến mại 632880) | hạn mức tính phí 20.000 tin mỗi ngày | chỉ gửi bằng mẫu đã được Zalo duyệt; mẫu mới chờ 2–3 ngày |
| Quảng cáo Meta | ngân sách ngày tối thiểu khoảng 26.000 đồng | hai tài khoản: đuôi 9097 (giờ Singapore) và đuôi 2768 (giờ Việt Nam) | tạo ở trạng thái tạm dừng, chủ giải duyệt mới bật |
| Bài mạng xã hội trang giải | 0 đồng | | |
| Đại lý | hoa hồng theo bảng giá đại lý | | gửi tài liệu và mã riêng cho đại lý |
| KOL | theo thoả thuận | | cần hợp đồng, quyền dùng hình |

## 2. Các bước
1. **Mục tiêu:** đổi mục tiêu thành con số theo ngày (bao nhiêu vé mỗi ngày). So với tốc độ bán hiện tại (đọc báo cáo doanh thu ngày).
2. **Khách:** chọn tối đa 3 nhóm khách; mỗi nhóm có nguồn danh sách cụ thể (danh sách người cũ, khách bỏ giỏ, người tương tác trang...).
3. **Thông điệp:** một thông điệp chính cho cả chiến dịch + biến thể theo nhóm khách.
4. **Kênh và ngân sách:** chia ngân sách theo kênh, giữ 10% dự phòng. Ghi chi phí ước tính mỗi vé từng kênh.
5. **Lịch:** bảng theo ngày (mục 3). Có giai đoạn mở màn, duy trì, nhắc hạn (24 giờ và 3 giờ trước khi hết), đóng.
6. **Người phụ trách:** mỗi dòng lịch có một người làm và một người duyệt.
7. **Theo dõi:** chọn chỉ số và ngưỡng điều chỉnh (mục 4).
8. **Rủi ro:** trùng lịch giải khác, hết hạn mức thư, mẫu Zalo chưa duyệt, ảnh chưa có quyền, trang bán vé chưa cập nhật.
9. **Danh sách đóng chiến dịch** viết sẵn ngay từ đầu: mã nào, quảng cáo nào, tác vụ hẹn giờ nào, trang nào phải tắt vào ngày nào.
10. Trình chủ giải duyệt.

## 3. Bảng lịch
| Ngày giờ (giờ Việt Nam) | Kênh | Việc | Nội dung (tệp) | Nhóm khách | Chi phí | Người làm | Người duyệt | Trạng thái |
|---|---|---|---|---|---|---|---|---|

## 4. Chỉ số và ngưỡng điều chỉnh
| Chỉ số | Nguồn | Ngưỡng | Làm gì khi chạm |
|---|---|---|---|
| Vé đã thanh toán mỗi ngày | hệ quản trị, Haravan | dưới 60% mục tiêu ngày, 2 ngày liền | đổi thông điệp, dồn ngân sách sang kênh tốt nhất |
| Lượt dùng mã | Haravan, hệ quản trị | | |
| Chi phí mỗi lượt bấm quảng cáo | Meta | cao gấp đôi trung bình | tạm dừng nhóm quảng cáo kém |
| Thư trả về cứng | Resend | trên 0,5% | dừng gửi, làm sạch danh sách |
| Thư bị báo thư rác | Resend | trên 0,1% | dừng gửi |
| Lỗi tin Zalo | ZNS | tỉ lệ lỗi trên 5% | dừng lô, đọc mã lỗi |

## 5. Cổng kiểm
- Mục tiêu là con số có hạn.
- Tổng chi các kênh không vượt ngân sách.
- Mọi dòng lịch có người làm và người duyệt.
- Tiền tố chiến dịch dùng nhất quán ở mã, thẻ thư, tên quảng cáo, tên tác vụ.
- Có danh sách đóng chiến dịch.
- Mọi số tiền ghi rõ là giá niêm yết hay tiền thực thu.
