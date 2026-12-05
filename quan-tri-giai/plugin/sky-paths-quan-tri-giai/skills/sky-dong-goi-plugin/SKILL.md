---
name: "sky-dong-goi-plugin"
description: "Đóng gói skill, agent, lịch quét của Race Jungle thành plugin để chuyển sang tài khoản Claude khác theo 10 bước có cổng kiểm, gỡ bí mật, tách cấu hình."
---

# Đóng gói plugin sang tài khoản khác

Đọc `sky-luat-lam-viec` trước. Gói chỉ chứa cách làm; dữ liệu giải, khoá, mật khẩu do tài khoản nhận tự cấp.

## Đầu vào bắt buộc (thiếu thì hỏi)
1. Danh sách khối đưa vào gói.
2. Người nhận, dùng cho giải nào, cùng nhãn hiệu hay ban tổ chức khác.
3. Tên plugin, tác giả, bản quyền.
4. Có kèm dữ liệu mẫu đã xoá thông tin người không.

## Mười bước
| Bước | Việc | Cổng kiểm |
|---|---|---|
| 1 | Chốt phạm vi | Chủ giải duyệt danh sách khối |
| 2 | Kiểm kê skill, agent, script, khuôn, lịch quét từng khối; mở thư mục `_Nop skill cho RD`, `_Nop skill cho BD` | Mỗi khối có mục "quản agent và skill nào"; chỗ bản máy khác bản Claude làm cuối thì hỏi |
| 3 | Tách cấu hình: tên, số, đường dẫn, mã nhóm Zalo và Telegram, địa chỉ thư, tên miền vào `cau_hinh_giai.mau.json` để trống | Tìm "Race Jungle", "Sky Paths", "/Users/", số điện thoại: 0 chỗ ngoài tệp cấu hình |
| 4 | Gỡ bí mật: secret.local.json, .brevo_key, phiên Telegram, tệp bảo mật, căn cước, tài khoản ngân hàng, hộ chiếu, danh sách khách, đường dẫn bản đồ nội bộ | Agent riêng quét, báo 0 chỗ lộ |
| 5 | Đưa luật chung vào `sky-luat-lam-viec`, mọi skill dẫn tới nó | Không còn hai luật ngược nhau |
| 6 | Khuôn "Bộ đầu vào" giải trống + script kiểm bộ đầu vào | Chạy trên bộ trống báo đúng các ô thiếu |
| 7 | Đóng gói: `.claude-plugin/plugin.json`, `skills/`, `agents/`; số phiên bản; lịch quét mặc định TẮT; tên tệp có ngày và phiên bản | Kiểm cấu trúc đạt; phần đầu mỗi agent là YAML hợp lệ (mô tả nhiều dòng dùng `description: |`) |
| 8 | Soi độc lập toàn gói | Sửa hết điểm soi ra rồi soi lại |
| 9 | Cài thử ở tài khoản sạch, điền bộ đầu vào giả, mỗi khối chạy một việc mẫu | Mỗi khối ra được sản phẩm; không chỗ nào đòi đường dẫn máy cũ |
| 10 | Bàn giao: tệp plugin, hướng dẫn cài, danh sách đấu nối, bộ tài liệu; bản cũ vào "Old Plugin" | Người nhận xác nhận chạy được |

## Đấu nối người nhận tự bật
Hệ quản trị giải, Haravan, Resend, Brevo, Zalo Official Account, Zalo trên Chrome, Telegram (script rj-telegram + Python trên máy), Facebook Messenger, Meta quảng cáo, Google Drive/Docs/Sheets, Gmail, Google My Maps, đơn vị tính giờ, Claude in Chrome, máy tính qua ứng dụng Claude, Artifact và Docs, lịch tác vụ hẹn giờ, tên miền web.

## Đóng gói
- Tạo zip ở `/tmp/` rồi chép ra thư mục giao; tên `<ten-plugin>_<YYYYMMDD>_v<x.y.z>.plugin`.
- Không ghi đè bản cũ.

## Lỗi đã gặp
- 23/11/2026: phần đầu agent không phải YAML hợp lệ ở dòng 3 → dùng khối nhiều dòng, kiểm bằng yaml.safe_load trước khi đóng gói.