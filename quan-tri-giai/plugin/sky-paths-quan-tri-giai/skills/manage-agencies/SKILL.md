---
name: manage-agencies
description: 'Agent QUẢN TRỊ ĐẠI LÝ Race Jungle qua API backend admin.racejungle.com (REST thuần, KHÔNG cần Chrome). Làm được: TẠO / xem danh sách / xem chi tiết / SỬA / XOÁ đại lý; TẠO & xem MÃ GIẢM GIÁ của đại lý (nhiều giải cùng lúc); dựng LINK ĐĂNG KÝ của đại lý cho khách (runner.racejungle.com/registration-runner/AGENCYCODE/race/RACEID) + rút gọn link; liệt kê giải & VĐV đã đăng ký. Dùng khi cần "tạo đại lý", "sửa/xoá đại lý", "cập nhật ngân hàng/affiliate đại lý", "tạo mã giảm giá đại lý", "lấy link đăng ký của đại lý", "rút gọn link đăng ký", "danh sách đại lý/giải". Tự login + refresh token. Hành động GHI (tạo/sửa/xoá/mã/short-link) = cần xác nhận (--yes). Cần role Admin. Chạy TRÊN MÁY HOST.'
---

# manage-agencies — Quản trị Đại lý Race Jungle qua API

Agent gọi **API backend `admin.racejungle.com`** (mọi API dưới `/api/v1`) để quản trị đại lý. Web public cho link đăng ký: **`runner.racejungle.com`**. Không cần trình duyệt.

## ⚠️ Chạy Ở ĐÂU
Chạy `scripts/agency_admin.py` **trên MÁY HOST** (Desktop Commander `start_process` hoặc terminal máy). **KHÔNG chạy trong sandbox** — sandbox bị proxy chặn admin.racejungle.com (403 Tunnel). Script chỉ dùng thư viện chuẩn (urllib) nên chạy bằng `python3` là được.

## Credentials & bảo mật
- Đọc theo thứ tự: env `RJ_ADMIN_EMAIL` / `RJ_ADMIN_PASSWORD` → nếu không có thì `references/secret.local.json` `{ "email": "...", "password": "..." }`.
- **secret.local.json để RIÊNG trên máy, KHÔNG đưa vào bản .skill, coi như mật khẩu.** Không log token/refreshToken đầy đủ. Không lưu mật khẩu vào memory.
- Cần tài khoản **role Admin** cho các thao tác đại lý/mã giảm giá (403 = không đủ quyền → không retry).

## Auth (script tự lo)
1. `POST /api/v1/auth/email/login {email,password}` → `{token, refreshToken, tokenExpires(epoch ms), user}`. Lưu cả 3.
2. Chủ động refresh khi `now >= tokenExpires - 60s`.
3. `POST /api/v1/auth/refresh` header `Authorization: Bearer <refreshToken>` (DÙNG refreshToken) → nhận token/refreshToken MỚI, ghi đè cả 2 (refreshToken xoay vòng).
4. Request 401 → refresh → retry; refresh cũng 401 → login lại từ đầu.

## HÀNH ĐỘNG GHI cần xác nhận
`create-agency`, `update-agency`, `delete-agency`, `create-discount`, `reg-link --short` → **mặc định chỉ PREVIEW**; phải thêm cờ `--yes` mới thực thi. **KHÔNG tự chạy hàng loạt / trong scheduled task nếu chưa được duyệt.** ⚠️ `delete-agency` **cascade xoá** mã giảm giá + dữ liệu liên quan, KHÔNG undo.

## Dùng script
```bash
cd '<đường dẫn>/RJ AI Skill/manage-agencies'

# --- ĐẠI LÝ ---
python3 scripts/agency_admin.py list-agencies                      # liệt kê (code/id/tên)
python3 scripts/agency_admin.py list-agencies --search "Cao Bằng"
python3 scripts/agency_admin.py get-agency <agencyId>
python3 scripts/agency_admin.py create-agency --name "Đại lý miền Nam" --description "TP.HCM & miền Tây" --contact-phone 0912345678 --contact-email contact@dl.vn --yes
python3 scripts/agency_admin.py update-agency <agencyId> --contact-phone 0912345678 --contact-email a@b.vn --yes   # SĐT/email lưu FIELD chuẩn
python3 scripts/agency_admin.py update-agency <agencyId> --affiliate BOT --bank-name Vietcombank --bank-account 1234567890 --bank-account-name "NGUYEN VAN A" --yes
python3 scripts/agency_admin.py update-agency <agencyId> --affiliate "" --yes   # xoá affiliateCode (tránh 409 trùng)
python3 scripts/agency_admin.py update-agency <agencyId> --contact-email "" --yes   # "" = XOÁ contactEmail (gửi null, KHÔNG gửi chuỗi rỗng)
python3 scripts/agency_admin.py delete-agency <agencyId> --yes                  # ⚠️ cascade, không undo

# --- MÃ GIẢM GIÁ ---
python3 scripts/agency_admin.py list-discounts --agency <agencyId>
python3 scripts/agency_admin.py create-discount --agency <agencyId> --code CAOBANG2026 \
  --type fixed_amount --value 100000 --race-ids <uuid1> <uuid2> --usage-limit 50 \
  --min-order 500000 --starts 2026-01-01T00:00:00Z --ends 2026-12-31T23:59:59Z --note "Phase 1" --yes
python3 scripts/agency_admin.py create-discount --agency <agencyId> --type percentage --value 15 --race-ids <uuid> --yes

# --- GIẢI / LINK ĐĂNG KÝ / VĐV ---
python3 scripts/agency_admin.py list-races                          # code/id/name/status (chọn status OPEN)
python3 scripts/agency_admin.py reg-link --agency <agencyCode> --race <raceId>            # in URL đăng ký
python3 scripts/agency_admin.py reg-link --agency <agencyCode> --race <raceId> --short --yes  # + rút gọn /s/<code>
python3 scripts/agency_admin.py list-registrations --race <raceId> --status CONFIRMED     # VĐV đã đăng ký (role User cũng được)
```

## Ghi nhớ nghiệp vụ (tham chiếu)
- **Tạo đại lý:** POST /agencies `{name, description?, contactEmail?, contactPhone?}` → `code` tự sinh (vd `AG9FC10388`). ✅ **SĐT/email set được ngay lúc tạo** (backend hỗ trợ từ 14/08/2026); ngân hàng thì dùng `update-agency` (PATCH) bổ sung. `contactEmail` phải đúng định dạng; xoá bằng cách gửi `null` (`--contact-email ""`), KHÔNG gửi chuỗi rỗng.
- **Mã giảm giá:** tạo Haravan trước rồi lưu DB. `raceIds` chọn nhiều giải; `variantIds` (giới hạn cự ly) **chỉ khi raceIds đúng 1 giải**. `code` trống = tự sinh, luôn HOA. Lỗi hay gặp: 400 mã trùng / 400 "chọn cự ly phải đúng 1 giải" / 400 "giải chưa đồng bộ Haravan" / 404 race / 403 không phải Admin.
- **Link đăng ký:** `runner.racejungle.com/registration-runner/<agencyCode>/race/<raceId>`. Khách nhập mã giảm giá ở bước checkout Haravan (KHÔNG nhét mã vào URL). Short-link idempotent (cùng path → cùng code).
- Giải: `GET /api/v1/races?page=1&limit=100`; ưu tiên `status=="OPEN"`. Race id ví dụ: UTCB2026 `2bdd3df0-bb53-4318-aa90-55f886612630`, CPJP2026 `40b694e3-c3c5-4100-a9c9-7367c843f97f`.

## Liên quan
`references/api.md` (spec đầy đủ) · dùng chung creds với skill get-race-data · [[reference-rj-crm-dealer-module]] · [[reference-rj-admin-crm]] · [[project-rj-dealer-framework-online]].
