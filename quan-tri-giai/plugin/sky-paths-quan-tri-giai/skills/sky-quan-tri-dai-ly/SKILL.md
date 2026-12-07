---
name: sky-quan-tri-dai-ly
description: 'Agent QUẢN TRỊ ĐẠI LÝ Race Jungle qua API phía máy chủ admin.racejungle.com (gọi thẳng API, KHÔNG cần Chrome). Làm được: TẠO / xem danh sách / xem chi tiết / SỬA / XOÁ đại lý; TẠO và xem MÃ GIẢM GIÁ của đại lý (nhiều giải cùng lúc); dựng ĐƯỜNG DẪN ĐĂNG KÝ của đại lý cho khách (runner.racejungle.com/registration-runner/AGENCYCODE/race/RACEID) + rút gọn đường dẫn; liệt kê giải và vận động viên đã đăng ký. Dùng khi cần "tạo đại lý", "sửa/xoá đại lý", "cập nhật ngân hàng/affiliate đại lý", "tạo mã giảm giá đại lý", "lấy link đăng ký của đại lý", "rút gọn link đăng ký", "danh sách đại lý/giải". Tự đăng nhập + làm mới token. Hành động GHI (tạo/sửa/xoá/mã/rút gọn đường dẫn) = cần xác nhận (--yes). Cần quyền Admin. Chạy trên máy Mac hoặc máy ảo đám mây.'
---

# sky-quan-tri-dai-ly — Quản trị Đại lý Race Jungle qua API

Agent gọi **API phía máy chủ `admin.racejungle.com`** (mọi API dưới `/api/v1`) để quản trị đại lý. Trang web công khai cho đường dẫn đăng ký: **`runner.racejungle.com`**. Không cần trình duyệt.

## ⚠️ Chạy Ở ĐÂU
Chạy `scripts/agency_admin.py`: Máy Mac hoặc máy ảo đám mây đều được (07/12/2026 đã thử: máy chủ trả lời từ đám mây, không còn bị chặn 403 Tunnel; trước đó phải chạy trên máy Tổng giám đốc). Trên máy ảo đám mây không có Keychain: cần biến môi trường hoặc tệp khoá. Script chỉ dùng thư viện chuẩn (urllib) nên chạy bằng `python3` là được.

## Thông tin đăng nhập và bảo mật
- Bản 1.1.10: khoá lấy qua `sky-luat-lam-viec/scripts/sky_khoa.py`: biến môi trường `RJ_ADMIN_EMAIL` / `RJ_ADMIN_PASSWORD` → Keychain máy Mac → tệp `{{SKY_SEC_DIR}}/rj_admin_crm_secret.json` `{ "email": "...", "password": "..." }` → tệp cũ `references/secret.local.json` (vẫn đọc để máy đang chạy không gãy). Đặt `RJ_API_BASE=https://admin.skypaths.vn/api/v1` thì làm trên CRM Sky Paths, script tự dùng tài khoản Sky Paths.
- **Tệp khoá không bao giờ đưa vào plugin hay git.** Không ghi token/refreshToken đầy đủ vào nhật ký. Không lưu mật khẩu vào bộ nhớ.
- Cần tài khoản **quyền Admin** cho các thao tác đại lý/mã giảm giá (403 = không đủ quyền → không thử lại).

## Xác thực (script tự lo)
1. `POST /api/v1/auth/email/login {email,password}` → `{token, refreshToken, tokenExpires(epoch ms), user}`. Lưu cả 3.
2. Chủ động làm mới khi `now >= tokenExpires - 60s`.
3. `POST /api/v1/auth/refresh` kèm tiêu đề `Authorization: Bearer <refreshToken>` (DÙNG refreshToken) → nhận token/refreshToken MỚI, ghi đè cả 2 (refreshToken xoay vòng).
4. Yêu cầu bị 401 → làm mới → thử lại; làm mới cũng bị 401 → đăng nhập lại từ đầu.

## HÀNH ĐỘNG GHI cần xác nhận
`create-agency`, `update-agency`, `delete-agency`, `create-discount`, `reg-link --short` → **mặc định chỉ XEM TRƯỚC**; phải thêm cờ `--yes` mới thực thi. **KHÔNG tự chạy hàng loạt / trong tác vụ hẹn giờ nếu chưa được duyệt.** ⚠️ `delete-agency` **xoá dây chuyền** mã giảm giá + dữ liệu liên quan, KHÔNG hoàn tác được.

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
- **Tạo đại lý:** POST /agencies `{name, description?, contactEmail?, contactPhone?}` → `code` tự sinh (ví dụ `AG9FC10388`). ✅ **Số điện thoại/email đặt được ngay lúc tạo** (phía máy chủ hỗ trợ từ 14/08/2026); ngân hàng thì dùng `update-agency` (PATCH) bổ sung. `contactEmail` phải đúng định dạng; xoá bằng cách gửi `null` (`--contact-email ""`), KHÔNG gửi chuỗi rỗng.
- **Mã giảm giá:** tạo trên Haravan trước rồi lưu vào cơ sở dữ liệu. `raceIds` chọn nhiều giải; `variantIds` (giới hạn cự ly) **chỉ khi raceIds đúng 1 giải**. `code` trống = tự sinh, luôn chữ HOA. Lỗi hay gặp: 400 mã trùng / 400 "chọn cự ly phải đúng 1 giải" / 400 "giải chưa đồng bộ Haravan" / 404 không thấy giải / 403 không phải Admin.
- **Đường dẫn đăng ký:** `runner.racejungle.com/registration-runner/<agencyCode>/race/<raceId>`. Khách nhập mã giảm giá ở bước thanh toán Haravan (KHÔNG nhét mã vào đường dẫn). Rút gọn đường dẫn gọi lại cho cùng kết quả (cùng đường dẫn gốc → cùng mã).
- Giải: `GET /api/v1/races?page=1&limit=100`; ưu tiên `status=="OPEN"`. Mã giải ví dụ: UTCB2026 `2bdd3df0-bb53-4318-aa90-55f886612630`, CPJP2026 `40b694e3-c3c5-4100-a9c9-7367c843f97f`.

## Liên quan
`references/api.md` (đặc tả đầy đủ) · dùng chung thông tin đăng nhập với skill sky-lay-du-lieu-he-quan-tri · [[reference-rj-crm-dealer-module]] · [[reference-rj-admin-crm]] · [[project-rj-dealer-framework-online]].
