---
name: send-birth-gift-to-users
description: "Gửi quà sinh nhật cho VĐV Race Jungle — hệ 3 task sáng (6:45 tạo mã / 7:00 mail / 7:10 Zalo ZNS): lọc người sinh nhật hôm nay từ RJ_Marketing_Mix THEO CẤP loyalty (Cấp 1→5 = 15/18/20/22/25%), tạo 5 mã/ngày theo cấp qua API admin.racejungle.com (skill create-discount-code, preset birthday + --value; Haravan UI chỉ fallback), soạn quote danh nhân sinh cùng ngày (format \"Ứng với chuyện chạy đường mòn\"), render mail VN/EN theo cấp (subject + câu chúc random pools.json) gửi qua send-mass-mail (Resend), gửi ZNS template 614136 rev3 theo cấp qua send-oa-zns tới VĐV có SĐT, báo cáo Slack CEO. Dùng khi cần \"gửi mail sinh nhật\", \"chạy birthday mail\", \"tạo mã sinh nhật hôm nay\", \"gửi zalo sinh nhật\", \"send birth gift\", hoặc khi các scheduled task sinh nhật chạy."
---

# SKILL: send-birth-gift-to-users (v6 — 28/07/2026: MÃ THEO CẤP LOYALTY, kiến trúc 3 task)

Hệ gửi quà sinh nhật VĐV Race Jungle. Đường dẫn tính từ folder Projects. Kiến trúc **3 scheduled task**: `rj-birthday-create-code` (6:45) → `rj-birthday-mail` (7:00) → `rj-birthday-zns` (7:10).

## RULE MÃ THEO CẤP (CEO chốt 28/07/2026)
Cấp 1=**15%** · Cấp 2=**18%** · Cấp 3=**20%** · Cấp 4=**22%** · Cấp 5=**25%**.
- Nguồn cấp = cột **`loyalty_level`** trong RJ_Marketing_Mix (chữ "Cấp 1"…"Cấp 5"). Ô trống / cột thiếu / giá trị lạ → **Cấp 1**.
- Mỗi ngày **5 mã** (1 mã/cấp) dạng `HPBD-DDMM-C{n}-XXXX`, hạn 3 ngày từ 0h. Người cấp nào nhận mã + % cấp đó.
- **LỌC SINH NHẬT TRƯỚC rồi mới tạo mã** (lọc từ Marketing Mix → tạo code → điền code vào param mail + ZNS).

## Tài nguyên
| File | Vai trò |
|---|---|
| `RJ Marketing/RJ Birthday Mail/birthday_worker_v2.py` | `find [DD/MM]` → JSON sinh nhật (vn/en; mỗi người có first, phone, **level, percent** + by_level, has_level_column); `gendaycodes [ISO]` → sinh 5 dòng mã/ngày vào CSV v2 |
| `RJ Marketing/RJ Birthday Mail/birthday_codes_v2.csv` | Schema `date,level,percent,code,start,end,status` (PENDING_HARAVAN → CREATED:<id>). File v1 + worker v1 chỉ còn tham khảo |
| `RJ Marketing/RJ Birthday Mail/template_vn_v3.html` / `template_en_v3.html` | Template mail; placeholders `{{FIRST_NAME}} {{CODE}} {{PERCENT}} {{TODAY}} {{TOMORROW}} {{QUOTE_BLOCK}} {{WISHES}}` (v2 không có PERCENT — không dùng nữa) |
| `RJ Marketing/RJ Birthday Mail/pools.json` | Pool subject + câu chúc (CEO duyệt 26/07): subjects_vn/en (`{name}`, luôn nhắc quà) + wishes_vn/en (`{{WISHES}}`) |
| Skill `create-discount-code` | **TẠO MÃ QUA API**: `make_discount.py --preset birthday --value <15/18/20/22/25> --code …` chạy MÁY HOST |
| Skill `send-mass-mail` | Engine gửi mail hàng loạt (messages.json → Resend, host-curl, Idempotency-Key) |
| Skill `send-oa-zns` | Engine gửi ZNS — template **614136 rev3**, 8 param required (chi tiết send-oa-zns/references/zns_template_birthday.md) |
| `RJ Marketing/RJ Birthday Mail/HARAVAN_UI_PLAYBOOK.md` | FALLBACK tạo mã Chrome UI (điền % đúng cấp; BẪY: ô Mô tả crash, blur trước Lưu, picker chậm) |
| `RJ Marketing/RJ Birthday Mail/.resend_key` | API key Resend sending-only — ĐỌC, không tạo key mới |
| Memory `project-rj-birthday-mail` | Trạng thái sống của hệ — đọc trước khi làm |

## Quy trình (3 task)
1. **6:45 TẠO MÃ** (`rj-birthday-create-code`): `birthday_worker_v2.py find` (lọc + by_level) → `gendaycodes` hôm nay + ngày mai → từng dòng chưa CREATED: `make_discount.py --preset birthday --value <percent> --code <code> --starts-at <ngày>T00:00:00+07:00 --ends-at <+3d>T00:00:00+07:00 --note "Ma sinh nhat DD/MM Cap N" --yes` → ghi CREATED:<haravanDiscountId> vào CSV v2. (--yes hợp lệ vì preset birthday + bảng % 5 cấp đã được CEO duyệt; --value CHỈ 15/18/20/22/25.) 403 = thiếu quyền → dừng; API lỗi khác → fallback Chrome UI. Slack: phân bố cấp + 10 mã (nay+mai).
2. **7:00 MAIL** (`rj-birthday-mail`): find → lấy mã theo cấp từ CSV v2 (cấp có người mà thiếu mã → tự tạo như bước 1; không được → DỪNG, không gửi thiếu mã). Danh nhân: WebSearch, quote THẬT có nguồn, format chuẩn (xem dưới). Random pools.json (1 subject + 1 wish mỗi ngôn ngữ, dùng cả ngày; KHÔNG sáng tác ngoài pool). Render template **v3** từng người theo cấp ({{CODE}} + {{PERCENT}} của cấp) → `messages_YYYYMMDD.json` → gửi nền qua `send_mass_mail.py --messages … --yes --report …`. Slack báo cáo theo cấp.
3. **7:10 ZNS** (`rj-birthday-zns`): find → CSV `phone,tel,name,code,start,percent,expiry,races,level` theo cấp từng người, khử trùng SĐT (tel=SĐT local 0xxx; races="ULTRA TRAIL CAO BANG 2026, CUC PHUONG JUNGLE PATHS 2026" đồng bộ BIRTHDAY_RACE_CODES; level="Cấp N") → DRY-RUN soát → `zalo_zns.py --template-id 614136 --list <csv> --param-map "tel=customer_tel,name=customer_name,code=voucher_code,start=start_date,percent=discount_percent,expiry=expire_date,races=list_race,level=loyalty_level" --tracking-prefix rj-bd-zns --yes --report …`. Template PENDING_REVIEW → số thường -127 (bình thường, không dừng); LẦN ĐẦU sau khi ENABLE: chỉ test số admin {{SKY_SEC:SDT_TGD}}, CEO duyệt rồi hôm sau mới batch. -136/-124 → cảnh báo cấu hình. Slack báo cáo.

## Format khối quote (CEO chỉnh 22/07 — dùng ĐÚNG)
HTML: bảng nền `#f2f6f0`, viền trái 4px `#8fd0ab`, bo góc 10px. 3 đoạn: (a) `✨ Bạn có biết? Hôm nay bạn sinh cùng ngày với <b>[Tên]</b> — [mô tả ngắn] ([ngày sinh]).` (b) `[Tên] từng nói/chia sẻ: "[quote gốc — dịch nghĩa]" (nguồn, năm).` *(in nghiêng)* (c) mở đầu **"Ứng với chuyện chạy đường mòn:"** hoặc **"Liên quan tới câu chuyện đường mòn:"** — ⛔ KHÔNG dùng "Nó có ý nghĩa rằng:". Phần (c) là liên tưởng của Race Jungle, không nói là ý danh nhân. EN: "Speaking of trail running: ...". Không chắc quote → BỎ khối ({{QUOTE_BLOCK}} rỗng), KHÔNG bịa.

## Nguyên tắc
- Email trùng gửi 1 lần; ZNS khử trùng theo SĐT + tính phí (luôn DRY-RUN soát trước --yes). Giữ schema CSV v2. Không bịa quote (feedback-rj-no-fabrication).
- Giải mở/đóng bán → cập nhật CÙNG LÚC: BIRTHDAY_RACE_CODES (make_discount.py) + giá trị `races` của ZNS + HARAVAN_UI_PLAYBOOK.md.
- Snapshot RJ_Marketing_Mix không thấy → Slack báo và dừng. Không in token/key ra log.
