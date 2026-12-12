---
name: skill-y-tuong
description: "[skill] y tuong — Biến xu hướng, mục tiêu bán vé và chất liệu sẵn có của một giải chạy Race Jungle / Sky Paths thành danh sách ý tưởng nội dung và ý tưởng chiến dịch, chấm điểm, xếp hạng, chọn ra ý tưởng làm và viết thẻ ý tưởng. Dùng khi nghe 'nghĩ ý tưởng', 'brainstorm', 'làm gì để bán vé', 'ý tưởng bài đăng', 'ý tưởng chiến dịch'."
---

# [skill] y tuong — phiên bản 1.0 (12/12/2026)

Luồng 2 trong nhóm "ý tưởng, trend, content". Nhận đầu vào từ `[skill] san trend`, giao đầu ra cho `[skill] viet content` hoặc `[skill] len ke hoach chien dich`.

## 0. Hợp đồng

**LÀM:** sinh ý tưởng, chấm điểm, chọn, viết thẻ ý tưởng.
**KHÔNG LÀM:** không viết bài hoàn chỉnh, không thiết kế, không hứa giảm giá hay quà khi khối Bán vé chưa duyệt khuyến mại.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `GIAI` + ngày đua + cự ly | `UTHG2027`, 14/03/2027, cự ly đọc từ trang giải |
| 2 | `MUC_TIEU` — đo được | thêm 300 vận động viên trước 31/01/2027 |
| 3 | `TEP_TREND` | tệp `TREND - ...md` (không có thì hỏi có muốn chạy `[skill] san trend` trước không) |
| 4 | `CHAT_LIEU` — thứ đang có | kho ảnh giải, video năm trước, KOL đã ký, nhà tài trợ, câu chuyện vận động viên |
| 5 | `NGAN_SACH` khoảng | 0 đồng / dưới 5 triệu / trên 5 triệu |

### Đầu ra
Tệp `Y TUONG - <GIAI> - <năm tháng ngày>_v<số>.md`, cùng thư mục với tệp xu hướng. Không ghi đè.

## 1. Khách là ai (hỏi lại nếu giải có tệp khách khác)
| Nhóm khách | Họ cần gì | Đòn bẩy |
|---|---|---|
| Người mới chạy địa hình | an toàn, vừa sức, có người đi cùng | cự ly ngắn, nhóm, hướng dẫn chuẩn bị |
| Người chạy lâu năm | thử thách, điểm ITRA / UTMB Index, cảnh đẹp | cự ly dài, điểm, cung đường, giới hạn suất |
| Nhóm, câu lạc bộ, công ty | đi cùng nhau, giá nhóm, hậu cần | giá nhóm, combo, đại lý |
| Khách quốc tế | trải nghiệm, văn hoá, đi lại | gói lưu trú, đưa đón, ngôn ngữ |
| Người đã chạy giải của mình | quay lại, được trân trọng | ưu đãi người cũ, kỷ niệm năm trước |

## 2. Các bước

1. **Sinh ý tưởng thô:** ít nhất 20 ý, chia đều 5 khung:
   - Bám xu hướng (lấy từ tệp xu hướng, ghi rõ xu hướng nào).
   - Câu chuyện con người (vận động viên, tình nguyện viên, người dân địa phương, ban tổ chức).
   - Cung đường và cảnh (địa danh, độ cao, mùa, thời tiết).
   - Giáo dục, hướng dẫn (chuẩn bị, trang bị, dinh dưỡng, luật giải).
   - Thúc đẩy bán (hết đợt giá, còn ít suất, nhóm, quà).
2. **Chấm điểm** mỗi ý 1 đến 5 theo bốn tiêu chí: **Tác động tới mục tiêu** (nhân đôi) · **Chi phí và công sức** (5 = rẻ, nhanh) · **Có chất liệu sẵn** · **Khác biệt với đối thủ**. Tổng = tác động × 2 + ba cột còn lại (tối đa 25).
3. **Loại:** ý nào cần hứa giá hay quà chưa duyệt → đánh dấu "chờ khuyến mại", chuyển `[skill] thiet ke khuyen mai`. Ý nào vi phạm mục 4 → loại.
4. **Chọn:** 5 ý điểm cao nhất, cân đối ít nhất 3 khung khác nhau. Không chọn 5 ý cùng một khung.
5. **Viết thẻ ý tưởng** cho từng ý được chọn (mục 3).
6. **Hỏi người giao việc chọn** trước khi chuyển sang viết nội dung. Đưa sẵn đề xuất ý nào làm trước.

## 3. Thẻ ý tưởng (mỗi ý một thẻ)
- Tên ý tưởng (một dòng).
- Cho nhóm khách nào.
- Câu móc (câu đầu tiên người xem thấy).
- Thông điệp chính (một câu).
- Định dạng: bài ảnh / ảnh trượt nhiều thẻ / video ngắn / thư / tin Zalo / bài của KOL / sự kiện nhỏ.
- Kênh đăng.
- Chất liệu cần (ảnh nào, video nào, ai quay).
- Lời kêu gọi hành động + đường dẫn đích (trang bán vé, nhắn tin).
- Cách đo: chỉ số nào, bao nhiêu là đạt.
- Ước tính chi phí và người làm.

## 4. Luật nội dung của Race Jungle / Sky Paths
- Cự ly nêu ra phải liệt kê đúng và đủ theo trang giải hiện hành.
- Điểm chỉ nói iTRA và UTMB Index, không nhắc Running Stones.
- Không so sánh xấu với giải khác, không nêu tên đối thủ.
- Không hứa an toàn tuyệt đối, không coi nhẹ độ khó.
- Không dùng hình ảnh người khác khi chưa có quyền.

## 5. Cổng kiểm
- Đủ 20 ý thô, đủ 5 khung.
- Bảng điểm có đủ bốn cột cho mọi ý.
- 5 ý chọn thuộc ít nhất 3 khung.
- Mỗi thẻ có cách đo bằng con số.

## 6. Bước tiếp theo
Ý nội dung → `[skill] viet content`. Ý chiến dịch (nhiều kênh, có khuyến mại, có ngân sách) → `[skill] len ke hoach chien dich`.
