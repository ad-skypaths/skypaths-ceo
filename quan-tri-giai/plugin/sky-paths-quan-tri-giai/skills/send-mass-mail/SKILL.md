---
name: send-mass-mail
description: "[RESEND] Engine gửi MAIL HÀNG LOẠT qua Resend API (curl trên MÁY HOST). GENERIC — task tự render sẵn từng mail (subject/html/text) rồi truyền vào 1 file JSON messages; engine lo GỬI + chống trùng (Idempotency-Key) + delay + report. Dùng khi cần gửi hàng loạt QUA RESEND (vd task birthday). Muốn gửi qua Brevo (marketing/bản tin/chăm sóc) → dùng skill send-mass-mail-brevo. Nội dung do task cung cấp, không tự bịa."
---

# SKILL: send-mass-mail [RESEND] (v1.1 — 28/07/2026, tách từ send-birth-gift-to-users)

Engine gửi mail hàng loạt qua **Resend**. Chạy trên MÁY HOST (Desktop Commander) — sandbox Cowork & browser fetch đều bị chặn api.resend.com; CHỈ host-curl chạy. KHÔNG dùng MCP send-email cho số lượng lớn.

⚠️ Đây là engine **RESEND**. Kênh email **marketing** của RJ (bản tin, giới thiệu, chăm sóc theo phân nhóm) dùng **Brevo** → skill **send-mass-mail-brevo**. Resend giữ cho các luồng transactional/cũ (vd **rj-birthday-mail**).

Script: `~/Documents/Claude/Projects/Race Jungle/RJ App/RJ AI Skill/send-mass-mail/scripts/send_mass_mail.py`

## Cách dùng
Nhận 1 file JSON `--messages`:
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
- **DRY-RUN mặc định** (bỏ `--yes`): đếm + validate + khử trùng email, KHÔNG gửi.
- Override: `--from`, `--campaign`, `--idempotency-prefix`, `--delay` (mặc định 0.6s).
- **Key Resend** (ĐỌC, không tạo mới): `--key-file` | env `RESEND_KEY` | `send-mass-mail/references/.resend_key` | fallback `RJ Marketing/RJ Birthday Mail/.resend_key`.
- **Chống trùng**: Idempotency-Key = `<prefix>-<email>` → Resend chặn gửi trùng 24h ⇒ chạy lại AN TOÀN.

## Nguyên tắc
- Nội dung (subject/html/text) do TASK render sẵn — engine KHÔNG sinh nội dung, KHÔNG bịa.
- Batch lớn chạy NỀN: `nohup python3 … > log.txt 2>&1 &` rồi poll log.
- from theo routing: support@=chăm sóc/loyalty · product@=giới thiệu/voucher/tin tức · no-reply@=rule/điều lệ/chính sách. Resend birthday hiện dùng `support@racejungle.com` (domain đã cấu hình Resend).

Task dùng: **rj-birthday-mail**. Skill tạo mã: create-discount-code. Kênh song song: send-oa-zns. Anh em Brevo: **send-mass-mail-brevo**.
