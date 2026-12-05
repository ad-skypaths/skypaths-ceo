---
name: sky-gui-mail-hang-loat-resend
description: "[RESEND] Bộ máy gửi MAIL HÀNG LOẠT qua API Resend (curl trên MÁY THẬT). DÙNG CHUNG — task tự dựng sẵn từng mail (tiêu đề/html/chữ thường) rồi truyền vào 1 tệp JSON messages; bộ máy lo GỬI + chống trùng (Idempotency-Key) + giãn cách + báo cáo. Dùng khi cần gửi hàng loạt QUA RESEND (ví dụ task sinh nhật). Muốn gửi qua Brevo (marketing/bản tin/chăm sóc) → dùng skill sky-gui-mail-hang-loat-brevo. Nội dung do task cung cấp, không tự bịa."
---

# SKILL: sky-gui-mail-hang-loat-resend [RESEND] (v1.1 — 28/07/2026, tách từ sky-gui-qua-sinh-nhat)

Bộ máy gửi mail hàng loạt qua **Resend**. Chạy trên MÁY THẬT (Desktop Commander) — máy ảo Cowork và lệnh gọi từ trình duyệt đều bị chặn api.resend.com; CHỈ curl trên máy thật chạy được. KHÔNG dùng công cụ MCP send-email cho số lượng lớn.

⚠️ Đây là bộ máy **RESEND**. Kênh email **marketing** của RJ (bản tin, giới thiệu, chăm sóc theo phân nhóm) dùng **Brevo** → skill **sky-gui-mail-hang-loat-brevo**. Resend giữ cho các luồng thư giao dịch/luồng cũ (ví dụ **rj-birthday-mail**).

Script: `~/Documents/Claude/Projects/Race Jungle/RJ App/RJ AI Skill/send-mass-mail/scripts/send_mass_mail.py`

## Cách dùng
Nhận 1 tệp JSON `--messages`:
```json
{
  "from": "Race Jungle <support@racejungle.com>",
  "campaign": "rj-birthday",
  "idempotency_prefix": "rj-bd-YYYYMMDD",
  "messages": [ {"email":"a@x.com","subject":"...","html":"<...>","text":"..."}, ... ]
}
```
Gửi:
```
python3 .../send-mass-mail/scripts/send_mass_mail.py --messages msgs.json --yes --report report.json
```
- **CHẠY THỬ mặc định** (bỏ `--yes`): đếm + kiểm hợp lệ + khử trùng email, KHÔNG gửi.
- Ghi đè cấu hình: `--from`, `--campaign`, `--idempotency-prefix`, `--delay` (mặc định 0,6 giây).
- **Khoá Resend** (ĐỌC, không tạo mới): `--key-file` | biến môi trường `RESEND_KEY` | `send-mass-mail/references/.resend_key` | đường dự phòng `RJ Marketing/RJ Birthday Mail/.resend_key`.
- **Chống trùng**: Idempotency-Key = `<prefix>-<email>` → Resend chặn gửi trùng trong 24 giờ ⇒ chạy lại AN TOÀN.

## Nguyên tắc
- Nội dung (tiêu đề/html/chữ thường) do TASK dựng sẵn — bộ máy KHÔNG sinh nội dung, KHÔNG bịa.
- Lô lớn chạy NỀN: `nohup python3 … > log.txt 2>&1 &` rồi đọc nhật ký định kỳ.
- Địa chỉ gửi (from) theo phân luồng: support@=chăm sóc/khách thân thiết · product@=giới thiệu/mã giảm giá/tin tức · no-reply@=luật/điều lệ/chính sách. Thư sinh nhật qua Resend hiện dùng `support@racejungle.com` (tên miền đã cấu hình Resend).

Task dùng: **rj-birthday-mail**. Skill tạo mã: sky-tao-ma-giam-gia. Kênh song song: sky-gui-zns-oa. Skill anh em gửi qua Brevo: **sky-gui-mail-hang-loat-brevo**.
