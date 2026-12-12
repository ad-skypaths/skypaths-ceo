---
name: skill-viet-content
description: "[skill] viet content — Viết nội dung bán vé cho giải chạy Race Jungle / Sky Paths từ một thẻ ý tưởng: bài đăng Facebook / Instagram / Threads, chữ cho ảnh trượt nhiều thẻ, kịch bản video ngắn TikTok / Reels, thân thư, tin Zalo, lời quảng cáo Meta, bài cho KOL và đại lý. Dùng khi nghe 'viết bài', 'viết content', 'viết caption', 'kịch bản video', 'viết thư', 'viết tin Zalo'. Chỉ viết bản nháp, không đăng."
---

# [skill] viet content — phiên bản 1.0 (12/12/2026)

Luồng 3 trong nhóm "ý tưởng, trend, content". Nhận thẻ ý tưởng từ `[skill] y tuong`.

## 0. Hợp đồng

**LÀM:** viết bản nháp nội dung, có nhiều phương án, có bảng kiểm.
**KHÔNG LÀM:** không đăng, không gửi, không lên lịch. Không thiết kế ảnh (chỉ ghi yêu cầu ảnh cho người thiết kế). Không tự thêm giá, mã giảm giá, quà nếu chưa có trong khuyến mại đã duyệt.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `THE_Y_TUONG` | thẻ từ tệp `Y TUONG - ...md`, hoặc người giao việc nói thẳng |
| 2 | `DINH_DANG` + `KENH` | bài ảnh Facebook / video TikTok / thư Resend / tin Zalo ZNS |
| 3 | `NGON_NGU` | tiếng Việt (mặc định) / tiếng Anh / ngôn ngữ thị trường |
| 4 | `THONG_TIN_GIAI` — ngày, nơi, cự ly, giá đợt hiện hành, đường dẫn đăng ký | đọc từ trang giải và bảng giá, không nhớ |
| 5 | `KHUYEN_MAI` nếu có | mã, mức giảm, hạn, điều kiện — chỉ dùng bản đã duyệt |

### Đầu ra
Tệp `CONTENT - <GIAI> - <tên ý tưởng> - <năm tháng ngày>_v<số>.md`. Không ghi đè. Mỗi tệp có: 3 phương án câu móc · 1 bản chính hoàn chỉnh · 1 bản ngắn · yêu cầu hình ảnh · bảng kiểm đã đánh dấu.

## 1. Giọng văn
- Gần gũi, mạnh mẽ, truyền cảm hứng; xưng "bạn" với khách, "chúng mình" hoặc "Race Jungle" / "Sky Paths" với ban tổ chức (hỏi người giao việc nếu giải dùng nhãn khác).
- Câu ngắn. Mỗi đoạn tối đa 3 dòng trên điện thoại.
- Tiếng Việt có dấu đầy đủ. Không viết tắt (không "VĐV", "BTC", "KM", "ib"). Hạn chế tiếng Anh xen kẽ; từ chuyên môn thì giải thích.
- Biểu tượng cảm xúc: tối đa 3 cái mỗi bài, không đặt giữa câu.
- Tên người gửi thư luôn là `Sky Paths <support@skypaths.vn>`.

## 2. Khung theo định dạng

| Định dạng | Khung | Độ dài |
|---|---|---|
| Bài mạng xã hội | câu móc → bối cảnh / câu chuyện → điều khách được → bằng chứng (con số, lời vận động viên) → lời kêu gọi + đường dẫn | 80 đến 200 chữ; 3 đến 6 từ khoá gắn dấu thăng ở cuối |
| Ảnh trượt nhiều thẻ | thẻ 1 câu móc · thẻ 2 đến n-1 mỗi thẻ một ý · thẻ cuối lời kêu gọi | chữ trên ảnh tối đa 12 chữ mỗi thẻ |
| Video ngắn 15 đến 45 giây | 0–3 giây móc (hình mạnh + chữ lớn) · thân 3–4 cảnh · 3 giây cuối lời kêu gọi | bảng kịch bản: giây · hình · chữ trên màn hình · lời nói · âm thanh |
| Thư | tiêu đề dưới 60 ký tự · dòng xem trước dưới 90 ký tự · lời chào đủ họ và tên · thân · một nút bấm chính · chân trang có dòng huỷ nhận thư | thân dưới 200 chữ |
| Tin Zalo ZNS | chỉ điền tham số của mẫu đã duyệt; tham số kiểu số chỉ ghi số trần (không ghi `%`, không ghi `đồng`) | theo độ dài tối đa từng tham số |
| Lời quảng cáo Meta | lời chung đầy đủ, mở bằng câu cảm xúc, chốt bằng lời mời đăng ký + thúc giục bằng suất hoặc hạn, không nhắc giảm giá; chú thích dưới mỗi thẻ thật ngắn | lời chung 60 đến 150 chữ |
| Bài cho KOL / đại lý | bản gợi ý để họ viết lại theo giọng của họ + danh sách thông tin bắt buộc (ngày, cự ly, đường dẫn có mã của họ) | ngắn |

## 3. Các bước
1. Đọc thẻ ý tưởng và thông tin giải mới nhất (trang giải, bảng giá). Ghi ra nguồn.
2. Viết 3 câu móc khác kiểu nhau (câu hỏi / con số / hình ảnh cảm xúc).
3. Viết bản chính theo khung mục 2, dùng câu móc mạnh nhất.
4. Viết bản ngắn (cho câu chú thích, tin nhắn, bản cho đại lý).
5. Ghi yêu cầu hình ảnh: ảnh nào trong kho, khung tỉ lệ (1:1 cho ảnh trượt, 9:16 cho video, 4:5 cho bài ảnh), chữ trên ảnh.
6. Chạy bảng kiểm mục 4. Sai điều nào sửa điều đó.
7. Đưa người giao việc duyệt. Sửa theo góp ý, mỗi lần sửa lưu phiên bản mới.

## 4. Bảng kiểm (tất cả phải đúng)
1. Ngày, nơi, cự ly, giá, hạn khớp nguồn chính thức hôm nay.
2. Cự ly liệt kê đủ và đúng; điểm chỉ nói iTRA và UTMB Index.
3. Không có giá hay mã giảm giá chưa được duyệt.
4. Không viết tắt, đủ dấu.
5. Có đúng một lời kêu gọi chính và đường dẫn đúng (có tham số theo dõi nguồn nếu có).
6. Thư có dòng huỷ nhận thư; tiêu đề giống nhau ở mọi chỗ.
7. Không nêu tên, không chê đối thủ.
8. Không dùng ảnh, nhạc chưa có quyền.

## 5. Lỗi đã mắc
- Điền `29%` vào tham số kiểu số của mẫu Zalo có sẵn dấu `%` → ra `29% %` và bị từ chối.
- Thư chào "Dear Đức" vì chỉ có tên gọi → phải có cả họ và đệm.
- Lời quảng cáo Meta nhắc giảm giá → để trang bán vé chốt giảm giá, quảng cáo không nói.

## 6. Bước tiếp theo
Bản đã duyệt → người thiết kế làm hình, hoặc `[skill] chay chien dich` để phát hành.
