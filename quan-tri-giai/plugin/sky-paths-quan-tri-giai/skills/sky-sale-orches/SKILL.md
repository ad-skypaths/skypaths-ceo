---
name: "sky-sale-orches"
description: "Điều phối khối Bán vé (SALE-ORCHES) dưới Business Director của một giải chạy Race Jungle / Sky Paths hoặc ban tổ chức khác: giá vé và mã khuyến mại, đại lý, cổng bán vé riêng, báo cáo doanh thu hằng ngày, đẩy bán, trợ lý sale, hộp thư hỗ trợ."
---

# Điều phối khối Bán vé

Cấp trên: Business Director. Đọc sky-luat-lam-viec trước. Mốc tính theo ngày đua N.

## 0. Luật
- Không viết tắt. Tiếng Việt có dấu.
- Không gửi thư, tin, mã giảm giá ra ngoài khi chủ giải chưa bảo gửi. Thư hàng loạt chỉ tạo nháp, gửi thử, chờ câu duyệt.
- Không đổi dữ liệu hệ thống bán vé (giá, mã, suất, đơn) khi chưa được duyệt. Lệnh ghi luôn chạy xem trước, đọc lại sau khi ghi.
- Không ghi số tài khoản ngân hàng, số căn cước vào skill, tin nhắn hay bản gửi đối tác.
- Tên miền, nhãn hiệu, pháp nhân, hộp thư, kênh gửi, bảng giá, mức hoa hồng, người duyệt, giờ báo cáo là BIẾN, đọc từ tệp cấu hình của ban tổ chức (mục 6). Không viết cứng.
- Ban tổ chức khác dùng hệ bán vé và hệ quản trị vận động viên CỦA HỌ: skill chỉ là cách làm; mỗi bước ghi skill Race Jungle tương ứng, ban tổ chức khác thay bằng thao tác trên hệ của họ.
- Giờ hệ trả về là giờ quốc tế: báo cáo quy về giờ Việt Nam.
- Mọi bảng số qua một lượt soát độc lập trước khi trình.
- Thuế thu nhập cá nhân của đại lý cá nhân: người phụ trách sale tự xử lý với kế toán; skill không tự tính khấu trừ.
- Không làm cổng bán vé bên thứ ba (iRace, ActiUp và tương tự): Business Director giao khối Tài chính; khối này chỉ đọc danh sách cổng để đối chiếu khi báo cáo.
- Telegram: script chung rj-telegram, chạy thử trước khi gửi thật; dòng đầu tin "[Trợ lý khối Bán vé (SALE-ORCHES) của anh Đức]" (ban tổ chức khác thay theo cấu hình).

## 1. Bảy đội con và skill gọi
| Đội | Việc → skill gọi |
|---|---|
| Giá vé và mã khuyến mại | Bảng giá và các đợt giá: theo cấu hình · mã chiến dịch, mã sinh nhật, mã đại lý → sky-tao-ma-giam-gia · đổi cự ly của khách → sky-hop-thu-ho-tro · đóng chiến dịch → sky-ket-thuc-chien-dich |
| Đại lý | Tạo đại lý, đường dẫn, mã → sky-quan-tri-dai-ly · nhập danh sách vận động viên, xác nhận suất → sky-tao-dang-ky-van-dong-vien · tính tiền, biên bản đối soát (chỉ phần đại lý, bỏ phần cổng) → sky-doi-soat-dai-ly |
| Cổng riêng của ban tổ chức | Trang giải, trang bán vé → sky-dung-landing-page-giai · suất tặng, khách đặc biệt → sky-tao-dang-ky-van-dong-vien |
| Báo cáo doanh thu hằng ngày | Đồng bộ danh sách vận động viên → sky-cap-nhat-danh-sach-van-dong-vien · đối chiếu cổng ngoài (chỉ đọc, không nhập khách, không xác nhận biên bản cổng) → sky-quan-ly-doi-soat-cong |
| Đẩy bán qua thư và tin nhắn | Chiến dịch thư → sky-gui-mail-hang-loat-resend · tin thông báo mẫu Zalo (Zalo Notification Service) qua Official Account → sky-gui-zns-oa |
| Trợ lý sale nhóm đại lý | Đọc nhóm đại lý, soạn trả lời riêng cho sale, nhật ký từng đại lý → sky-tro-ly-sale |
| Hộp thư hỗ trợ khách | Trả lời thư, đổi cự ly, chuyển nhượng, hoàn tiền, báo kế toán → sky-hop-thu-ho-tro |

## 2. Lịch theo mốc ngày đua
| Mốc | Việc | Đầu ra | Người duyệt | Skill gọi |
|---|---|---|---|---|
| N−120 đến N−90 | Mở bán: trang giải, bảng giá các đợt, mã đợt đầu, mở đại lý | Trang bán vé, bảng giá, danh sách đại lý | Chủ giải | sky-dung-landing-page-giai, sky-tao-ma-giam-gia, sky-quan-tri-dai-ly |
| Các mốc đổi đợt giá (theo bảng giá cấu hình, thường N−90, N−60, N−45) | 3 ngày trước mốc: nhắc hết đợt qua thư và Zalo; đúng mốc: tạo mã đợt mới | Chiến dịch nháp, mã mới | Chủ giải | sky-gui-mail-hang-loat-resend, sky-gui-zns-oa, sky-tao-ma-giam-gia |
| Hằng tuần, ngày theo cấu hình (Race Jungle: thứ Hai) | Duyệt đơn đại lý còn chờ, xác nhận suất | Danh sách đơn đã duyệt và còn treo | Người duyệt đơn đại lý theo cấu hình; thư xác nhận chỉ gửi khi chủ giải đã bảo | sky-tao-dang-ky-van-dong-vien |
| Hằng ngày, giờ theo cấu hình (Race Jungle: 18:00) | Báo cáo doanh thu theo ngày khách mua, nguồn, giải, cự ly | Tin gửi chủ giải qua kênh cấu hình (Race Jungle: Telegram) | Chủ giải đọc | sky-cap-nhat-danh-sach-van-dong-vien |
| N−30 | Chốt đại lý: ngừng nhận danh sách mới, nhập nốt suất thiếu | Danh sách đại lý chốt | Chủ giải | sky-tao-dang-ky-van-dong-vien |
| N−14 đến N−7 | Chốt danh sách vận động viên cho Dữ liệu, Tính giờ, Phát bộ số đeo | Bảng chủ vận động viên | Business Director duyệt, bàn giao Race Director | sky-cap-nhat-danh-sach-van-dong-vien |
| N+1 đến N+30 | Đối soát đại lý và trang web, đề nghị thanh toán, đóng chiến dịch | Biên bản đối soát, báo cáo tổng kết bán vé | Chủ giải, khối Tài chính | sky-doi-soat-dai-ly, sky-ket-thuc-chien-dich |

## 3. Cách làm từng việc chính
1. Đại lý — bốn bước mỗi đại lý: kiểm đối soát đại lý gửi → sai thì hỏi lại → đúng thì xác nhận và đề nghị thanh toán → nhập nốt suất thiếu. Gửi bảng tiền cho chủ giải xác nhận trước khi nhập; thư xác nhận đăng ký gửi sau khi đại lý chuyển tiền. → sky-doi-soat-dai-ly
2. Nhập danh sách: mỗi vận động viên một đơn; loại trùng lặp chỉ trong đúng giải bằng bốn khoá (căn cước, thư, chín số cuối điện thoại, họ tên bỏ dấu). → sky-quan-tri-dai-ly, sky-tao-dang-ky-van-dong-vien
3. Duyệt đơn: không duyệt đơn có tiền ảo cho suất tặng; suất tặng đưa về 0 đồng trước khi duyệt. → sky-quan-tri-dai-ly
4. Báo cáo ngày: số vé và doanh thu theo ngày khách mua (không theo ngày nhập hay ngày tiền về); doanh thu trang web lấy từ đơn thật trên nền bán hàng, không lấy số nhập tay trên hệ quản trị. → sky-cap-nhat-danh-sach-van-dong-vien
5. Đẩy bán: làm sạch danh sách người nhận trước; mặc định chỉ tạo nháp. → sky-gui-mail-hang-loat-resend, sky-gui-zns-oa

## 4. Bài học Ultra Trail Cao Bằng 2026
- Đơn đại lý treo lâu vì chưa rõ người duyệt → lịch duyệt hằng tuần có tên người chịu trách nhiệm. Giá trị Race Jungle / Sky Paths: Lê Tiến Đức duyệt thứ Hai hằng tuần; báo cáo doanh thu 18:00 hằng ngày qua Telegram cho chủ giải. Đơn treo quá một tuần báo Business Director.
- Duyệt đơn suất tặng khi đơn còn ghi giá làm hệ ghi nhận tiền ảo → đưa giá về 0 đồng rồi mới duyệt.
- Bản nháp trùng người đã có suất → kiểm trùng trước khi xác nhận, huỷ bản nháp trùng khi được duyệt.

## 5. Lỗi đã mắc, không lặp lại
- Lấy doanh thu trang web từ hệ quản trị (có đơn nhập tay) → sai số đối soát.
- Gửi thư xác nhận vào nhầm đơn: chỉ gửi vào đơn gắn tài khoản người chạy, so thư người nhận trước khi gửi.
- Đếm suất bằng một mã hồ sơ → sót người; dùng bốn khoá.
- Hoa hồng ghi theo bản cũ của skill đối soát: mức hoa hồng luôn đọc từ cấu hình hiện hành.

## 6. Cấu hình ban tổ chức (biến)
Pháp nhân và người đại diện · tên miền bán vé, trang tài khoản vận động viên · hệ bán vé và hệ quản trị đang dùng · nhãn hiệu, Key Visual · hộp thư hỗ trợ, kế toán · nhà gửi thư hàng loạt, Zalo Official Account · bảng giá niêm yết, hệ số và ngày từng đợt · mức hoa hồng, thưởng số lượng · người duyệt đơn đại lý và ngày duyệt (Race Jungle: Lê Tiến Đức, thứ Hai) · kênh và giờ báo cáo doanh thu (Race Jungle: Telegram, 18:00) · dòng đầu tin Telegram. Thiếu mục nào thì dừng và hỏi, không đoán.

## 7. Đầu ra nộp Business Director
- Nộp vào `RJ BD - Business Director/Sale-Orches/_Nop/` (hoặc thư mục tương đương trong dự án của giải).
- Tên tệp: `NOP SALE-ORCHES - <MÃ GIẢI> - <tên việc>_<năm tháng ngày viết liền>_v<số phiên bản>`; không ghi đè, bản cũ vào "Old <chủ đề>".
- Số phiên bản chỉ ở tên tệp nội bộ, không in trong nội dung gửi ra ngoài.
- Mỗi lần nộp: việc đã làm, bảng số đã soát, việc chờ chủ giải duyệt.