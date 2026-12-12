---
name: skill-chay-chien-dich
description: "[skill] chay chien dich — Phát hành chiến dịch bán vé giải chạy Race Jungle / Sky Paths theo kế hoạch đã duyệt: gửi thư hàng loạt qua Resend từ Sky Paths <support@skypaths.vn>, gửi tin Zalo ZNS từ Official Account, dựng quảng cáo Meta ở trạng thái tạm dừng, đăng bài, gửi tài liệu và mã cho đại lý. Mọi bước ra ngoài đều chạy thử trước và chờ câu duyệt. Dùng khi nghe 'chạy chiến dịch', 'gửi thư cho khách', 'bắn ZNS', 'lên quảng cáo', 'phát hành'."
---

# [skill] chay chien dich — phiên bản 1.0 (12/12/2026)

Luồng 2 trong nhóm "chiến dịch". Đọc kế hoạch từ `[skill] len ke hoach chien dich`.

## 0. Hợp đồng và an toàn

**LÀM:** chuẩn bị từng lượt phát hành, chạy thử, chờ duyệt, phát hành, ghi nhật ký.
**KHÔNG LÀM:** không viết nội dung mới, không tự chọn danh sách người nhận, không tự đổi giờ, không tự tăng ngân sách.

🔴 **Gửi thư, gửi Zalo, bật quảng cáo đều không lấy lại được và có thể tốn tiền thật.** Mỗi lượt chỉ làm khi đủ hai điều: người giao việc **đã xem bản thử thật** (thư thử vào hộp thư của họ, tin thử vào số điện thoại của họ, bản xem trước quảng cáo) **và đã nói câu duyệt** sau lúc nhận bản thử.

### Đầu vào — thiếu thì DỪNG và hỏi
Kế hoạch đã duyệt · nội dung đã duyệt (từ `[skill] viet content`) · mã đã tạo (từ `[skill] tao ma giam gia`) · danh sách người nhận do người giao việc chỉ định · hộp thư và số điện thoại nhận bản thử.

### Đầu ra
Tệp `NHAT KY CHAY - <TEN_CHIEN_DICH>_v<số>.md`: mỗi lượt một dòng (giờ, kênh, số người, mã lượt gửi hay mã quảng cáo, người duyệt, kết quả).

## 1. Thư hàng loạt qua Resend

Người gửi luôn `Sky Paths <support@skypaths.vn>`. Tên miền skypaths.vn đã xác minh. Không dùng Brevo, không dùng đuôi `@racejungle.com`.

1. **Hạn mức:** gọi `get-usage`. Số người nhận lớn hơn số thư còn lại trong tháng → dừng, báo.
2. **Chọn chế độ:** dưới 1.000 người, một nội dung → gửi theo danh sách (broadcast). Từ 1.000 người hoặc mỗi người một nội dung → gửi từng thư theo lô trên máy thật.
3. **Làm sạch danh sách** theo thứ tự: khử trùng (viết thường, bỏ khoảng trắng) → bỏ người trong sổ huỷ nhận thư → bỏ người trong danh sách chặn của Resend (`list-suppressions`, lấy hết các trang) → bỏ địa chỉ trả về cứng lượt trước. Báo năm con số: tổng, thiếu họ tên, trùng, loại vì huỷ nhận, loại vì chặn.
4. **Tệp người nhận** ba cột `EMAIL,FIRSTNAME,LASTNAME`; lời chào phải đủ họ đệm và tên.
5. **Thân thư:** bảng 600px, CSS viết trong thuộc tính `style`, nền `#eef1ed`, đầu thư `#12352a`, nút `#e2622a`; có dòng "Huỷ nhận thư" (`{{{RESEND_UNSUBSCRIBE_URL}}}` khi gửi theo danh sách; `mailto:support@skypaths.vn?subject=HUY%20NHAN%20THU` khi gửi từng thư). Tiêu đề khớp ở ba chỗ: thẻ tiêu đề, dòng tiêu đề lớn, trường tiêu đề gửi.
6. **Tạo bản nháp:** `create-segment`, nạp người nhận, `create-broadcast` (không gọi `send-broadcast`). Đọc lại bằng `get-broadcast`: trạng thái nháp, đúng người gửi.
7. **Gửi thử** bằng `send-email` vào hộp thư người duyệt, tiêu đề thêm `[THU] `, thay tay các biến họ tên và đường dẫn huỷ nhận.
8. **Chờ câu duyệt.**
9. **Hẹn giờ:** `send-broadcast` với giờ hẹn (giờ Việt Nam trừ 7 = giờ quốc tế). Đọc lại: trạng thái đã hẹn giờ, đúng giờ.
10. Lượt lớn đầu tiên trên tên miền mới: gửi tăng dần 500 → 2.000 → 5.000 → phần còn lại, mỗi lô cách nhau ít nhất một ngày.

## 2. Tin Zalo ZNS từ Official Account Race Jungle

1. Đọc tham số mẫu: `GET https://business.openapi.zalo.me/template/info/v2?template_id=<mã mẫu>`; ghi tên, kiểu, độ dài tối đa từng tham số.
2. **Đọc thân mẫu** (đường dẫn xem trước) và ghép thử câu hoàn chỉnh. Tham số kiểu số chỉ ghi số trần (mẫu đã có `%` thì không thêm `%`). Ngày ghi `dd/mm/yyyy`.
3. Kiểm dữ liệu: số điện thoại 10 số bắt đầu bằng 0, không trùng, đủ tham số, không vượt độ dài.
4. Tính chi phí = số tin × giá mẫu; đọc hạn mức còn lại `GET /message/quota` (con số quyết định là hạn mức **tính phí** trong ngày, không phải số tin khuyến mại miễn phí).
5. Gửi một tin thật vào số điện thoại người duyệt. **Chờ câu duyệt cả nội dung lẫn tổng chi phí.**
6. Chạy lô trên máy thật bằng công cụ gửi lô có ghi tiến độ từng dòng và tự lấy lại token mỗi 40 phút. Không dùng công cụ cũ `zalo_zns.py` cho lô trên 200 tin. Tốc độ bình thường khoảng 80 tin mỗi phút.
7. Báo tiến độ mỗi 60 phút. Hạn mức đứng yên mà tiến độ vẫn chạy → nghi hết tiền ví, xem mã lỗi `-137`, có thì dừng và báo.

Khoá Official Account nằm ở tệp `zalo_oa_secret.json` trong thư mục Sky's SEC. Không in ra.

## 3. Quảng cáo Meta

1. Thẻ ảnh 1:1, 1080×1080, chữ trên ảnh đúng ngôn ngữ thị trường, không vẽ nút lên ảnh.
2. Ảnh phải ở đường dẫn công khai trả mã 200 trước khi tạo quảng cáo.
3. Tạo chiến dịch → nhóm quảng cáo (ngân sách ngày bằng đồng, chỉ Facebook và Instagram, bỏ mạng đối tác) → quảng cáo, **tất cả ở trạng thái tạm dừng**. Tên có tiền tố chiến dịch.
4. Lời quảng cáo không nhắc giảm giá; đường dẫn đích có tham số theo dõi nguồn.
5. Lấy bản xem trước (điện thoại Facebook và Instagram), gửi người duyệt.
6. **Chờ câu duyệt** rồi bật từ trên xuống: chiến dịch → nhóm → quảng cáo.
7. Không đổi ngân sách ngày giữa ngày (Meta tự tạm dừng nhóm). Mẫu quảng cáo không sửa được: muốn sửa thì tạo mới, tạm dừng cái cũ.

Công cụ quảng cáo Meta cần đăng nhập trước; chưa đăng nhập thì báo người dùng, không tìm đường khác.

## 4. Bài mạng xã hội, đại lý, KOL
- Bài trang giải: đăng hoặc hẹn giờ trên công cụ của trang, theo bảng lịch. Đăng xong ghi đường dẫn bài.
- Đại lý: gửi tài liệu bán (ảnh, bài mẫu, mã riêng, đường dẫn đăng ký có mã đại lý) qua kênh đã thống nhất; không gửi bảng hoa hồng của đại lý này cho đại lý khác.
- KOL: chỉ gửi khi đã có hợp đồng; ghi hạn đăng và đường dẫn có mã của KOL.

## 5. Sau mỗi lượt
Ghi một dòng vào nhật ký chạy. Báo người giao việc: đã làm gì, lúc mấy giờ, bao nhiêu người, còn gì chờ duyệt. Chuyển `[skill] theo doi chien dich`.

## 6. Lỗi đã mắc
| Lỗi | Cách tránh |
|---|---|
| Gửi khi chưa có câu duyệt | chỉ coi là duyệt khi có câu nói rõ, sau lúc nhận bản thử |
| Đổi tiêu đề thư ở một chỗ | sửa đủ ba chỗ |
| Gửi vào danh sách chưa làm sạch → 2,36% trả về cứng | làm sạch trước mọi lượt |
| Điền `29%` vào tham số số của mẫu Zalo | số trần |
| Hiểu sai hạn mức Zalo miễn phí là trần gửi | đọc hạn mức tính phí trong ngày |
| Chạy lại lô thư sau hơn 24 giờ mà không lọc người đã nhận | lọc theo báo cáo lô trước |
