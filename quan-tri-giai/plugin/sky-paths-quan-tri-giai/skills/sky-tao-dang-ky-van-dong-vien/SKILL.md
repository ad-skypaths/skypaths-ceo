---
name: "sky-tao-dang-ky-van-dong-vien"
description: "Tạo ĐĂNG KÝ ĐƠN LẺ cho 1 vận động viên vào 1 giải Race Jungle qua API admin.racejungle.com — khách VVIP, suất tặng, phần thưởng; kèm gửi thư xác nhận. Dùng khi cần \"tạo đăng ký cho X\", \"tặng bib\", \"cấp bib voucher\"."
---

# sky-tao-dang-ky-van-dong-vien — Tạo đăng ký đơn lẻ (khách VVIP / suất tặng / phần thưởng)

Tạo 1 đăng ký cho 1 vận động viên vào 1 giải. Nhập **hàng loạt từ danh sách đại lý** thì KHÔNG dùng skill này — dùng đường `POST /api/v1/orders/agency` (xem mục 6).

> Cập nhật 13/10/2026: bản 16/08 ghi "không sinh đơn, 0 đồng, không gửi được thư" — **đã lỗi thời**. Đo thật tháng 10/2026: lệnh tạo **có sinh đơn** (hai đơn), trả về `quotedPrice`, và gửi thư xác nhận được qua `send-confirmations`.

## 1. An toàn

- **Chạy trên máy Mac hoặc máy ảo đám mây** (07/12/2026 đã thử: máy chủ trả lời từ đám mây), cần **quyền quản trị**. Đăng nhập theo skill `sky-lay-du-lieu-he-quan-tri`.
- **TẠO = GHI** → script `scripts/create_registration.py` mặc định **chạy thử**; phải `--yes` mới tạo thật.
- **Đọc lại sau mỗi lần ghi** — nhiều đường ghi trả 200 kể cả khi sai.
- Không lưu mật khẩu vào bộ nhớ.

## 2. Nguyên tắc dùng thông tin vận động viên (Tổng giám đốc chốt 16/08)

- Tìm thấy vận động viên trong hệ → dùng **đúng thông tin đó**, đăng ký bằng `runnerId`, **không sửa hồ sơ** của họ.
- Chỉ đổi trường không cố định (ví dụ thông tin liên hệ cho lần thông báo này) khi yêu cầu của task nói rõ, và chỉ áp cho lần đó.
- **Trước khi tạo hồ sơ mới, tra đủ bốn đường**: căn cước, thư điện tử, số điện thoại, họ tên. Không có ai mới tạo mới — không đè lên hồ sơ người khác.
- **Dấu trong tên người là dữ liệu.** Tổng giám đốc gõ sao điền vậy; không tự thêm dấu. Tên in trên số báo danh giữ nguyên từng ký tự.
- Còn chờ anh Lâm: nếu vận động viên tự điền khác dữ liệu cũ thì có cập nhật hồ sơ không (chưa chốt).

## 3. Luồng tạo (đã chạy thật nhiều lần, tháng 10/2026)

1. **Tra vận động viên:** `GET /api/v1/runners?page&limit&search=` (tìm thật, theo chuỗi con). Trường có: `id, userId, name, firstName, lastName, email, phone, cccd, dob, gender, nationality, address, bloodType, club, sosName, sosPhone, healthStatus, medicalInfo, guardian*, athleteId, publicToken, agencyId, status`.
2. **Lấy cự ly:** `GET /api/v1/races/<id>` → `variants[]` = `{id (raceVariantId), title, distance, price, haravanVariantId, inventoryQuantity, inventoryManagement, inventoryPolicy}`.
3. **Tạo:** `POST /api/v1/registrations {raceId, runnerId, raceVariantId, distance}` → 201, trạng thái CONFIRMED. Trùng → 409. (Lỗi 500 ngày trước chỉ do `runnerId` giả.)
4. **🔴 Đọc lại mã đơn:** lệnh tạo sinh **HAI đơn**; suất chạy trỏ vào đơn **thứ hai**, còn mã đơn trả về trong phản hồi là đơn **thứ nhất**. Luôn `GET` lại ghi danh, lấy `registration.orderId`, rồi lấy `referenceId` (dạng `RJ-...`) từ đơn đó.
5. **🔴 Vá thư điện tử:** lệnh tạo **không nhận trường `email`** — tạo xong thư vẫn trống. Phải `PATCH` thêm một lần rồi đọc lại.
6. **Suất tặng:** `registrationType` là `comp`, giá 0 đồng, và **ghi lý do tặng** trong hệ (kế toán cần; ba suất tặng ngày 08/10 thiếu lý do đã bị kế toán hỏi lại).
7. **Báo kế toán:** mỗi suất tạo ra gửi một thư riêng cho `ac@racejungle.com` (họ tên · sự kiện · cự ly · mã đơn · giá niêm yết · lý do tặng · người cấp) — luật Tổng giám đốc chốt 08/10/2026.

Huỷ 1 đăng ký: `PATCH /api/v1/registrations/<id> {status:"CANCELLED"}`.

## 4. Gửi thư xác nhận

- Xem trước người nhận: `GET /api/v1/orders/<mã đơn>/confirmation-recipients`.
- Gửi: `POST /api/v1/orders/<mã đơn>/send-confirmations` (đã chạy thật nhiều lần).
- **So khớp thư người nhận với thư mong đợi TRƯỚC khi gửi.** Lệch thì dừng — đã có ca hồ sơ bị đổi chủ, thư suýt đi sai người.
- 🔴 **Suất 0 đồng:** `priceFormatted` trả về **None**, thư biên nhận sẽ hiện ô giá trống. Mặc định **không** dùng thư tự động này cho suất tặng; viết thư riêng từ hộp thư hỗ trợ (skill `sky-hop-thu-ho-tro`). Chỉ dùng thư tự động cho suất 0 đồng khi Tổng giám đốc nói rõ (như lô Hải Nguyễn ngày 10/10/2026).

## 5. Kiểm đủ trường bắt buộc và thư xin bổ sung

`REQUIRED_FIELDS` trong script: `name, gender, dob, phone, email, cccd, nationality, sosName, sosPhone, healthStatus` (điều chỉnh theo yêu cầu đăng ký thực tế). Thiếu trường nào → nhánh gửi thư xin bổ sung tới `runner.email`, kèm đường liên kết để vận động viên tự điền (mẫu `PROFILE_LINK_TMPL` dùng `publicToken` — **chưa xác nhận đường thật với anh Lâm, kiểm trước khi gửi khách**). Gửi qua Resend (curl trên máy, khoá `RJ Birthday Mail/.resend_key`), chỉ khi `--send-email --yes`.

## 6. Nhập từ danh sách đại lý (không phải skill này, ghi để khỏi nhầm)

- Dùng `POST /api/v1/orders/agency`, **mỗi người một lệnh** → mỗi người một đơn. Đường này **không** mắc lỗi mất thư điện tử.
- Mỗi lần gọi sinh hai đơn: `agency-manual` (trả trong phản hồi) và `agency-buyer`. **Thư xác nhận chỉ gửi được vào đơn `agency-buyer`** — gửi vào `agency-manual` thì danh sách người nhận rỗng.
- Giấy tờ tuỳ thân có đuôi `-1`, `-2` hay ký tự không phải chữ số = đại lý đặt suất trống → **dừng và hỏi**.
- Bảng tính hay làm rụng chữ số 0 đầu ở căn cước và số điện thoại → thêm lại và kiểm mã tỉnh, giới tính, năm sinh.
- Luật và script chi tiết: bộ nhớ `areas/rj-s-nhap-danh-sach-dai-ly`.

## 7. Dùng script

```
# xem trước (không ghi): tìm vận động viên + kiểm trường + (nếu thiếu) xem trước thư
python3 scripts/create_registration.py --runner "Nguyen Van A" --race UTCB2026 --distance 25KM
# trùng tên → chọn:
python3 scripts/create_registration.py --runner "Nguyen Van A" --race UTCB2026 --distance 25KM --pick 2
# thiếu trường → gửi thư xin bổ sung thật:
python3 scripts/create_registration.py --runner a@mail.com --race UTCB2026 --distance 25KM --send-email --yes
# đủ trường → TẠO THẬT:
python3 scripts/create_registration.py --runner a@mail.com --race UTCB2026 --distance 25KM --yes
```
`--runner` nhận tên / thư / số điện thoại / căn cước. Sau khi script tạo xong, **làm tiếp bước 4 đến 7 của mục 3 bằng tay** (đọc lại mã đơn, vá thư, lý do tặng, báo kế toán) — script cũ chưa tự làm các bước này.

## 8. Còn chờ anh Lâm

- Lệnh tạo sinh hai đơn và trả mã đơn sai; lệnh tạo không nhận `email`.
- Thư biên nhận suất 0 đồng hiện ô giá trống.
- Tồn kho có bị trừ khi tạo đơn lẻ hay không — ngày 16/08 đo là không trừ; từ khi lệnh tạo bắt đầu sinh đơn thì chưa đo lại. Đo trước khi khẳng định.
- Đường liên kết tự điền hồ sơ bằng `publicToken`.

## Liên quan
`sky-lay-du-lieu-he-quan-tri` (đăng nhập, tra cứu), `sky-hop-thu-ho-tro` (thư cho khách, báo kế toán), `sky-tao-ma-giam-gia` (mã 100%). Không lưu mật khẩu vào bộ nhớ.