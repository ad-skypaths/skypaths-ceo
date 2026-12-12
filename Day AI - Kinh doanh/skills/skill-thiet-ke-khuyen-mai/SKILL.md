---
name: skill-thiet-ke-khuyen-mai
description: "[skill] thiet ke khuyen mai — Thiết kế một chương trình khuyến mại bán vé giải chạy Race Jungle / Sky Paths: chọn cơ chế (giảm giá theo phần trăm hoặc số tiền, đợt giá sớm, giá nhóm, combo nhiều giải, quà tặng, ưu đãi người cũ, mã riêng đại lý, mã sinh nhật), tính tiền thực thu và lãi gộp sau giảm, đặt điều kiện, đặt tên mã, viết phiếu khuyến mại trình chủ giải duyệt. Dùng khi nghe 'làm khuyến mại', 'giảm giá bao nhiêu', 'ưu đãi nhóm', 'combo', 'mã giảm giá cho dịp ...'. Chỉ thiết kế, không tạo mã."
---

# [skill] thiet ke khuyen mai — phiên bản 1.0 (12/12/2026)

Luồng 1 trong nhóm "tạo khuyến mại". Phiếu đã duyệt đi tiếp sang `[skill] tao ma giam gia`.

## 0. Hợp đồng

**LÀM:** đề xuất cơ chế, tính số, viết phiếu khuyến mại.
**KHÔNG LÀM:** không tạo mã, không sửa giá trên Haravan hay hệ quản trị, không công bố khuyến mại.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Nguồn |
|---|---|---|
| 1 | `GIAI` + danh sách cự ly | trang giải |
| 2 | `BANG_GIA` — giá niêm yết từng cự ly, ngày đổi đợt giá | tệp cấu hình giá của giải; không có thì hỏi |
| 3 | `GIA_VON` — chi phí trên mỗi vận động viên từng cự ly (hoặc tỉ lệ lãi gộp mục tiêu) | khối Tài chính; không có thì hỏi, không đoán |
| 4 | `MUC_TIEU` | số vé thêm, khoảng thời gian |
| 5 | `DIP` | Tết, Black Friday, sinh nhật giải, hết đợt giá, mở bán... |
| 6 | `HOA_HONG_DAI_LY` | bảng giá đại lý hiện hành (tệp "Bảng giá đại lý RJ 2026-2027") |

### Đầu ra
Tệp `KM - <GIAI> - <tên khuyến mại> - <năm tháng ngày>_v<số>.md` gồm phiếu khuyến mại (mục 4) và bảng tính. Không ghi đè.

## 1. Thực đơn cơ chế

| Cơ chế | Hợp khi | Rủi ro |
|---|---|---|
| Giảm phần trăm có hạn ngắn (48 đến 72 giờ) | cần dồn đơn nhanh dịp lễ | khách quen chờ khuyến mại, mất giá trị giá niêm yết |
| Giảm số tiền cố định | cự ly đắt, muốn con số dễ nhớ | cự ly rẻ bị giảm quá sâu → chỉ áp cự ly chọn lọc |
| Đợt giá sớm (giá tăng theo mốc) | đầu mùa bán | phải giữ đúng mốc, không kéo dài |
| Giá nhóm (từ N người) | câu lạc bộ, công ty | trùng với đại lý → cần luật rõ ai được |
| Combo nhiều giải | khách chạy cả mùa | tính sai chia doanh thu giữa giải |
| Quà tặng (áo, album ảnh sớm, đưa đón) | không muốn hạ giá | chi phí quà và hậu cần phát quà |
| Ưu đãi người cũ | giữ chân | cần danh sách người cũ sạch |
| Mã riêng đại lý | đại lý tự đẩy bán | phải gắn đúng đại lý để tính hoa hồng |
| Mã sinh nhật | chăm sóc khách | mẫu đã chốt: 20%, không giới hạn lượt, hiệu lực 3 ngày, gắn đại lý nhà |

## 2. Tính số — bắt buộc cho từng cự ly

```
Tiền thực thu   = Giá niêm yết − Giảm giá
Lãi gộp mỗi vé  = Tiền thực thu − Giá vốn
Hoà vốn thêm    = Số vé thêm cần bán để bù phần giảm cho người vốn đã mua giá gốc
```
- Nếu khách mua qua đại lý có mã: trừ thêm hoa hồng đại lý.
- Phí cổng thanh toán Haravan: đọc theo hợp đồng hiện hành, không đoán.
- **Ngưỡng dừng:** lãi gộp mỗi vé âm ở bất kỳ cự ly nào → không đề xuất, trừ khi chủ giải nói rõ chấp nhận lỗ cho mục tiêu khác.
- Giảm giá không được sâu hơn giá đại lý (đại lý sẽ mất khách) — so với bảng giá đại lý.

## 3. Đặt tên mã
- Chữ in hoa, không dấu, không khoảng trắng, 6 đến 15 ký tự.
- Dạng `<DỊP><NGÀY HOẶC SỐ><GIẢI>` ví dụ `TET27UTHG`, `KM29`. Mã đại lý thêm tên đại lý.
- Tiền tố chung cho cả chiến dịch để sau này lọc và đóng được (ví dụ mọi mã đợt này bắt đầu `KM29`).
- Kiểm mã chưa từng tồn tại (đọc danh sách mã trên hệ quản trị và Haravan trước).

## 4. Phiếu khuyến mại (trình duyệt)
| Mục | Nội dung |
|---|---|
| Tên chương trình | |
| Giải và cự ly áp dụng | |
| Cơ chế + mức | ví dụ giảm 15% |
| Mã | tên mã, tiền tố chiến dịch |
| Bắt đầu – kết thúc | giờ Việt Nam, ghi rõ giờ phút |
| Số lượt tối đa | tổng và mỗi khách |
| Đơn tối thiểu | |
| Gắn đại lý | đại lý nhà (không hoa hồng) hay đại lý cụ thể |
| Nơi tạo mã | hệ quản trị (nếu cần theo dõi đại lý, hoa hồng) hay chỉ Haravan |
| Có cộng dồn với mã khác không | |
| Bảng tính từng cự ly | giá niêm yết · giảm · thực thu · giá vốn · lãi gộp |
| Ước số vé thêm và doanh thu thêm | |
| Ai duyệt | chủ giải |

## 5. Các bước
1. Đọc đầu vào, kiểm bảng giá là bản mới nhất.
2. Đề xuất 2 đến 3 phương án cơ chế, mỗi phương án có bảng tính.
3. Khuyến nghị một phương án, nói rõ vì sao.
4. Viết phiếu khuyến mại cho phương án được chọn.
5. Một lượt soát số độc lập (người khác hoặc agent khác tính lại bảng).
6. Trình chủ giải. **Chỉ khi có câu duyệt rõ ràng** mới chuyển `[skill] tao ma giam gia`.

## 6. Lỗi đã mắc
- Mã hết hạn theo ngày vẫn hiện "đang hoạt động" trên hệ quản trị; nơi áp mã thật là Haravan → khi thiết kế luôn ghi ngày tắt và người tắt.
- Haravan không có ngày kết thúc bán cho từng sản phẩm → đóng đợt giá phải có người làm đúng ngày.
- Lấy doanh thu từ tổng tiền trên hệ quản trị → đó là giá niêm yết, không phải tiền thực thu.
