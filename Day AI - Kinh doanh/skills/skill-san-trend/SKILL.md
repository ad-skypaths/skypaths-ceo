---
name: skill-san-trend
description: "[skill] san trend — Săn xu hướng cho kinh doanh giải chạy Race Jungle / Sky Paths: quét xu hướng chạy bộ và chạy địa hình, mạng xã hội (Facebook, TikTok, Instagram, Threads, YouTube), lịch sự kiện, đối thủ, rồi chấm điểm và xuất bảng xu hướng. Dùng khi nghe 'săn trend', 'đang hot gì', 'xu hướng tuần này', 'đối thủ đang làm gì', 'có trend nào bám được không'. Chỉ đọc và tổng hợp, không đăng gì ra ngoài."
---

# [skill] san trend — phiên bản 1.0 (12/12/2026)

Luồng 1 trong nhóm "ý tưởng, trend, content". Đầu ra đi tiếp sang `[skill] y tuong`.

## 0. Hợp đồng

**LÀM:** tìm, đọc, chấm điểm xu hướng; xuất một bảng xu hướng.
**KHÔNG LÀM:** không viết bài, không đăng bài, không bình luận hay nhắn tin trên trang của người khác, không tải ảnh hay video của người khác về dùng.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `GIAI` — giải đang cần bán (mã + ngày đua) | `UTHG2027`, ngày đua 14/03/2027 |
| 2 | `THI_TRUONG` | Việt Nam / quốc tế (ghi rõ nước) |
| 3 | `KHOANG_THOI_GIAN` — quét bao lâu gần đây | 7 ngày (mặc định) |
| 4 | `MUC_DICH` | bán vé / tăng nhận biết / kéo đại lý / tìm nhà tài trợ |

### Đầu ra
Tệp `TREND - <GIAI> - <năm tháng ngày>_v<số>.md` trong thư mục `RJ Marketing/Trend/` của giải (hoặc thư mục người giao việc chỉ). Không ghi đè; bản cũ chuyển vào `Old Trend/`.

## 1. Nguồn quét (theo thứ tự ưu tiên)

| Nhóm | Nguồn | Tìm gì |
|---|---|---|
| Cộng đồng chạy Việt Nam | nhóm Facebook chạy bộ, chạy địa hình lớn; trang các giải đối thủ; trang Race Jungle, Sky Paths | chủ đề đang được bàn nhiều, câu hỏi lặp lại, lời phàn nàn |
| Video ngắn | TikTok, Instagram Reels, YouTube Shorts với từ khoá `chạy trail`, `ultra trail`, `chạy bộ`, `marathon`, `trail running vietnam` | kiểu video đang lên, âm thanh đang hot, cách mở đầu (3 giây đầu) |
| Quốc tế | UTMB World Series, ITRA, các giải lớn châu Á; trang tin chạy bộ quốc tế | xu hướng sản phẩm, luật mới, chính sách điểm, giải mới |
| Lịch | ngày lễ Việt Nam, ngày thế giới (ngày chạy bộ toàn cầu, ngày môi trường), thời tiết mùa, lịch các giải đối thủ trong 3 tháng tới | dịp để bám, ngày trùng lịch cần tránh |
| Nội bộ | hộp thư hỗ trợ, Zalo nhóm đại lý, nhật ký chatbot "RJ Chatbot — Nhật ký trả lời khách", tệp `CONTENT 2026 -RJ` trên Drive | khách đang hỏi gì nhiều nhất, bài cũ nào ăn |

Công cụ: tìm kiếm web (chế độ thường trước, thiếu mới chế độ mở rộng); Google Drive để đọc nhật ký nội bộ. Trang cần đăng nhập (nhóm Facebook kín, Zalo) chỉ đọc khi phiên có Chrome trên máy người dùng; không có thì ghi "chưa quét được" chứ không đoán.

## 2. Các bước

1. **Quét.** Mỗi nhóm nguồn lấy tối đa 10 tín hiệu. Mỗi tín hiệu ghi: mô tả một câu, đường dẫn gốc, ngày xuất hiện, số tương tác nếu thấy.
2. **Gộp.** Gộp các tín hiệu nói cùng một chuyện thành một xu hướng.
3. **Chấm điểm** mỗi xu hướng theo năm tiêu chí, mỗi tiêu chí 1 đến 5:
   - **Hợp giải:** có dính tới giải, cự ly, địa danh, đối tượng khách của giải không.
   - **Độ nóng:** đang lên hay đang tắt (so tương tác tuần này với tuần trước).
   - **Thời hạn:** còn bám được bao lâu (1 = vài ngày, 5 = cả mùa).
   - **Dễ làm:** đội có tự làm được bằng ảnh, video sẵn có không.
   - **An toàn thương hiệu:** không dính chính trị, tôn giáo, tai nạn, tranh cãi, bản quyền.
   Điểm tổng = cộng năm cột. Xu hướng nào **An toàn thương hiệu dưới 3 thì loại**, không đưa vào bảng chính.
4. **Soi đối thủ.** Lập riêng một bảng: đối thủ nào, đang chạy khuyến mại gì, giá bao nhiêu, kênh nào, từ ngày nào. Chỉ ghi điều thấy được công khai, kèm đường dẫn.
5. **Viết bảng xu hướng** (mục 3) và tóm tắt ba xu hướng đáng làm nhất.

## 3. Bố cục tệp đầu ra

1. Ba xu hướng nên làm ngay (mỗi cái một câu vì sao).
2. Bảng xu hướng: tên · mô tả · nguồn (đường dẫn) · năm điểm · tổng · gợi ý dùng cho giải.
3. Bảng đối thủ.
4. Lịch dịp sắp tới trong 60 ngày.
5. Câu hỏi khách hỏi nhiều nhất (từ nguồn nội bộ).
6. Phần chưa quét được và lý do.

## 4. Cổng kiểm trước khi giao
- Mọi xu hướng đều có ít nhất một đường dẫn gốc mở được.
- Không có số liệu tự bịa: số nào không thấy thì ghi "chưa rõ".
- Không có xu hướng nào điểm An toàn thương hiệu dưới 3 trong bảng chính.
- Cự ly của giải nếu nhắc phải đúng danh sách cự ly hiện hành của giải (đọc từ trang giải, không nhớ).

## 5. Lỗi cần tránh
- Lấy xu hướng quốc tế mà không kiểm ở Việt Nam có ai quan tâm không.
- Ghi "đang hot" mà không có số tương tác hay ngày.
- Bám xu hướng tai nạn, thiên tai, tang lễ.
- Dùng nhạc, ảnh, video có bản quyền của người khác.

## 6. Bước tiếp theo
Giao bảng cho `[skill] y tuong`.
