---
name: sky-gui-qua-sinh-nhat
description: "Gửi quà sinh nhật cho vận động viên Race Jungle — hệ 3 task buổi sáng (6:45 tạo mã / 7:00 mail / 7:10 Zalo ZNS): lọc người sinh nhật hôm nay từ RJ_Marketing_Mix THEO CẤP khách thân thiết (Cấp 1→5 = 15/18/20/22/25%), tạo 5 mã/ngày theo cấp qua API admin.racejungle.com (skill sky-tao-ma-giam-gia, mẫu cài sẵn birthday + --value; giao diện Haravan chỉ là đường dự phòng), soạn câu nói của danh nhân sinh cùng ngày (khuôn \"Ứng với chuyện chạy đường mòn\"), dựng mail tiếng Việt/tiếng Anh theo cấp (tiêu đề + câu chúc chọn ngẫu nhiên từ pools.json) gửi qua sky-gui-mail-hang-loat-resend (Resend), gửi ZNS khuôn mẫu 614136 rev3 theo cấp qua sky-gui-zns-oa tới vận động viên có số điện thoại, báo cáo Slack cho Tổng giám đốc. Dùng khi cần \"gửi mail sinh nhật\", \"chạy birthday mail\", \"tạo mã sinh nhật hôm nay\", \"gửi zalo sinh nhật\", \"send birth gift\", hoặc khi các tác vụ hẹn giờ sinh nhật chạy."
---

# SKILL: sky-gui-qua-sinh-nhat (v6 — 28/07/2026: MÃ THEO CẤP KHÁCH THÂN THIẾT, kiến trúc 3 task)

Hệ gửi quà sinh nhật vận động viên Race Jungle. Đường dẫn tính từ thư mục Projects. Kiến trúc **3 tác vụ hẹn giờ**: `rj-birthday-create-code` (6:45) → `rj-birthday-mail` (7:00) → `rj-birthday-zns` (7:10).

## LUẬT MÃ THEO CẤP (Tổng giám đốc chốt 28/07/2026)
Cấp 1=**15%** · Cấp 2=**18%** · Cấp 3=**20%** · Cấp 4=**22%** · Cấp 5=**25%**.
- Nguồn cấp = cột **`loyalty_level`** trong RJ_Marketing_Mix (chữ "Cấp 1"…"Cấp 5"). Ô trống / cột thiếu / giá trị lạ → **Cấp 1**.
- Mỗi ngày **5 mã** (1 mã/cấp) dạng `HPBD-DDMM-C{n}-XXXX`, hạn 3 ngày từ 0 giờ. Người cấp nào nhận mã + % cấp đó.
- **LỌC SINH NHẬT TRƯỚC rồi mới tạo mã** (lọc từ Marketing Mix → tạo mã → điền mã vào tham số mail + ZNS).

## Tài nguyên
| Tệp | Vai trò |
|---|---|
| `RJ Marketing/RJ Birthday Mail/birthday_worker_v2.py` | `find [DD/MM]` → JSON sinh nhật (vn/en; mỗi người có first, phone, **level, percent** + by_level, has_level_column); `gendaycodes [ISO]` → sinh 5 dòng mã/ngày vào CSV v2 |
| `RJ Marketing/RJ Birthday Mail/birthday_codes_v2.csv` | Cấu trúc dữ liệu `date,level,percent,code,start,end,status` (PENDING_HARAVAN → CREATED:<id>). Tệp v1 + script worker v1 chỉ còn tham khảo |
| `RJ Marketing/RJ Birthday Mail/template_vn_v3.html` / `template_en_v3.html` | Khuôn mẫu mail; ô thay thế `{{FIRST_NAME}} {{CODE}} {{PERCENT}} {{TODAY}} {{TOMORROW}} {{QUOTE_BLOCK}} {{WISHES}}` (v2 không có PERCENT — không dùng nữa) |
| `RJ Marketing/RJ Birthday Mail/pools.json` | Kho tiêu đề + câu chúc (Tổng giám đốc duyệt 26/07): subjects_vn/en (`{name}`, luôn nhắc quà) + wishes_vn/en (`{{WISHES}}`) |
| Skill `sky-tao-ma-giam-gia` | **TẠO MÃ QUA API**: `make_discount.py --preset birthday --value <15/18/20/22/25> --code …` chạy trên máy Mac hoặc máy ảo đám mây (khoá qua `sky_khoa.py`) |
| Skill `sky-gui-mail-hang-loat-resend` | Bộ máy gửi mail hàng loạt (messages.json → Resend, curl trên máy thật, Idempotency-Key) |
| Skill `sky-gui-zns-oa` | Bộ máy gửi ZNS — khuôn mẫu **614136 rev3**, 8 tham số bắt buộc (chi tiết sky-gui-zns-oa/references/zns_template_birthday.md) |
| `RJ Marketing/RJ Birthday Mail/HARAVAN_UI_PLAYBOOK.md` | ĐƯỜNG DỰ PHÒNG CUỐI (chỉ khi cả `sky-tao-ma-giam-gia` lẫn `sky-haravan-api` không chạy được, và phải báo chủ giải lý do) tạo mã trên giao diện Haravan qua Chrome (điền % đúng cấp; BẪY: ô Mô tả làm treo trang, bấm ra ngoài ô trước khi Lưu, ô chọn tải chậm) |
| `RJ Marketing/RJ Birthday Mail/.resend_key` | Khoá API Resend chỉ có quyền gửi — ĐỌC, không tạo khoá mới |
| Bộ nhớ `project-rj-birthday-mail` | Trạng thái hiện hành của hệ — đọc trước khi làm |

## Quy trình (3 task)
1. **6:45 TẠO MÃ** (`rj-birthday-create-code`): `birthday_worker_v2.py find` (lọc + by_level) → `gendaycodes` hôm nay + ngày mai → từng dòng chưa CREATED: `make_discount.py --preset birthday --value <percent> --code <code> --starts-at <ngày>T00:00:00+07:00 --ends-at <+3d>T00:00:00+07:00 --note "Ma sinh nhat DD/MM Cap N" --yes` → ghi CREATED:<haravanDiscountId> vào CSV v2. (--yes hợp lệ vì mẫu cài sẵn birthday + bảng % 5 cấp đã được Tổng giám đốc duyệt; --value CHỈ 15/18/20/22/25.) 403 = thiếu quyền → dừng; API lỗi khác → đường dự phòng là giao diện trên Chrome. Slack: phân bố cấp + 10 mã (nay+mai).
2. **7:00 MAIL** (`rj-birthday-mail`): find → lấy mã theo cấp từ CSV v2 (cấp có người mà thiếu mã → tự tạo như bước 1; không được → DỪNG, không gửi thiếu mã). Danh nhân: tìm trên mạng (WebSearch), câu nói THẬT có nguồn, đúng khuôn chuẩn (xem dưới). Chọn ngẫu nhiên từ pools.json (1 tiêu đề + 1 câu chúc mỗi ngôn ngữ, dùng cả ngày; KHÔNG sáng tác ngoài kho). Dựng khuôn mẫu **v3** từng người theo cấp ({{CODE}} + {{PERCENT}} của cấp) → `messages_YYYYMMDD.json` → gửi nền qua `send_mass_mail.py --messages … --yes --report …`. Slack báo cáo theo cấp.
3. **7:10 ZNS** (`rj-birthday-zns`): find → CSV `phone,tel,name,code,start,percent,expiry,races,level` theo cấp từng người, khử trùng số điện thoại (tel=số điện thoại trong nước 0xxx; races="ULTRA TRAIL CAO BANG 2026, CUC PHUONG JUNGLE PATHS 2026" đồng bộ BIRTHDAY_RACE_CODES; level="Cấp N") → CHẠY THỬ để soát → `zalo_zns.py --template-id 614136 --list <csv> --param-map "tel=customer_tel,name=customer_name,code=voucher_code,start=start_date,percent=discount_percent,expiry=expire_date,races=list_race,level=loyalty_level" --tracking-prefix rj-bd-zns --yes --report …`. Khuôn mẫu PENDING_REVIEW → số thường -127 (bình thường, không dừng); LẦN ĐẦU sau khi ENABLE: chỉ thử số quản trị {{SKY_SEC:SDT_TGD}}, Tổng giám đốc duyệt rồi hôm sau mới gửi theo lô. -136/-124 → cảnh báo cấu hình. Slack báo cáo.

## Khuôn khối câu nói danh nhân (Tổng giám đốc chỉnh 22/07 — dùng ĐÚNG)
HTML: bảng nền `#f2f6f0`, viền trái 4px `#8fd0ab`, bo góc 10px. 3 đoạn: (a) `✨ Bạn có biết? Hôm nay bạn sinh cùng ngày với <b>[Tên]</b> — [mô tả ngắn] ([ngày sinh]).` (b) `[Tên] từng nói/chia sẻ: "[quote gốc — dịch nghĩa]" (nguồn, năm).` *(in nghiêng)* (c) mở đầu **"Ứng với chuyện chạy đường mòn:"** hoặc **"Liên quan tới câu chuyện đường mòn:"** — ⛔ KHÔNG dùng "Nó có ý nghĩa rằng:". Phần (c) là liên tưởng của Race Jungle, không nói là ý danh nhân. Bản tiếng Anh: "Speaking of trail running: ...". Không chắc câu nói → BỎ khối ({{QUOTE_BLOCK}} rỗng), KHÔNG bịa.

## Nguyên tắc
- Email trùng gửi 1 lần; ZNS khử trùng theo số điện thoại + tính phí (luôn CHẠY THỬ để soát trước --yes). Giữ cấu trúc dữ liệu CSV v2. Không bịa câu nói (feedback-rj-no-fabrication).
- Giải mở/đóng bán → cập nhật CÙNG LÚC: BIRTHDAY_RACE_CODES (make_discount.py) + giá trị `races` của ZNS + HARAVAN_UI_PLAYBOOK.md.
- Không thấy bản chụp RJ_Marketing_Mix → Slack báo và dừng. Không in token/khoá ra nhật ký.
