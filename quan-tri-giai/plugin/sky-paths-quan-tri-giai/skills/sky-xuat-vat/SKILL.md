---
name: "sky-xuat-vat"
description: "Lập danh sách đầu vào để kế toán Sky Paths xuất hoá đơn giá trị gia tăng: tìm tiền thật đã về tài khoản công ty, khớp với hệ quản trị Race Jungle, lưu ảnh giao dịch lên Shared Drive theo ngày, rồi gửi kế toán. Gọi khi nói \"kiểm hoá đơn Sky Paths\"."
---

# Kiểm hoá đơn Sky Paths

Câu gọi: **"kiểm hoá đơn Sky Paths"**.

Việc phải làm, đúng bảy bước dưới đây, không đảo thứ tự. Nguyên tắc trùm lên tất cả: **chỉ xuất hoá đơn những khoản tiền thật đã về tài khoản công ty**. Một hoá đơn xuất cho khoản tiền không có là hoá đơn khống.

---

## Quy trình hằng ngày đang chạy

Giám đốc Sky Paths chụp ảnh giao dịch trong ngày và gửi vào nhóm kế toán. Một số khoản sẽ không có ảnh vì giám đốc sót hoặc bận quên chụp, nhưng khách thường gửi thư đối soát vào hộp thư hỗ trợ. Gần hết ngày kế toán vào khớp số đơn với hệ quản trị rồi xuất hoá đơn. Skill này làm thay phần khớp và lập danh sách.

---

## Bước 0 — Nơi để đồ

Mã lệnh chạy **trên máy Tổng giám đốc**, bằng `~/.rj-mailbox-venv/bin/python -u`, trong thư mục:

`~/Documents/Claude/Projects/Race Jungle/RJ Marketing/Support/He support v3/`

Thư mục ảnh hoá đơn trên Shared Drive Sky Paths:

`~/Library/CloudStorage/GoogleDrive-1@ultratrail.vn/Shared drives/SKY HR & FINANCE/01 FINANCE/01 Kế toán/01 Hoá đơn/<năm>.<tháng>.<ngày>/`

**Tên thư mục ngày có thể có dấu cách ở cuối** — ví dụ thật: `2026.10.28-30 `. Đừng bao giờ tự gõ tên thư mục; luôn liệt kê thư mục mẹ rồi lấy đúng chuỗi tên ra dùng.

Trước khi chạy bất cứ thứ gì chạm vào mạng trên máy này, phải ép về giao thức mạng bản bốn, nếu không Gmail và mã quét sẽ treo:

```python
exec(open(G + u"_zu7_ep_ipv4.py", encoding="utf-8").read())
```

Các tệp nạp bằng `exec` phải cắt bỏ phần `if __name__`: `.split(u"if __name__")[0]`.

---

## Bước 1 — Tìm tất cả giao dịch tiền vào

Ba nguồn, phải quét cả ba, không được bỏ nguồn nào:

1. **Tin nhắn ngân hàng trên máy Tổng giám đốc** — `TIN_NGAN_HANG.py`, hàm `doc(so_ngay, tu_khoa)`, đọc `~/Library/Messages/chat.db`. Đây là nguồn **duy nhất** nói rõ **tiền vào tài khoản nào**: phải đọc trường văn bản nguyên văn, trong đó có dạng `TK 260xxx3740 tai BIDV +704,000VND vao 14:03 28/10/2026`.
2. **Ảnh trong thư mục Hoá đơn theo ngày** trên Shared Drive.
3. **Hộp thư support@skypaths.vn** — khách tự gửi chứng từ đối soát. Trong thời gian chuyển hộp (từ 05/12/2026), quét cả hộp cũ support@racejungle.com nếu chủ giải chưa bật chuyển tiếp.

Chỉ lấy **tiền vào** liên quan tới giải chạy. Tuyệt đối không chạm, không trích, không báo cáo tin nhắn chi tiêu cá nhân, thẻ tín dụng hay khoản vay của Tổng giám đốc.

### Hai tài khoản nhận — bẫy đắt nhất của việc này

Trong giai đoạn chuyển giao sang Sky Paths có **hai** tài khoản cùng nhận tiền vé:

| Pháp nhân | Tài khoản | Nội dung chuyển khoản thường gặp |
|---|---|---|
| Công ty Cổ phần Sky Paths | Techcombank **{{SKY_SEC:STK_SKYPATHS_TECHCOMBANK}}** | `RJ-T-xxxxxxxxxx` — mã chuyển khoản của suất chạy |
| Công ty Cổ phần Đường Đua Mới | BIDV **{{SKY_SEC:STK_DDM_BIDV_1}}** | `DOICULY <mã đơn>`, hoặc mã đơn của cổng bán vé ngoài |

**Khoản về Đường Đua Mới thì Sky Paths không được xuất hoá đơn.** Khách mua qua cổng ngoài (ActiUp) có nội dung chuyển khoản là mã đơn của cổng, không phải mã `RJ-T-`, nên rất dễ bị xếp lẫn vào Sky Paths. Tách riêng, ghi rõ tài khoản nhận và giờ tiền về, để kế toán tự quyết pháp nhân nào xuất.

### Ảnh biên lai — xử lý trước khi tin

- **Trùng lặp**: thư mục từng có 16 tệp mà chỉ 13 ảnh khác nhau. Luôn `md5 -q` để lọc trùng trước khi đọc.
- **Ký tự đọc lẫn**: trên ảnh, chữ `l`, chữ `I` và số `1` nhìn như nhau; chữ `O` và số `0`; chữ `S` và số `5`; chữ `B` và số `8`. Khớp mã chuyển khoản **phân biệt chữ hoa chữ thường trước**, rồi khớp lại lần hai sau khi quy đổi các cặp trên. Thực tế hai trong chín mã chỉ khớp được ở lần thứ hai.
- **Số tiền trên ảnh KHÔNG phải nguồn số.** Nguồn số là **sao kê ngân hàng** và hệ quản trị. Nếu số trên ảnh lệch số trong hệ, dừng lại hỏi Tổng giám đốc đối chiếu sao kê, rồi lấy số sao kê làm chuẩn — và nói thẳng trong thư gửi kế toán rằng không được lấy số từ ảnh.
- Ảnh có thể là màn hình hệ quản trị chứ không phải biên lai ngân hàng. Phân loại rõ.

---

## Bước 2 — Khớp với hệ quản trị Race Jungle

Gốc: `https://admin.racejungle.com/api/v1`. Dùng lại khối mở đầu có hàm `goi(path, method, body)`.

Bẫy đã trả giá để biết:

- **`GET /orders` bỏ qua hoàn toàn tham số `raceId`.** Phải kéo hết (khoảng hai nghìn tư đơn, chừng hai phút rưỡi) rồi lọc tại chỗ. **Lưu đệm ra tệp JSON** để chạy lại tức thì.
- **`GET /registrations?limit=1000` lặng lẽ cắt ở một nghìn bản ghi.** Phải phân trang `page=N&limit=200`.
- `GET /registrations` **thiếu `raceId` thì trả về 0 bản ghi**, không báo lỗi.
- `GET /orders?search=` và `GET /users?search=` bị bỏ qua hoàn toàn.
- **Múi giờ lệch bảy tiếng**: mọi `createdAt` của hệ là giờ quốc tế. Tin nhắn ngân hàng đã là giờ Việt Nam. **Luôn cộng bảy tiếng** rồi mới ghi vào bảng. Phép thử: nếu thấy can thiệp xảy ra *trước* khi tiền về thì gần như chắc đang quên cộng.

### Trường `source` của đơn hàng phân loại mọi thứ

`distance-change` · `agency-buyer` · `agency-manual` · `embed` · `admin-manual` · `agency`.

Với đơn `distance-change`, trường `registrationDetails` **rỗng** — phải tìm người qua `user.email`, và **`runners[0].distance` giữ chuỗi cự ly cũ sang mới**, dạng `"42KM → 70KM"`. **Đừng bao giờ suy cự ly cũ từ số tiền chênh** — đã sai hai dòng vì làm thế. Khi suất gốc là suất tặng, chuỗi này là `"? → 25KM"`.

---

## Bước 3 — Ba phép soi bắt buộc trước khi đưa một dòng vào danh sách

**Phép soi một — số tiền bằng đúng nguyên giá một cự ly.** Nếu tiền chênh của một lệnh đổi cự ly **bằng đúng giá niêm yết trọn một cự ly** (chứ không phải mức chênh giữa hai cự ly), thì **mở suất gốc ra xem có phải suất tặng 0 đồng không**. Dấu hiệu: `registrationType` là `comp`, `parentOrderId` rỗng, `runners[0].distance` bắt đầu bằng dấu hỏi. Lệnh đổi cự ly chạy trên suất tặng làm hệ tính chênh bằng trọn giá cự ly mới rồi **tự đánh dấu đã trả sau hai giây** — ngân hàng không hề nhận đồng nào. Một ca thật: suất tặng 25 ki lô mét trả thưởng giải Hà Giang, hệ sinh ra khoản 2.400.000 đồng, xuất theo bảng thô là hoá đơn khống.

**Phép soi hai — đối chiếu bảng giá theo đúng giai đoạn.** Giá niêm yết: 5 ki lô mét 499.000 · 10 ki lô mét 1.400.000 · 25 ki lô mét 2.400.000 · 42 ki lô mét 3.200.000 · 70 ki lô mét 3.900.000 · 100 ki lô mét 4.500.000 · 160 ki lô mét 6.800.000. Hệ số giai đoạn: Priority 0,60 · Early Bird 0,75 · Noon 0,88 · Late và Regular 1,00. Phí nâng cự ly bằng chênh lệch giá nhân hệ số của **giai đoạn tại thời điểm đổi**. Số tiền không khớp bảng giá là dấu hiệu khách trả theo báo giá cũ, hoặc hệ dùng sai hệ số — ghi vào ghi chú, không im lặng xuất.

**Phép soi ba — một lượt soi lỗi độc lập.** Bảng có số thì **phải qua một agent soi lỗi riêng** trước khi gửi: cộng lại tổng, đối chiếu từng dòng với bảng giá, soi lại việc gán ảnh. Lượt soi này từng bắt được một dòng thu thiếu và một kiểu gán ảnh sai hàng loạt.

---

## Bước 4 — Lập danh sách đầu vào

Một tệp Excel, ba trang:

**Trang một — khoản xuất hoá đơn.** Mỗi dòng: Số thứ tự · Họ và tên hoặc tên công ty · Số căn cước công dân hoặc hộ chiếu, hoặc mã số thuế nếu là công ty · **Địa chỉ đầy đủ theo tên phường xã mới** · Thư điện tử · Số điện thoại · Nội dung thanh toán · Cự ly cũ · Cự ly mới · Số tiền đã thanh toán · Giải chạy · Mã đơn hàng · Giờ ghi nhận theo giờ Việt Nam · Tài khoản nhận · Ảnh biên lai · Ghi chú.

**Trang hai — khoản không xuất hoặc thuộc pháp nhân khác**, tô màu khác, mỗi dòng nói rõ vì sao.

**Trang ba — cách lập danh sách**: nguồn từng con số, cách khớp mã, những biên lai chưa tìm được chủ, ngày lập và số phiên bản.

Về địa chỉ: hệ quản trị có trường `runnerAddress` ở ghi danh và `address` ở hồ sơ vận động viên, nhưng **rất thường rỗng hoặc chỉ ghi tên tỉnh thành**. Dòng nào thiếu thì **ghi rõ là thiếu**, liệt kê tên những người đó trong thư, và đề nghị kế toán cho biết có cần địa chỉ đầy đủ không — có thì bộ phận hỗ trợ viết thư hỏi từng khách. **Đừng tự điền, đừng tự suy ra phường xã.** Khách cá nhân không có mã số thuế; chỉ hỏi mã số thuế khi khách cần hoá đơn cho công ty.

Tệp để ở `~/Downloads/RJ ke toan/`, tên có ngày và số phiên bản ở cuối. **Không ghi đè bản cũ**, bản cũ chuyển vào thư mục `Old + tên chủ đề`.

---

## Bước 5 — Lưu ảnh giao dịch lên Shared Drive theo ngày

Mỗi khoản doanh thu đầu vào tìm được phải có **một ảnh giao dịch lưu vào thư mục ngày** trên Shared Drive Sky Paths, cùng chỗ với các ảnh giám đốc đã chụp:

`.../01 Hoá đơn/<năm>.<tháng>.<ngày>/`

- Liệt kê thư mục mẹ để lấy **đúng** tên thư mục ngày (có thể có dấu cách cuối); chưa có thì tạo mới theo đúng khuôn `2026.10.28` hoặc `2026.10.28-30` cho khoảng ngày.
- Tên tệp ảnh đặt theo dạng `<ngày>_<mã đơn>_<số tiền>.png` để kế toán tra ngược được, ví dụ `20261029_RJ-OqU3JOeReXEX_700000.png`.
- Khoản nào giám đốc đã chụp thì **giữ ảnh của giám đốc**, chỉ đổi tên nếu cần, không chụp lại.
- Khoản nào thiếu ảnh thì lấy ảnh màn hình giao dịch tương ứng trong hệ quản trị hoặc ảnh chứng từ khách gửi qua thư, và **ghi rõ trong ghi chú đây là ảnh thay thế, không phải biên lai ngân hàng**.
- Không xoá, không ghi đè ảnh có sẵn trong thư mục.

---

## Bước 6 — Gửi kế toán

Gửi từ `support@skypaths.vn` tới **`ketoan@skypaths.vn`**, đồng kính gửi **`{{SKY_SEC:EMAIL_GD_SKYPATHS}}`**. Đây là ngoại lệ có chỉ định rõ của luật một đối một — `gui_moi()` chặn nhiều người nhận, nên dùng mã gửi riêng tự dựng `EmailMessage` có trường đồng kính gửi.

Thân thư phải có, theo thứ tự:

1. Bảng các khoản xuất hoá đơn, có dòng tổng.
2. Tài khoản nhận, kỳ đối chiếu, và câu nói rõ số liệu **đã được đối chiếu sao kê ngân hàng**.
3. Các khoản bị loại, từng khoản nói rõ lý do và tiền về tài khoản nào.
4. Những việc kế toán cần biết trước khi xuất: ai thiếu địa chỉ, ai chưa có mã số thuế, đơn nào trong hệ chưa đánh dấu đã trả, và **câu cảnh báo đừng lấy số tiền từ ảnh biên lai**.
5. Tệp Excel đính kèm.

Khuôn thư dùng `DUNG_THU.py`. Chữ ký chuẩn sáu dòng và dòng *"Hệ thống support được hỗ trợ bởi AI Agents"* giữ nguyên.

**Cổng rắn trong mã gửi**, phải có đủ, mặc định chạy thử, thêm `--yes` mới gửi thật:

- Chặn chuỗi cấm trong thân thư: `{{SKY_SEC:STK_CA_NHAN_TGD_1}}`, `{{SKY_SEC:STK_CA_NHAN_TGD_2}}`, `DANG QUANG DUC`. Số tài khoản cá nhân của Tổng giám đốc tuyệt đối không vào thân thư.
- Kiểm thân thư có đúng con số tổng đã đối chiếu.
- Kiểm đủ tệp đính kèm, tệp thân thư và ảnh biểu trưng.
- Ghi vào sổ `DA_GUI_v3.txt` sau khi gửi.

---

## Bước 7 — Báo lại Tổng giám đốc

Sau khi gửi, báo gọn: đã gửi bao nhiêu khoản bao nhiêu tiền cho ai, những khoản bị loại và vì sao, **những biên lai chưa tìm được chủ**, và **những điều chỉ Tổng giám đốc quyết được** — ví dụ một dòng thu thiếu so với bảng giá, hay một khoản lệch vài nghìn đồng do phí chuyển tiền liên ngân hàng (xuất theo số phải thu và ghi nhận còn thiếu, hay xuất theo số thực nhận).

Mọi can thiệp làm thay đổi tiền hoặc thay đổi vé vẫn phải gửi **một thư riêng ngay** cho `ac@racejungle.com` theo luật kế toán nội bộ — thư gửi Sky Paths không thay thế việc đó.

---

## Luật không được phá

- **Quy tắc ba số**: số hệ tính bằng số đã báo khách bằng số thực nhận. Lệch một đồng là dừng và báo Tổng giám đốc.
- Tiền ra khỏi công ty (hoàn tiền, trả lại chênh) **không tự xử lý**, giữ lại chờ Tổng giám đốc.
- **Không viết tắt** trong thư, trong báo cáo, trong tên cột bảng. Viết "ki lô mét", không viết "km".
- **Đọc lại sau mỗi lần ghi** để xác minh, không tin mã trả về.
- Dấu thanh trong tên người là dữ liệu, không phải chính tả. Hệ ghi sao giữ vậy.
- Thấy không chắc thì **dừng lại hỏi**, đặc biệt trước khi xuất một hoá đơn.