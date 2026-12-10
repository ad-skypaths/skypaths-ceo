---
name: "sky-dong-goi-plugin"
description: "Đóng gói skill, agent, lịch quét của Race Jungle thành plugin để chuyển sang tài khoản Claude khác theo 10 bước có cổng kiểm, gỡ bí mật, tách cấu hình."
---

# Đóng gói plugin sang tài khoản khác

Đọc `sky-luat-lam-viec` trước. Gói chỉ chứa cách làm; dữ liệu giải, khoá, mật khẩu do tài khoản nhận tự cấp.

## Ai được dùng skill này cho plugin sky-paths-quan-tri-giai (anh chốt 10/12/2026)
Chỉ phiên [DẠY AI] (QUẢN TRỊ GIẢI, HỆ THỐNG) được đóng gói và phát hành `sky-paths-quan-tri-giai`. Luồng của giải dừng ngay, ghi đề xuất theo `sky-luat-lam-viec` mục 14 điểm 0 và 4.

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
| 4 | Gỡ bí mật: secret.local.json, rj_admin_crm_secret.json, sp_admin_crm_secret.json, haravan_token.txt, .resend_key, phiên Telegram, tệp bảo mật, căn cước, tài khoản ngân hàng, hộ chiếu, danh sách khách, đường dẫn bản đồ nội bộ | Agent riêng quét, báo 0 chỗ lộ |
| 5 | Đưa luật chung vào `sky-luat-lam-viec`, mọi skill dẫn tới nó | Không còn hai luật ngược nhau |
| 6 | Khuôn "Bộ đầu vào" giải trống + script kiểm bộ đầu vào | Chạy trên bộ trống báo đúng các ô thiếu |
| 7 | Đóng gói: `.claude-plugin/plugin.json`, `skills/`, `agents/`; số phiên bản; lịch quét mặc định TẮT; tên tệp có ngày và phiên bản | Kiểm cấu trúc đạt; phần đầu mỗi agent là YAML hợp lệ (mô tả nhiều dòng dùng `description: |`) |
| 8 | Soi độc lập toàn gói | Sửa hết điểm soi ra rồi soi lại |
| 9 | Cài thử ở tài khoản sạch, điền bộ đầu vào giả, mỗi khối chạy một việc mẫu | Mỗi khối ra được sản phẩm; không chỗ nào đòi đường dẫn máy cũ |
| 10 | Bàn giao: tệp plugin, hướng dẫn cài, danh sách đấu nối, bộ tài liệu; bản cũ vào "Old Plugin" | Người nhận xác nhận chạy được |

## Đấu nối người nhận tự bật
Hệ quản trị giải (admin.racejungle.com), CRM Sky Paths (admin.skypaths.vn), Haravan qua API (token ứng dụng riêng "Admin Skypaths"), Resend, Zalo Official Account, Zalo trên Chrome, Telegram (script rj-telegram + Python trên máy), Facebook Messenger, Meta quảng cáo, Google Drive/Docs/Sheets, Gmail, Google My Maps, đơn vị tính giờ, Claude in Chrome, máy tính qua ứng dụng Claude, Artifact và Docs, lịch tác vụ hẹn giờ, tên miền web.

## Đóng gói
- Tạo zip ở `/tmp/` rồi chép ra thư mục giao; tên `<ten-plugin>_<YYYYMMDD>_v<x.y.z>.plugin`.
- Không ghi đè bản cũ.
- Trước khi sửa: lấy bản mới nhất về, đối chiếu số bản với tệp "PHIEN BAN PLUGIN MOI NHAT.md". Không sửa trên bản cũ; hai nơi sửa song song thì ghép thành một bản (sky-luat-lam-viec mục 14).
- Sau khi đóng gói: cập nhật CÙNG LÚC hai tệp "PHIEN BAN PLUGIN MOI NHAT.md", cùng nội dung (số bản, ngày giờ Việt Nam, tên tệp plugin, phiên giữ plugin, tóm tắt thay đổi): trên máy `~/Documents/Claude/Projects/Race Jungle/`, trên GitHub `ad-skypaths/skypaths-ceo` nhánh `main` thư mục `quan-tri-giai/plugin/`. Chưa đủ hai tệp thì chưa coi là phát hành.

## Lỗi đã gặp
- 05/12/2026: hai phiên sửa song song từ bản 1.0.0, ra hai nhánh 1.0.1 (luật Key Visual) và 1.1.0–1.1.2 (bỏ Brevo); bản 1.1.2 thiếu luật Key Visual. Một phiên khác dựng "0.4.3" từ bản 0.4.2 tên rj- trên máy, trùng số với bản đã có. Đã ghép thành 1.1.3 và thêm luật mục 14.
- 23/11/2026: phần đầu agent không phải YAML hợp lệ ở dòng 3 → dùng khối nhiều dòng, kiểm bằng yaml.safe_load trước khi đóng gói.