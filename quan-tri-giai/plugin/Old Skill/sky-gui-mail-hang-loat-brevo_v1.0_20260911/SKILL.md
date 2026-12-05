---
name: sky-gui-mail-hang-loat-brevo
description: "GỬI MAIL HÀNG LOẠT qua Brevo, hai chế độ: chiến dịch (một nội dung cho cả danh sách) và cá nhân hoá. Quy trình 7 bước tự đủ, có cổng kiểm từng bước. Dùng khi cần gửi bản tin, email gửi đồng loạt, nhắc hạn khuyến mại, chăm sóc khách hàng bằng mail. GỬI = KHÔNG LẤY LẠI ĐƯỢC, mặc định chỉ tạo bản nháp."
---

# sky-gui-mail-hang-loat-brevo — phiên bản 1.0

---

## 0. HỢP ĐỒNG CỦA SKILL

**LÀM:** gửi một email cho một danh sách người nhận qua Brevo, theo hai chế độ — chiến dịch (một nội dung cho cả danh sách) hoặc cá nhân hoá (mỗi người một nội dung).
**KHÔNG LÀM:** không viết nội dung, không tự chọn danh sách người nhận, không tự quyết định giờ gửi, không tự đổi tiêu đề.

🔴 **GỬI MAIL HÀNG LOẠT LÀ HÀNH ĐỘNG KHÔNG LẤY LẠI ĐƯỢC.** Một lượt gửi tới 37.394 hộp thư bên ngoài. Sai một chữ trong tiêu đề là 37.394 người đọc chữ sai. Skill này **mặc định KHÔNG GỬI**, chỉ tạo bản nháp. Chỉ gửi khi có đủ hai điều: người giao việc **đã nhận được mail thử vào hộp thư của chính mình** và **đã duyệt bằng câu nói rõ ràng**.

### ĐẦU VÀO BẮT BUỘC — thiếu thì DỪNG và hỏi

| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `CHE_DO` | `CHIEN_DICH` (một nội dung cho cả danh sách) \| `CA_NHAN_HOA` (mỗi người một nội dung) |
| 2 | `TIEU_DE` — nguyên văn, không tự sửa | `Mức giá Priority cho Ultra Cao Bằng và Cúc Phương` |
| 3 | `NOI_DUNG` — thân mail do người giao việc cung cấp | đoạn chữ hoặc tệp HTML |
| 4 | `NGUOI_GUI` — địa chỉ gửi, chọn theo mục 5.2 | `support@racejungle.com` |
| 5 | `DANH_SACH` — `listId` đã có, hoặc đường dẫn tuyệt đối tới tệp CSV cần nạp | `5` hoặc `…/Danh sach chan email/….csv` |
| 6 | `GIO_GUI` — giờ Việt Nam, hoặc `NGAY` | `09/09/2026 07:35` |
| 7 | `MAIL_THU` — hộp thư của người duyệt | `{{SKY_SEC:EMAIL_CHROME_TGD}}` |
| 8 | `CAP_TINH_XAO` | `1` \| `2` \| `3` — **mặc định `3`**, xem mục 6 |

### ĐẦU RA CAM KẾT

Ba tệp, trong `~/Documents/Claude/Projects/Race Jungle/RJ Marketing/Email & ZNS/Email Blast 2026-2027/`:
- `RJ_Email_<TenDot>_<YYYYMMDD>_v<N>.html` — thân mail bản cuối
- `<TenDot>_Brevo_Import_<YYYYMMDD>_v<N>.csv` — tệp nạp danh bạ, cột `EMAIL,FIRSTNAME,LASTNAME`
- `<TenDot>_BaoCao_<YYYYMMDD>_v1.txt` — số gửi, số tới nơi, mã bật lại, tỉ lệ mở, so với mốc mục 9

Không ghi đè; bản cũ chuyển vào `Old Email Blast 2026-2027/`.

### ĐỐI TƯỢNG DÙNG

Agent độc lập hoặc orchestrator. Skill **tự đủ** — mọi mã số danh sách, mã số người gửi, câu lệnh và đường dẫn đều ghi thẳng ở đây, không phải đi hỏi task khác.

---

## 1. NGUYÊN LIỆU

| Nguyên liệu | Nguồn chính xác | Cách kiểm đúng | Thiếu thì |
|---|---|---|---|
| Khoá Brevo v3 | `{{SKY_SEC_DIR}}/.brevo_key` (dự phòng: `…/RJ Marketing/RJ MKT EMAIL/.brevo_key`) | `GET /v3/account` trả `email` của tài khoản | dừng, báo thiếu — **tuyệt đối không tạo khoá mới** |
| Thân mail | `NOI_DUNG` do người giao việc cung cấp | có đủ lời chào, thông điệp chính, nút bấm, chân trang | dừng, **không tự viết** |
| Danh sách người nhận | `listId` có sẵn, hoặc CSV do người giao việc chỉ định | mục 3.2 | dừng, **không tự chọn danh sách** |
| Bộ nhận diện Race Jungle | nền `#eef1ed` · đầu thư `#12352a` · màu nhấn cam `#e2622a` · bảng rộng 600px · CSS viết thẳng trong thẻ | mục 3.3 | dùng đúng bộ này, không đổi màu |
| Danh sách đã có trên Brevo | `GET /v3/contacts/lists` | mục 5.1 | — |

---

## 2. CÔNG CỤ

### 2.1 Chạy ở đâu — hai đường, dùng đúng đường

| Việc | Chạy bằng | Vì sao |
|---|---|---|
| Đọc danh sách, đọc người gửi, đọc chiến dịch, **tạo** chiến dịch | **Brevo MCP** ngay trong phiên | chạy được từ máy chủ đám mây, nhanh, không cần khoá |
| **Sửa** chiến dịch, **nạp** danh bạ, **gửi thử**, gọi bất kỳ đường dẫn API nào MCP không có | **MÁY THẬT** qua `Desktop_Commander__start_process` chạy `curl` | máy chủ đám mây **chặn** `api.brevo.com` khi gọi thẳng bằng `curl`; MCP thì được |

🔴 **BẪY:** thấy `curl https://api.brevo.com/...` trong máy chủ đám mây trả về lỗi kết nối rồi kết luận "Brevo hỏng" là **SAI**. Chuyển sang máy thật, hoặc dùng MCP.

### 2.2 Các lệnh trên MÁY THẬT — chép nguyên văn

```bash
K=$(cat ~/Documents/Duc\'s\ Sec/.brevo_key)

# Nạp danh bạ từ CSV (dấu chấm phẩy ngăn cột)
curl -s -X POST https://api.brevo.com/v3/contacts/import \
  -H "api-key: $K" -H "Content-Type: application/json" \
  -d '{"fileBody":"EMAIL;FIRSTNAME;LASTNAME\na@x.com;Duc;Dang\n",
       "listIds":[5],"updateExistingContacts":true,"emailBlacklist":false}'

# Sửa một chiến dịch (chạy được cả khi chiến dịch ĐANG HẸN GIỜ — vẫn giữ nguyên lịch)
curl -s -X PUT https://api.brevo.com/v3/emailCampaigns/4 \
  -H "api-key: $K" -H "Content-Type: application/json" \
  -d '{"sender":{"name":"Race Jungle","email":"support@racejungle.com"},
       "subject":"…","htmlContent":"…"}'

# Gửi thử vào hộp thư người duyệt
curl -s -X POST https://api.brevo.com/v3/emailCampaigns/4/sendTest \
  -H "api-key: $K" -H "Content-Type: application/json" \
  -d '{"emailTo":["{{SKY_SEC:EMAIL_CHROME_TGD}}"]}'

# Đọc kết quả sau khi gửi
curl -s "https://api.brevo.com/v3/emailCampaigns/4?statistics=globalStats" -H "api-key: $K"
```

### 2.3 Chế độ CA_NHAN_HOA — công cụ gửi lô

Chỉ dùng khi **mỗi người một nội dung khác nhau** (mã giảm giá riêng, quà sinh nhật). Chạy trên máy thật:

```
python3 ~/Documents/Claude/Projects/Race\ Jungle/RJ\ App/RJ\ AI\ Skill/send-mass-mail-brevo/scripts/send_mass_mail_brevo.py \
  --messages msgs.json --yes --report report.json
```

Tệp `msgs.json`:
```json
{"from":"Race Jungle <product@racejungle.com>",
 "campaign":"rj-nl-2026-07","idempotency_prefix":"rj-nl-20260728",
 "messages":[{"email":"a@x.com","subject":"…","html":"…","text":"…"}]}
```
- Bỏ `--yes` ⇒ **chạy khô**: đếm, kiểm, khử trùng, báo số sẽ bỏ qua. Đây là mặc định.
- Brevo **không có** `Idempotency-Key` → công cụ tự ghi sổ `.sent_<prefix>.json` sau **mỗi** mail ⇒ chết giữa chừng chạy lại vẫn an toàn.
- Gửi được = kết quả có `messageId`.
- 🔴 Chế độ này **không có nút huỷ đăng ký** và **không có thống kê chiến dịch**. Trên 2.000 người nhận mà nội dung giống nhau ⇒ **bắt buộc dùng `CHIEN_DICH`**, không dùng chế độ này.

---

## 3. CÁC BƯỚC LÀM

### Bước 3.1 — Chốt nguyên văn tiêu đề và thông điệp

Chép `TIEU_DE` **đúng từng ký tự** như người giao việc gõ. Không viết tắt. Không tự thêm biểu tượng cảm xúc. Không tự "làm cho hấp dẫn hơn".

Nếu người giao việc đổi tiêu đề giữa chừng: đổi ở **cả ba chỗ** — thẻ `<title>`, dòng tiêu đề lớn trong thân mail, và trường `subject` của chiến dịch. Sót một chỗ là lỗi.

**CỔNG KIỂM 3.1:** đọc ngược ba chỗ đó, cả ba phải khớp từng ký tự với câu người giao việc gõ.

### Bước 3.2 — Chuẩn bị danh sách người nhận

Nếu `DANH_SACH` là một `listId` đã có ⇒ bỏ qua bước này.

Nếu là CSV, dựng tệp nạp đúng ba cột `EMAIL,FIRSTNAME,LASTNAME`:
- `FIRSTNAME` = **tên gọi** (từ cuối cùng trong họ tên).
- `LASTNAME` = **họ và đệm** = họ tên đầy đủ bỏ đi từ cuối.
- Lời chào trong mail viết là `Dear {{ contact.LASTNAME }} {{ contact.FIRSTNAME | default : "đồng run" }},` — ghép lại ra **đúng thứ tự tiếng Việt**.

🔴 **BẪY:** nạp mỗi `FIRSTNAME` rồi chào `Dear {{ contact.FIRSTNAME }}` sẽ ra "Dear Đức" — cụt lủn, sai văn hoá. Phải nạp cả hai cột.

Đếm và báo bốn con số trước khi nạp: tổng dòng · số dòng thiếu họ tên · số dòng chỉ có một từ · số thư trùng.

Nạp bằng lệnh `contacts/import` mục 2.2 (`updateExistingContacts: true`).

**CỔNG KIỂM 3.2:** `GET /v3/contacts/lists/<id>` trả `uniqueSubscribers` **lệch không quá 5 dòng** so với số dòng tệp CSV. Lệch nhiều hơn ⇒ dừng, tìm nguyên nhân.

### Bước 3.3 — Dựng thân mail theo bộ nhận diện

Bảng ngoài rộng 600px, căn giữa. Nền trang `#eef1ed`. Dải đầu thư `#12352a` chữ trắng. Nút bấm nền `#e2622a` chữ trắng, bo góc 4px. Mọi CSS viết **thẳng trong thuộc tính `style`** — hộp thư không đọc `<style>` ở đầu trang.

Chân trang **không tự viết dòng huỷ đăng ký** — Brevo tự chèn ở chế độ chiến dịch.

**CỔNG KIỂM 3.3:** mở tệp HTML, kiểm ba điều: bảng đúng 600px · không có thẻ `<style>` nào chứa quy tắc bắt buộc · không có ảnh nào trỏ tới đường dẫn trên máy (`file://` hoặc đường dẫn tương đối).

### Bước 3.4 — Tạo chiến dịch ở dạng bản nháp

Qua MCP `email_campaign_management_create_email_campaign`:
```
name, subject, htmlContent, sender:{name,email}, recipients:{listIds:[…]}
```

🔴 **HAI BẪY BẮT BUỘC BIẾT:**
1. **Không truyền trường `tag`.** Brevo trả `405 — You are not allowed to avail tag option for your campaign` và **hỏng cả lệnh tạo**.
2. **Truyền người gửi bằng `{name, email}`, KHÔNG bằng `{id}`.** Truyền bằng `id` thì mail gửi đi hiện tên người gửi là `[DEFAULT_FROM_NAME]` — lỗi đã xảy ra thật. Nếu lỡ tạo bằng `id`, sửa lại bằng lệnh `PUT` mục 2.2.

**CỔNG KIỂM 3.4:** `GET` lại chiến dịch vừa tạo, đọc `sender.name` — phải ra `Race Jungle`, **không được** là `[DEFAULT_FROM_NAME]`.

### Bước 3.5 — Gửi thử và chờ duyệt

Gửi thử vào `MAIL_THU` bằng lệnh `sendTest` mục 2.2, rồi **dừng lại và hỏi**:

> Đã gửi mail thử vào `<MAIL_THU>`. Anh kiểm giúp: tiêu đề, lời chào có ra đủ họ tên không, các đường dẫn bấm có đúng không. Anh duyệt thì tôi hẹn giờ gửi.

🔴 **Không được đi tiếp khi chưa có câu duyệt.** Mail thử vào hộp thư ≠ đã được duyệt.

**CỔNG KIỂM 3.5:** trong đoạn hội thoại có câu duyệt rõ ràng của người giao việc, đặt **sau** lúc gửi mail thử.

### Bước 3.6 — Hẹn giờ

Đặt `scheduledAt` theo giờ **UTC** = `GIO_GUI` (giờ Việt Nam) **trừ 7 giờ**. Gửi 07:35 ngày 09/09 giờ Việt Nam ⇒ `2026-09-09T00:35:00.000Z`.

Sau khi hẹn giờ mà cần sửa nội dung: dùng `PUT` mục 2.2 — chiến dịch **vẫn giữ nguyên trạng thái đã hẹn giờ**, không phải tạo lại.

**CỔNG KIỂM 3.6:** `GET` lại chiến dịch, `status` phải là `queued` và `scheduledAt` đổi ra giờ Việt Nam phải đúng bằng `GIO_GUI`.

### Bước 3.7 — Đếm kết quả và báo cáo

Sau khi gửi xong, `GET …?statistics=globalStats` và báo đủ sáu con số:

| Con số | Trường |
|---|---|
| Số gửi đi | `sent` |
| Số tới nơi | `delivered` |
| Bật lại cứng (địa chỉ chết) | `hardBounces` — và **tỉ lệ phần trăm** |
| Bật lại mềm | `softBounces` |
| Số lượt mở | `uniqueViews` — và tỉ lệ |
| Số huỷ đăng ký · số báo là thư rác | `unsubscriptions` · `complaints` |

**CỔNG KIỂM 3.7:** `delivered + hardBounces + softBounces` phải xấp xỉ `sent`. Lệch lớn ⇒ số liệu chưa chốt, đợi thêm.

---

## 4. LÀM SẠCH DANH SÁCH — việc đáng tiền nhất

Bật lại cứng cao làm Brevo hạ uy tín tên miền, lượt sau vào thư rác.

**Quy tắc:** trước mỗi lượt gửi, lấy toàn bộ `hardBounces` của lượt gần nhất và **loại khỏi danh sách** lượt này.

Số đo thật của Race Jungle: lượt chưa làm sạch bật lại cứng **2,36%** (907 địa chỉ). Sau khi làm sạch, lượt ngay sau đó chỉ còn **0,07%** (27 địa chỉ) — giảm **34 lần**. Bỏ bước này là mất uy tín tên miền, không phải tiết kiệm thời gian.

Danh sách mới chưa gửi bao giờ: phải kiểm thư chết bằng dịch vụ ngoài (Bouncer / ZeroBounce) và gửi làm quen theo lô nhỏ tăng dần.

---

## 5. DANH SÁCH VÀ NGƯỜI GỬI ĐANG CÓ

### 5.1 Danh sách (`listId`) — tính đến 11/09/2026

| id | Tên | Số người | Dùng cho |
|---|---|---|---|
| **5** | KM29 Nhac Het Han 20260909 (da lam sach) | 37.331 | **danh sách sạch nhất, ưu tiên dùng** |
| 3 | KM29 Quoc Khanh 2026 | 38.425 | bản gốc chưa làm sạch — chỉ dùng để đối chiếu |
| **4** | ZZ Test noi bo RJ | 3 | **danh sách thử nội bộ** |
| 2 | Your first list | 1 | rác mặc định của Brevo, không dùng |

### 5.2 Người gửi — chọn theo mục đích, không chọn bừa

| id | Địa chỉ | Dùng cho |
|---|---|---|
| 2 | `support@racejungle.com` | chăm sóc, nhắc hạn, hỏi đáp, giữ chân |
| 3 | `product@racejungle.com` | giới thiệu giải, mã giảm giá, bản tin |
| 4 | `care@racejungle.com` | chúc mừng, quà tặng, sinh nhật |
| 1 | `ceo@racejungle.com` | thư của Tổng giám đốc — **chỉ khi được yêu cầu đích danh** |

Nhắc lại: truyền `{name, email}`, không truyền `{id}`.

---

## 6. CẤP ĐỘ TINH XẢO

Cấp được **tính ra**, không được chọn theo cảm tính. Bốn câu hỏi có/không:
tiêu tiền thật trên 500.000 đồng? · **tới tay người ngoài?** · ghi vào hệ thống thật? · sửa lại được trong một giờ?

Gửi mail hàng loạt **luôn tới tay người ngoài** và **không lấy lại được** ⇒ mặc định **Cấp 3**. Người giao việc được **nâng**, **không được hạ**.

| | **Cấp 1 — Sửa được** | **Cấp 2 — Ra ngoài** | **Cấp 3 — Không lấy lại được** *(mặc định)* |
|---|---|---|---|
| Dùng cho | gửi thử nội bộ (danh sách 4) | dưới 500 người nhận | **mọi lượt gửi thật** |
| Làm sạch danh sách (mục 4) | bỏ qua | bắt buộc | bắt buộc + báo tỉ lệ bật lại lượt trước |
| Gửi thử (3.5) | không cần | 1 hộp thư | 1 hộp thư + **chờ câu duyệt** |
| Agent soi lỗi độc lập | không | không | **có** — soát tiêu đề, lời chào, đường dẫn |
| Báo cáo | số gửi | bốn con số | đủ sáu con số + so với mốc mục 9 |
| Khi nghi ngờ | cứ làm | hỏi rồi làm | **DỪNG**, không gửi |

---

## 7. NGHIỆM THU

### 7.1 Máy tự chấm — bảy câu, phải đúng tất cả

1. Đủ tám đầu vào bắt buộc?
2. Mọi cổng kiểm 3.1–3.7 đều qua?
3. Tiêu đề khớp **từng ký tự** với câu người giao việc gõ, ở cả ba chỗ?
4. Người giao việc đã **nhận mail thử** và đã **nói câu duyệt**?
5. `sender.name` đọc lại từ Brevo là `Race Jungle`, không phải `[DEFAULT_FROM_NAME]`?
6. Danh sách đã loại hết địa chỉ bật lại cứng của lượt trước?
7. Ba tệp đầu ra đủ, đúng tên, không ghi đè?

Một câu sai ⇒ sửa rồi chấm lại. Câu 4 sai ⇒ **đã gửi khi chưa được phép**, phải báo lên ngay.

### 7.2 Hỏi người giao việc — gửi nguyên văn

> **Phiếu nghiệm thu — lượt gửi mail `<TenDot>`**
> Chấm 1 đến 5, kèm lý do nếu dưới 4:
> 1. **Mail thử có đúng ý anh không?** Tiêu đề, câu chữ, ngày tháng?
> 2. **Lời chào có ra đủ họ tên không?**
> 3. **Đúng người nhận không?** Có nhóm nào không nên nhận mà vẫn nhận?
> 4. **Báo cáo kết quả có đủ và dễ hiểu không?**
> 5. **Giờ gửi có đúng không?**

**Ngưỡng:** câu nào dưới 4 ⇒ sửa phần đó và ghi vào nhật ký phiên bản. Câu 1 hoặc 3 dưới 4 ⇒ **dừng ngay**, huỷ lịch gửi nếu chưa tới giờ.

---

## 8. LỖI ĐÃ MẮC

| # | Lỗi | Dấu hiệu | Cách tránh |
|---|---|---|---|
| 1 | Truyền trường `tag` khi tạo chiến dịch | `405 — not allowed to avail tag option` | bỏ hẳn trường này, bước 3.4 |
| 2 | Truyền người gửi bằng `id` | mail hiện tên `[DEFAULT_FROM_NAME]` | truyền `{name, email}`, cổng kiểm 3.4 |
| 3 | Nạp danh bạ chỉ có `FIRSTNAME` | lời chào cụt "Dear Đức" | nạp đủ `FIRSTNAME` + `LASTNAME`, bước 3.2 |
| 4 | Đổi tiêu đề mà chỉ đổi một chỗ | tiêu đề trong mail khác tiêu đề hộp thư | cổng kiểm 3.1 |
| 5 | Tưởng chiến dịch đã hẹn giờ thì không sửa được | tạo lại chiến dịch mới, mất lịch | `PUT` vẫn chạy, bước 3.6 |
| 6 | Gọi thẳng `api.brevo.com` bằng `curl` từ máy chủ đám mây | lỗi kết nối | chuyển sang máy thật hoặc MCP, mục 2.1 |
| 7 | Gửi khi chưa có câu duyệt | — | cổng kiểm 3.5 |
| 8 | Gửi lại vào danh sách chưa loại địa chỉ chết | bật lại cứng 2,36% | mục 4 |
| 9 | Thấy tỉ lệ mở 0,6% rồi kết luận "nội dung dở" | — | mục 9 |

---

## 9. MỐC THỰC ĐO

| | Lượt 1 — danh sách chưa làm sạch | Lượt 2 — 09/09/2026, sau khi làm sạch |
|---|---|---|
| Gửi đi | 38.425 | **37.394** |
| Tới nơi | — | **36.588** |
| Bật lại cứng | 907 — **2,36%** | 27 — **0,07%** |
| Tỉ lệ mở | **0,6%** | **12,98%** |

🔴 Con số **0,6%** của lượt 1 **không tin được** — theo dõi lượt mở khi đó hỏng, không phải nội dung kém. Quy tắc: **tỉ lệ mở dưới 2% thì kiểm lại việc đo trước, đừng đổ tại nội dung.**

Mốc để so: bật lại cứng **dưới 0,5%**, tỉ lệ mở **trên 10%**. Lượt nào lệch nhiều so với mốc này thì phải giải thích được vì sao.

---

## 10. NHẬT KÝ PHIÊN BẢN

- **v1.0 — 11/09/2026.** Viết lại toàn bộ theo chuẩn skill v1.0 (bảy mục, tự đủ, có cổng kiểm từng bước, có cấp tinh xảo tính ra được, có hai lớp nghiệm thu). Thêm: bốn bẫy Brevo đã mắc thật (trường `tag`, `[DEFAULT_FROM_NAME]`, thiếu `LASTNAME`, `PUT` trên chiến dịch đã hẹn giờ), bảng danh sách và người gửi thật, mốc thực đo hai lượt KM29, mục làm sạch danh sách.
- v1 — 28/07/2026. Bản đầu, mô tả hai chế độ.