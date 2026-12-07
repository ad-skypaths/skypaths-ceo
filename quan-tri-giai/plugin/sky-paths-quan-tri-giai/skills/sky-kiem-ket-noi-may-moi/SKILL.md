---
name: sky-kiem-ket-noi-may-moi
description: Kiểm kết nối khi cài plugin sky-paths-quan-tri-giai trên máy hoặc tài khoản Claude mới; báo người dùng còn thiếu kết nối nào, bật ở đâu, kết nối nào là bắt buộc. Dùng khi nghe "kiểm kết nối", "máy mới", "vừa cài plugin", "còn thiếu kết nối gì".
---

# Kiểm kết nối máy mới

Đọc `sky-luat-lam-viec` trước. Không viết tắt khi báo người dùng. Không hỏi, không ghi, không chép mật khẩu hay khoá vào tin nhắn, bộ nhớ, tài liệu.

## 1. Cách kiểm từng kết nối

Không đoán. Kiểm bằng cách tìm công cụ thật trong phiên (ToolSearch theo từ khoá, gồm cả công cụ đang hoãn nạp), rồi gọi một lệnh chỉ đọc nhẹ nhất. Công cụ có mà gọi lỗi đăng nhập thì ghi "cần đăng nhập lại".

| Số | Kết nối | Bắt buộc | Tìm công cụ | Lệnh thử chỉ đọc | Dùng cho khối |
|---|---|---|---|---|---|
| 1 | Google Drive | Có | `Google_Drive` | liệt kê bộ nhớ dùng chung | mọi khối |
| 2 | Google Sheets | Có | `Google_Sheets` | đọc một bảng có sẵn | Bán vé, Tài chính, Dữ liệu |
| 3 | Google Docs | Có | `Google_Docs` | đọc một tài liệu | mọi khối |
| 4 | Gmail | Có | `Gmail` | tìm 1 thư | Hỗ trợ, Tài trợ, Giấy phép |
| 5 | Google Calendar | Nên có | `Google_Calendar` | liệt kê sự kiện hôm nay | Race Director, Business Director |
| 6 | Claude in Chrome | Có | `claude-in-chrome` | liệt kê thẻ trình duyệt | Zalo, Timing Connect, ra lệnh sang ô khác |
| 7 | Máy tính qua ứng dụng Claude (thư mục, dòng lệnh) | Có | `remote-devices__device` | liệt kê thư mục đã kết nối | lưu tệp, Telegram, phần mềm gửi đồ |
| 8 | Điều khiển máy tính | Nên có | `remote-devices__computer` | liệt kê ứng dụng | Zalo ứng dụng, Preview |
| 9 | Artifact và Docs của Claude | Có | `claude-artifacts`, `Claude_Docs` | liệt kê artifact | trang Live, sổ tay, báo cáo |
| 10 | Lịch tác vụ hẹn giờ | Có | `create_trigger`, `send_later` | liệt kê tác vụ hẹn giờ | quét an toàn, báo cáo ngày |
| 11 | Resend (mọi thư gửi tự động và thư hàng loạt) | Khi gửi thư | `Resend` | liệt kê tên miền, phải thấy `skypaths.vn` trạng thái đã xác minh | Marketing, Hỗ trợ, Bán vé |
| 12 | Khoá Resend trên máy | Khi gửi thư hàng loạt | dòng lệnh máy người dùng | chỉ kiểm có hay không tệp `.resend_key` trong thư mục Sky's SEC, không mở tệp | Marketing, Hỗ trợ |
| 12b | Khoá Haravan, hệ quản trị Race Jungle, CRM Sky Paths | Khi làm vé, mã, dữ liệu khách | dòng lệnh | chạy `python3 sky-luat-lam-viec/scripts/sky_khoa.py kiem`: chỉ báo CÓ hay CHƯA CÓ, không in giá trị. Có khoá thì chạy thêm `sky-haravan-api` lệnh `kiem` và `sky-crm-skypaths` lệnh `kiem` | Bán vé, Marketing, Hỗ trợ, Tài chính |
| 13 | Canva / Adobe / Figma | Tuỳ khối | `Canva`, `Adobe`, `Figma` | liệt kê thiết kế | Thiết kế |
| 14 | Bản đồ (Mapbox) | Nên có | `racejungle__` hoặc công cụ bản đồ | tìm một địa danh | Đường đua |

Kiểm thêm trên máy (qua dòng lệnh máy người dùng, chỉ đọc):
- Python 3 và gói `requests`, `openpyxl`, `pymupdf`; LibreOffice (chuyển tệp sang PDF).
- Script Telegram `rj-telegram` và phiên đăng nhập Telegram: chỉ kiểm CÓ hay KHÔNG, không mở nội dung tệp phiên.
- Thư mục Google Drive trên máy (ứng dụng Google Drive) có bộ nhớ dùng chung của giải.

Kết nối KHÔNG có công cụ Claude, chỉ nhắc người dùng tự kiểm: Zalo cá nhân đã đăng nhập trên Chrome; Zalo Official Account; Facebook Messenger và Meta quảng cáo; trang đơn vị tính giờ; tên miền web.

## 2. Tệp cấu hình giải

Tìm `cau_hinh_giai.json` (hoặc bản mẫu `cau_hinh_giai.mau.json`). Liệt kê ô còn trống: tên giải, ngày đua, pháp nhân, số đường dây nóng, số y tế, nhóm Zalo các khối, địa chỉ thư, thư mục Drive gốc. Không tự điền.

## 3. Báo người dùng

Một bảng duy nhất, mỗi kết nối một dòng: Kết nối | Tình trạng (Đã chạy / Cần đăng nhập lại / Chưa bật) | Bắt buộc | Cách bật (một câu, ví dụ "Cài đặt → Kết nối → Google Drive → Kết nối"). Đặt các dòng "Chưa bật" và bắt buộc lên đầu. Cuối bảng: các ô cấu hình giải còn trống.

Với kết nối có trong danh mục kết nối của Claude: dùng SearchMcpRegistry rồi SuggestConnectors để người dùng bấm bật một lần. Không tự đăng nhập, không gõ mật khẩu.

## 4. Sau khi người dùng bật thêm

Chạy lại mục 1 cho các dòng vừa bật, cập nhật bảng, báo còn thiếu gì. Đủ hết các dòng bắt buộc thì báo "Đủ kết nối để vận hành".
