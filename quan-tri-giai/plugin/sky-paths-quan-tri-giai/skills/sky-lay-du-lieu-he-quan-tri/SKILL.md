---
name: "sky-lay-du-lieu-he-quan-tri"
description: "Agent gọi API máy chủ Race Jungle (admin.racejungle.com) để lấy danh sách đăng ký giải và nguồn đơn, danh sách đại lý, tạo/xem mã giảm giá, và các đường ghi đã đo (đổi cự ly, sửa ghi danh). Dùng khi cần dữ liệu đăng ký, đại lý, mã giảm giá từ hệ quản trị."
---

# sky-lay-du-lieu-he-quan-tri — Lấy dữ liệu đăng ký giải qua API Race Jungle

Agent gọi **API máy chủ admin.racejungle.com** (gọi thẳng kiểu REST) để lấy danh sách người đăng ký 1 giải. **Không cần Chrome** — nhanh, ổn định hơn móc qua trình duyệt. Là nền dữ liệu cho các skill khác (sky-cap-nhat-danh-sach-van-dong-vien, thư sinh nhật, hỗ trợ, đối soát đại lý).

## ⚠️ Chạy ở đâu
Máy Mac hoặc máy ảo đám mây đều được (07/12/2026 đã thử: máy chủ trả lời từ đám mây, không còn bị chặn 403 Tunnel; trước đó phải chạy trên máy Tổng giám đốc). Trên máy ảo đám mây không có Keychain: cần biến môi trường hoặc tệp khoá. `scripts/get_race_data.py` chỉ dùng thư viện chuẩn (urllib) nên chạy được bằng `python3` trên máy.

## Cấu hình & bảo mật
- Đường dẫn gốc: `https://admin.racejungle.com`, mọi API dưới `/api/v1`.
- **Không ghi cứng mật khẩu trong tệp chia sẻ.** Bản 1.1.10: khoá lấy qua `sky-luat-lam-viec/scripts/sky_khoa.py`: biến môi trường `RJ_ADMIN_EMAIL` / `RJ_ADMIN_PASSWORD` → Keychain máy Mac → tệp `{{SKY_SEC_DIR}}/rj_admin_crm_secret.json` `{ "email": "...", "password": "..." }` → tệp cũ `references/secret.local.json` (vẫn đọc để máy đang chạy không gãy). Kiểm có khoá chưa (không in giá trị): `python3 ../sky-luat-lam-viec/scripts/sky_khoa.py kiem`.
- **CRM Sky Paths (admin.skypaths.vn) cùng nền:** gọi `dung_he("sp")` hoặc đặt `RJ_ADMIN_BASE=https://admin.skypaths.vn`; script tự dùng tài khoản Sky Paths. Xem skill `sky-crm-skypaths`.
- Không in token/refreshToken đầy đủ; cần gỡ lỗi chỉ hiện vài ký tự đầu. `refreshToken` hạn rất dài → nhạy cảm như mật khẩu.

## Luồng đăng nhập (script tự lo)
1. `POST /api/v1/auth/email/login` `{email,password}` → `{ token, refreshToken, tokenExpires(epoch ms), user }`. Lưu cả 3.
2. Trước mỗi yêu cầu: nếu `now >= tokenExpires - 60s` → **làm mới trước** (không đợi 401).
3. `POST /api/v1/auth/refresh` với phần đầu yêu cầu `Authorization: Bearer <refreshToken>` (DÙNG refreshToken, KHÔNG dùng token truy cập) → nhận `token`/`refreshToken`/`tokenExpires` MỚI, **ghi đè cả 2 token** (refreshToken xoay vòng, dùng lại bản cũ sẽ bị từ chối).
4. Yêu cầu trả **401** → làm mới rồi thử lại. Nếu **làm mới cũng 401** → **đăng nhập lại từ đầu** (không thử làm mới vô hạn).

## 🔴 Múi giờ
Mọi `createdAt`, `updatedAt` của hệ là **giờ quốc tế** (hậu tố Z). Báo cáo cho người Việt phải **cộng 7 tiếng** và dán nhãn rõ cả hai mốc. Quên cộng đã từng làm bảng gửi kế toán sai ngày.

## Đường dẫn API ĐỌC
- **Danh sách giải:** `GET /api/v1/races?page&limit=50` → `{data,total,hasNextPage}`. Trường: `id`(UUID), `code`(mã giải chuẩn Race Jungle), `name`, `status`(OPEN/CLOSED), ngày… Lọc `status=="OPEN"` = giải đang mở; bỏ `code==null`.
- **Đăng ký của 1 giải:** `GET /api/v1/registrations?raceId=<UUID>&page&limit=100` (+ tuỳ chọn `search`, `distance`, `status`, `agencyId`, `orderSearch`). Lấy hết: tăng `page` tới khi `hasNextPage=false`.
  - Trường: `runnerName/runnerCccd/runnerGender/runnerDob/runnerPhone/runnerAddress/runnerNationality/runnerBloodType/distance/email/sosName/sosPhone/healthStatus/club/nameOnBib/status/createdAt` + đối tượng `runner{name,email,phone,cccd,dob,gender,…}` (bản ghi cũ để trống trường ngoài → lấy trong `runner`).
  - `status`: **CONFIRMED** (đã đăng ký thành công) / DRAFT / CANCELLED — **danh sách trả về CẢ ba loại**, đếm "đã đăng ký" phải lọc CONFIRMED.
  - **Số báo danh**: không có ở đây (`/api/v1/bibs?raceId=` hiện trống).
- **Đơn hàng:** `GET /api/v1/orders?page&limit=100` — danh sách **toàn cục** (bỏ qua raceId). Mỗi đơn có `source`, `agency.name`, `note`, `phase.code`, `referenceId`, `registrationDetails[]` (`registrationId, raceName, distance, price, commissionAmount, commissionPct`).
- **Bảng giá đợt:** `GET /api/v1/admin/pricing/races/{raceId}/phases`.
- **Người nhận thư xác nhận của đơn:** `GET /api/v1/orders/<mã đơn>/confirmation-recipients`.

## 🔴 Bẫy tra cứu (đã đo thật)
- **`GET /registrations` thiếu `raceId` → 0 bản ghi**, không báo lỗi. `runnerId` bị bỏ qua. `search` **không tìm theo mã đơn**, chỉ theo tên và thư.
- **`GET /orders?search=` bị bỏ qua hoàn toàn** — mã nào cũng ra cùng trang đầu.
- **`GET /users?search=` không tìm** — trả trang đầu. Phải kéo toàn bộ `GET /users?page=<n>&limit=100` rồi lọc tại chỗ.
- **`GET /runners?search=` có tìm thật** (chuỗi con).
- **`GET /registrations/by-runner` chỉ trả sáu trường.**
- Trường `total` có lúc trả **None** — đừng dùng để đối chiếu, tự đếm.
- **Quét liên tục ~100 giải bị chặn 429.** Cần dữ liệu nhiều giải thì quét `/orders` theo trang (khoảng 15 trang), nghỉ khoảng 1,2 giây mỗi trang. Quét `/orders` hay đứt vì quá hạn đọc — chạy lại là được, không phải lỗi dữ liệu.
- **Một ghi danh đại lý nằm trên hai đơn** (`agency-manual` + `agency-buyer`) → khử trùng lặp theo `registrationId`.
- Đếm ghi danh của đại lý: lọc `agencyId` ở **cấp ghi danh**, không theo `runner.agencyId`.
- Đếm suất của một người: quét nhiều khoá (hồ sơ, giấy tờ, thư, tên trên số báo danh, họ tên), đừng chỉ dựa `runnerId`.

## Nguồn đơn hàng + khuyến mại (`--with-order`)
Cờ `--with-order` gắn thông tin **đơn hàng** cho mỗi đăng ký (nối `registration.orderId` → `/api/v1/orders`). Trường thêm vào mỗi bản ghi (và cột xlsx):
- **`order_source`** = nguồn đơn: `embed` (nhúng web bán vé), `agency`/`agency-buyer`/`agency-manual` (đại lý), `haravan`, `migration` (nhập từ hệ cũ), `import-unreg`, `transfer` (chuyển nhượng), `distance-change`.
- **`order_agency`** = tên đại lý (ví dụ "Vàng A Tung", "HOÀ RJ"); `Platform (Web)` = bán trực tiếp. + `order_agency_id`.
- **`order_payment_method`** (ví dụ `haravan:1820186544`), **`order_external_no`** (mã đơn Haravan, ví dụ `#RJ141409NR`), `order_reference_id`, `order_landing_site`, `order_status` (PAID/PENDING…), `order_channel`, **`order_discount_amount`**.

⚠️ **Về mã khuyến mại:** trên đơn hàng, hệ KHÔNG lưu chuỗi mã đã dùng (mã áp bên Haravan). Danh mục mã = **mã giảm giá đại lý**, xem mục dưới (ví dụ HOÀ RJ có `CARERJ-UTCB26` 15%, `CARERJ-FSPTC26` 150.000 đồng). Ai dùng mã nào cho đơn nào thì phải nối với Haravan (chưa làm).

Đơn hàng là danh sách toàn cục → script tải 1 lần, ánh xạ theo id (đã kiểm: phủ 100% orderId của giải).

## Đại lý & mã giảm giá đại lý (quyền quản trị)
> ⚠️ Cần tài khoản **quyền quản trị**. 403 = không đủ quyền → KHÔNG thử lại, báo lỗi.

- **Danh sách đại lý:** `GET /api/v1/agencies?page&limit=10` (+ `filters={"search":"…"}` mã hoá JSON, `sort=[{"orderBy":"createdAt","order":"DESC"}]`). Trường: `id`(UUID), `name`, `code`(AG…), `affiliateCode`, `contactEmail/Phone`, `status`, `hasLoginAccount`, `loginAccounts[]`, thông tin ngân hàng, `commissionOverridePct`, `contractStartAt/EndAt`.
- **Mã giảm giá của 1 đại lý:** `GET /api/v1/agencies/discounts?agencyId=<uuid>&page&limit`. Trường: `code`, `discountType`(fixed_amount/percentage), `value`, `usageLimit`/`timesUsed`, `raceIds`+`races[]`, `haravanDiscountId`, `startsAt/endsAt`, `minOrderAmount`, `status`, `note`.
- **TẠO mã giảm giá:** `POST /api/v1/agencies/discounts` (tạo ở **Haravan trước** rồi lưu cơ sở dữ liệu). Thân yêu cầu: `agencyId` (bắt buộc), `discountType`+`value` (bắt buộc), `code` (trống = tự sinh, luôn HOA), `raceIds` (trống = mọi giải), `usageLimit`, `minOrderAmount`, `variantIds` (**chỉ khi raceIds có ĐÚNG 1 giải**), `buyerIds`, `startsAt/endsAt` (ISO), `phaseId`, `note`.
  - **⚠️ TẠO mã là HÀNH ĐỘNG GHI** → script bắt buộc `--yes`; agent/skill khác phải **hỏi xác nhận** trước khi gọi, KHÔNG tự chạy trong tác vụ hẹn giờ nếu chưa được duyệt.
  - Lỗi hay gặp: 400 "Mã đã tồn tại", 400 "Chọn cự ly thì phải chọn đúng 1 giải", 400 "Giải chưa đồng bộ Haravan", 404 "Race not found", 403 (không phải quản trị).

## Đường dẫn API GHI đã đo thật (mọi đường phải hỏi xác nhận, chạy thử trước, đọc lại sau)
Bản trước của skill ghi thiếu phần này nên từng dẫn tới kết luận sai "hệ không có đường ghi" (05/10/2026).
- **Xem trước đổi cự ly:** `POST /api/v1/orders/change-distance/preview` → tiền chênh, có tạo đơn bù hay không.
- **Đổi cự ly:** `POST /api/v1/orders/change-distance`. Hệ **tự gửi thư xác nhận** ngay (đo: đổi 20:12:12, thư đi 20:12:13) — đừng bắn thêm `send-update-email`. Hạ cự ly dùng được `markPaid` với `willTopUp=false` (không tạo đơn bù).
- **Sửa ghi danh:** `PATCH /api/v1/registrations/{id}` (ví dụ huỷ: `{status:"CANCELLED"}`).
- **Sửa hồ sơ vận động viên:** `PATCH /api/v1/runners/<id>` — **trả 200 kể cả mã bịa**, bắt buộc đọc lại.
- **Gửi thư xác nhận đơn:** `POST /api/v1/orders/<mã đơn>/send-confirmations`. Suất 0 đồng thì ô giá trong thư trống (`priceFormatted` = None).
- **Tạo ghi danh đơn lẻ / nhập đại lý:** xem skill `sky-tao-dang-ky-van-dong-vien`.

Mỗi lần ghi làm đổi tiền hoặc đổi vé → gửi một thư riêng cho `ac@racejungle.com` (luật 08/10/2026, chi tiết trong `sky-hop-thu-ho-tro`).

## Dùng script
```
# --- Đại lý & mã giảm giá ---
python3 scripts/get_race_data.py --list-agencies                 # liệt kê đại lý (code / id / tên)
python3 scripts/get_race_data.py --list-agencies --search "Cao Bằng"
python3 scripts/get_race_data.py --list-discounts --agency "HOÀ RJ"     # mã của 1 đại lý (UUID/code/tên)
# TẠO mã (GHI — cần --yes; bỏ --yes để chỉ xem trước):
python3 scripts/get_race_data.py --create-discount --agency AGC93DFCD9 \
  --code CAOBANG2026 --discount-type fixed_amount --value 100000 \
  --race-ids 2bdd3df0-... --usage-limit 50 --note "Ưu đãi phase 1" --yes

# --- Đăng ký ---
# tất cả đăng ký CONFIRMED của 1 giải theo mã, xuất JSON:
python3 scripts/get_race_data.py --race UTCB2026 --status CONFIRMED --out utcb2026.json
# KÈM nguồn đơn hàng + khuyến mại:
python3 scripts/get_race_data.py --race FSP2026 --status CONFIRMED --with-order --out fsp.xlsx
# theo raceId (UUID) trực tiếp, xuất xlsx:
python3 scripts/get_race_data.py --race-id 2bdd3df0-... --out utcb2026.xlsx
# tất cả giải OPEN:
python3 scripts/get_race_data.py --open-all --status CONFIRMED --out open_all.json
# chỉ liệt kê giải:
python3 scripts/get_race_data.py --list-races
```
Không có `--out` → in JSON ra màn hình. `--race` nhận mã giải (tự đổi sang id qua /races) hoặc dùng `--race-id` cho UUID. Script chưa có lệnh cho các đường GHI ở mục trên — gọi trực tiếp, chạy thử trước.

## Liên quan
`references/api.md` (đặc tả), bộ nhớ `reference-rj-crm-api-swagger` (166 đường dẫn API), `project-rj-update-master-bot`. KHÔNG lưu mật khẩu vào bộ nhớ.