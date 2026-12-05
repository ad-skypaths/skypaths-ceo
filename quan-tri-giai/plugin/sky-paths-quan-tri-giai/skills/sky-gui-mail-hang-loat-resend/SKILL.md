---
name: sky-gui-mail-hang-loat-resend
description: "Kênh thư hàng loạt DUY NHẤT của công ty, gửi qua Resend từ tên miền skypaths.vn: bản tin, marketing, nhắc hạn khuyến mại, chăm sóc khách, thư sinh nhật, tin về đích. Hai chế độ: chiến dịch (một nội dung cho cả danh sách) và cá nhân hoá (mỗi người một nội dung). Quy trình 7 bước có cổng kiểm. GỬI = KHÔNG LẤY LẠI ĐƯỢC, mặc định chỉ chạy thử. Nội dung do người giao việc cung cấp, không tự viết."
---

# sky-gui-mail-hang-loat-resend — phiên bản 2.1

---

## 0. HỢP ĐỒNG CỦA SKILL

**LÀM:** gửi thư cho một danh sách người nhận qua Resend, theo hai chế độ: chiến dịch (một nội dung cho cả danh sách) hoặc cá nhân hoá (mỗi người một nội dung, ví dụ mã giảm giá riêng, quà sinh nhật).
**KHÔNG LÀM:** không viết nội dung, không tự chọn danh sách người nhận, không tự quyết định giờ gửi, không tự đổi tiêu đề.

Từ 05/12/2026 công ty **bỏ hẳn Brevo**. Mọi thư hàng loạt đi qua skill này. Skill Brevo cũ đã gỡ khỏi plugin; các bẫy và mốc thực đo của Brevo được chép sang mục 8 và 9 để không mất bài học.

🔴 **GỬI THƯ HÀNG LOẠT LÀ HÀNH ĐỘNG KHÔNG LẤY LẠI ĐƯỢC.** Sai một chữ trong tiêu đề là hàng chục nghìn người đọc chữ sai. Skill **mặc định KHÔNG GỬI**, chỉ chạy thử. Chỉ gửi khi có đủ hai điều: người giao việc **đã nhận thư thử vào hộp thư của chính mình** và **đã duyệt bằng câu nói rõ ràng**.

### ĐẦU VÀO BẮT BUỘC — thiếu thì DỪNG và hỏi

| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `CHE_DO` | `CHIEN_DICH` \| `CA_NHAN_HOA` — chọn theo mục 2.1 |
| 2 | `TIEU_DE` — nguyên văn, không tự sửa | `Mức giá Priority cho Ultra Cao Bằng và Cúc Phương` |
| 3 | `NOI_DUNG` — thân thư do người giao việc cung cấp | đoạn chữ hoặc tệp HTML |
| 4 | `NGUOI_GUI` — chọn theo mục 5.2 | `Sky Paths <support@skypaths.vn>` |
| 5 | `DANH_SACH` — đường dẫn tuyệt đối tới tệp CSV, hoặc mã danh sách (segment) đã có trên Resend | `…/Danh sach/KM29_lam_sach_v2.csv` |
| 6 | `GIO_GUI` — giờ Việt Nam, hoặc `NGAY` | `09/09/2026 07:35` |
| 7 | `MAIL_THU` — hộp thư của người duyệt | `{{SKY_SEC:EMAIL_CHROME_TGD}}` |
| 8 | `CAP_TINH_XAO` | `1` \| `2` \| `3` — **mặc định `3`**, xem mục 6 |

### ĐẦU RA CAM KẾT

Ba tệp, trong `~/Documents/Claude/Projects/Race Jungle/RJ Marketing/Email & ZNS/Email Blast 2026-2027/`:
- `RJ_Email_<TenDot>_<YYYYMMDD>_v<N>.html` — thân thư bản cuối
- `<TenDot>_DanhSach_<YYYYMMDD>_v<N>.csv` — danh sách đã lọc, cột `EMAIL,FIRSTNAME,LASTNAME`
- `<TenDot>_BaoCao_<YYYYMMDD>_v1.txt` — số gửi, số tới nơi, số trả về, số báo thư rác, số huỷ nhận, so với mốc mục 9

Không ghi đè; bản cũ chuyển vào `Old Email Blast 2026-2027/`.

---

## 1. NGUYÊN LIỆU

| Nguyên liệu | Nguồn chính xác | Cách kiểm đúng | Thiếu thì |
|---|---|---|---|
| Khoá Resend | `{{SKY_SEC_DIR}}/.resend_key` (dự phòng: `send-mass-mail/references/.resend_key`, rồi `RJ Marketing/RJ Birthday Mail/.resend_key`, hoặc biến môi trường `RESEND_KEY`) | `GET https://api.resend.com/domains` trả `skypaths.vn` trạng thái `verified` | dừng, báo thiếu — **tuyệt đối không tạo khoá mới** |
| Thân thư | `NOI_DUNG` do người giao việc cung cấp | có đủ lời chào, thông điệp chính, nút bấm, chân trang có dòng huỷ nhận thư | dừng, **không tự viết** |
| Danh sách người nhận | CSV hoặc segment do người giao việc chỉ định | bước 3.2 | dừng, **không tự chọn danh sách** |
| Sổ huỷ nhận thư | `~/Documents/Claude/Projects/Race Jungle/RJ Marketing/Email & ZNS/Danh sach chan email/SO_HUY_NHAN_THU.csv` (cột `EMAIL,NGAY,NGUON`) | tệp mở được, có cột `EMAIL` | tạo tệp trống đúng cột rồi báo người giao việc |
| Danh sách chặn của Resend | công cụ MCP `list-suppressions` (Resend tự thêm địa chỉ trả về cứng và báo thư rác) | gọi được | dừng mục 4 |
| Bộ nhận diện Race Jungle | nền `#eef1ed` · đầu thư `#12352a` · màu nhấn cam `#e2622a` · bảng rộng 600px · CSS viết thẳng trong thẻ | bước 3.3 | dùng đúng bộ này, không đổi màu |

---

## 2. CÔNG CỤ

### 2.1 Chọn chế độ — theo số người nhận và hạn mức gói

Hạn mức gói Resend của công ty, đọc ngày 05/12/2026 bằng `get-usage`:

| Hạn mức | Con số |
|---|---|
| Thư mỗi tháng | **50.000** (tính lại ngày 05 hằng tháng) |
| Thư mỗi ngày | không giới hạn |
| Người nhận lưu trong danh sách (contacts) | **1.000** |
| Số danh sách (segment) | 3 (đang dùng 1: `General`) |
| Tốc độ gọi | 10 lệnh mỗi giây |

| Trường hợp | Chế độ | Cách gửi |
|---|---|---|
| Một nội dung, **dưới 1.000 người** | `CHIEN_DICH` | Resend Broadcast: nạp người nhận vào một segment, tạo broadcast, Resend tự chèn đường dẫn huỷ nhận và tự loại người đã huỷ |
| Một nội dung, **từ 1.000 người trở lên** | `CA_NHAN_HOA` (gửi từng thư cùng nội dung) | công cụ gửi lô mục 2.3, phải tự lọc sổ huỷ nhận và tự chèn dòng huỷ nhận (bước 3.3) |
| Mỗi người một nội dung | `CA_NHAN_HOA` | công cụ gửi lô mục 2.3 |

🔴 **Trước mỗi lượt lớn:** gọi `get-usage`, lấy số thư còn lại trong tháng. Số người nhận lớn hơn số còn lại ⇒ **DỪNG**, báo người giao việc (chia lượt sang tháng sau hoặc nâng gói). Một lượt 37.394 thư ăn **75%** hạn mức tháng.

🔴 Danh sách trên 1.000 người mà muốn dùng chế độ Broadcast thì phải nâng gói "Marketing" của Resend. Việc này tốn tiền, chủ giải quyết, skill không tự làm.

### 2.2 Chạy ở đâu

| Việc | Chạy bằng | Vì sao |
|---|---|---|
| Đọc tên miền, hạn mức, danh sách chặn, segment, broadcast; tạo segment, broadcast; **gửi thư thử** | **Resend MCP** ngay trong phiên | chạy được từ máy chủ đám mây |
| Gửi lô nhiều thư bằng công cụ mục 2.3 | **MÁY THẬT** qua Desktop Commander chạy `python3` | máy ảo Cowork và lệnh gọi từ trình duyệt bị chặn `api.resend.com`; chỉ máy thật chạy được |

Không dùng công cụ MCP `send-email` để gửi hàng loạt; công cụ này chỉ dùng cho thư thử (tối đa vài địa chỉ).

### 2.3 Công cụ gửi lô (chế độ CA_NHAN_HOA)

Script: `~/Documents/Claude/Projects/Race Jungle/RJ App/RJ AI Skill/send-mass-mail/scripts/send_mass_mail.py`

Tệp `msgs.json`:
```json
{
  "from": "Sky Paths <support@skypaths.vn>",
  "campaign": "rj-km29-20260909",
  "idempotency_prefix": "rj-km29-20260909",
  "messages": [ {"email":"a@x.com","subject":"...","html":"<...>","text":"..."} ]
}
```
Chạy:
```
python3 .../send-mass-mail/scripts/send_mass_mail.py --messages msgs.json --yes --report report.json
```
- **Bỏ `--yes` ⇒ CHẠY THỬ (mặc định):** đếm, kiểm hợp lệ, khử trùng địa chỉ, KHÔNG gửi.
- Ghi đè cấu hình: `--from`, `--campaign`, `--idempotency-prefix`, `--delay` (mặc định 0,6 giây; 37.394 thư ≈ **6 giờ 14 phút**).
- Khoá: `--key-file` hoặc các nguồn ở mục 1.
- **Chống trùng:** khoá chống trùng (Idempotency-Key) = `<prefix>-<email>` ⇒ Resend chặn gửi trùng trong 24 giờ ⇒ chết giữa chừng chạy lại an toàn **trong 24 giờ**. Quá 24 giờ thì phải lọc bỏ những địa chỉ đã có trong `report.json` trước khi chạy lại.
- Lô lớn chạy nền: `nohup python3 … > log.txt 2>&1 &` rồi đọc nhật ký định kỳ.

---

## 3. CÁC BƯỚC LÀM

### Bước 3.1 — Chốt nguyên văn tiêu đề và thông điệp

Chép `TIEU_DE` **đúng từng ký tự** như người giao việc gõ. Không viết tắt. Không tự thêm biểu tượng cảm xúc. Không tự "làm cho hấp dẫn hơn".

Đổi tiêu đề giữa chừng thì đổi ở **cả ba chỗ**: thẻ `<title>`, dòng tiêu đề lớn trong thân thư, và trường `subject` (của broadcast, hoặc của từng thư trong `msgs.json`).

**CỔNG KIỂM 3.1:** đọc ngược ba chỗ, cả ba khớp từng ký tự với câu người giao việc gõ.

### Bước 3.2 — Chuẩn bị và lọc danh sách người nhận

Dựng tệp đúng ba cột `EMAIL,FIRSTNAME,LASTNAME`:
- `FIRSTNAME` = **tên gọi** (từ cuối cùng trong họ tên).
- `LASTNAME` = **họ và đệm** = họ tên đầy đủ bỏ đi từ cuối.
- Lời chào: chế độ Broadcast viết `Dear {{{LAST_NAME|}}} {{{FIRST_NAME|đồng run}}},`; chế độ CA_NHAN_HOA thì task ghép sẵn họ tên vào từng thư.

🔴 **BẪY:** chỉ có tên gọi mà chào "Dear Đức" là cụt lủn, sai văn hoá. Phải có cả họ và đệm.

Lọc, theo đúng thứ tự:
1. Khử trùng địa chỉ (viết thường, bỏ khoảng trắng).
2. Bỏ mọi địa chỉ có trong **sổ huỷ nhận thư** (mục 1).
3. Bỏ mọi địa chỉ có trong **danh sách chặn của Resend** (`list-suppressions`, lấy hết các trang).
4. Bỏ địa chỉ trả về cứng của lượt gần nhất (mục 4).

Báo năm con số trước khi gửi: tổng dòng · số dòng thiếu họ tên · số trùng · số bị loại vì huỷ nhận · số bị loại vì danh sách chặn.

Chế độ CHIEN_DICH: nạp tệp đã lọc vào một segment mới mang tên đợt (công cụ `create-segment`, rồi `create-contact` hoặc `create-contact-import`). Khi nạp, đổi tên cột: `EMAIL` → `email`, `FIRSTNAME` → `first_name`, `LASTNAME` → `last_name` (tên trường của Resend).

**CỔNG KIỂM 3.2:** số địa chỉ sau lọc = tổng − trùng − huỷ nhận − chặn − trả về cứng (lệch không quá 5). Với segment: `list-contacts` theo segment (tối đa 100 người mỗi lần, **lấy hết các trang**) đếm ra đúng số đó (lệch không quá 5).

### Bước 3.3 — Dựng thân thư theo bộ nhận diện

Bảng ngoài rộng 100%, bảng nội dung rộng 600px, căn giữa. Nền trang `#eef1ed`. Dải đầu thư `#12352a` chữ trắng. Nút bấm là thẻ `<a>` nền `#e2622a` chữ trắng, bo góc 4px. Mọi CSS viết **thẳng trong thuộc tính `style`**, vì hộp thư không đọc `<style>` ở đầu trang. Luôn kèm bản chữ thường (`text`).

**Dòng huỷ nhận thư ở chân trang — bắt buộc với mọi thư marketing, bản tin, nhắc hạn, chăm sóc:**
- Chế độ CHIEN_DICH: chèn `{{{RESEND_UNSUBSCRIBE_URL}}}` vào một đường dẫn "Huỷ nhận thư". Resend tự xử lý.
- Chế độ CA_NHAN_HOA: chèn đường dẫn `mailto:support@skypaths.vn?subject=HUY%20NHAN%20THU` với chữ "Huỷ nhận thư". Thư khách gửi về hộp hỗ trợ được skill `sky-hop-thu-ho-tro` ghi vào sổ huỷ nhận thư.
- Thư giao dịch thuần (xác nhận đăng ký, biên nhận) không cần dòng này.

**CỔNG KIỂM 3.3:** mở tệp HTML, kiểm bốn điều: bảng nội dung đúng 600px · không có thẻ `<style>` chứa quy tắc bắt buộc · không ảnh nào trỏ tới đường dẫn trên máy (`file://` hoặc đường dẫn tương đối) · **có dòng huỷ nhận thư** (trừ thư giao dịch).

### Bước 3.4 — Chuẩn bị lượt gửi ở dạng chưa gửi

- CHIEN_DICH: `create-broadcast` với `name`, `segmentId`, `from`, `subject`, `html`, `text`, `previewText`. **Không gọi `send-broadcast`** ở bước này.
- CA_NHAN_HOA: dựng `msgs.json`, chạy công cụ mục 2.3 **không có `--yes`**.

**CỔNG KIỂM 3.4:** CHIEN_DICH: `get-broadcast` đọc lại, `from` đúng `NGUOI_GUI`, `status` là `draft`, thân thư có `RESEND_UNSUBSCRIBE_URL`. CA_NHAN_HOA: kết quả chạy thử báo đúng số thư bằng số ở cổng kiểm 3.2, không có thư lỗi.

### Bước 3.5 — Gửi thử và chờ duyệt

Gửi **đúng thư sẽ gửi** (cùng tiêu đề, cùng thân, cùng địa chỉ gửi) vào `MAIL_THU` bằng công cụ MCP `send-email`, thêm `[THU] ` ở đầu tiêu đề.

🔴 **BẪY:** các biến `{{{FIRST_NAME}}}`, `{{{LAST_NAME}}}`, `{{{EMAIL}}}`, `{{{RESEND_UNSUBSCRIBE_URL}}}` **chỉ được thay giá trị khi gửi bằng broadcast**. Gửi thư thử bằng `send-email` thì phải thay tay trước: họ tên bằng một người thật trong danh sách, đường dẫn huỷ nhận bằng `https://skypaths.vn` kèm ghi chú cho người duyệt "đường huỷ nhận chỉ chạy trong thư thật". Muốn thử đúng như thật thì gửi broadcast vào một segment thử chỉ có hộp thư người duyệt. Rồi **dừng lại và hỏi**:

> Đã gửi thư thử vào `<MAIL_THU>`. Anh kiểm giúp: tiêu đề, lời chào có ra đủ họ tên không, các đường dẫn bấm có đúng không, thư có vào hộp chính hay vào thư rác. Anh duyệt thì tôi hẹn giờ gửi.

🔴 **Không được đi tiếp khi chưa có câu duyệt.** Thư thử vào hộp thư ≠ đã được duyệt.

**CỔNG KIỂM 3.5:** trong hội thoại có câu duyệt rõ ràng của người giao việc, đặt **sau** lúc gửi thư thử.

### Bước 3.6 — Gửi hoặc hẹn giờ

- CHIEN_DICH: `send-broadcast` với giờ hẹn. Đã hẹn giờ mà cần sửa nội dung: `cancel-broadcast`, sửa bằng `update-broadcast`, gửi thư thử lại (bước 3.5), rồi `send-broadcast` hẹn đúng giờ cũ. Giờ Việt Nam = UTC + 7: gửi 07:35 ngày 09/09 giờ Việt Nam ⇒ `2026-09-09T00:35:00Z`. Gửi ngay thì bỏ giờ hẹn.
- CA_NHAN_HOA: chạy lại công cụ mục 2.3 **có `--yes`** đúng giờ hẹn (dùng lịch tác vụ hẹn giờ nếu không chạy tay).

**CỔNG KIỂM 3.6:** CHIEN_DICH: `get-broadcast` có `status` là `scheduled` (hoặc `sent`), giờ hẹn đổi ra giờ Việt Nam đúng `GIO_GUI`. CA_NHAN_HOA: nhật ký có dòng bắt đầu đúng giờ.

### Bước 3.7 — Đếm kết quả và báo cáo

Sau khi gửi xong, lấy số từ Resend (`get-email-metrics`, `list-emails` lọc theo chiến dịch, hoặc `report.json`) và báo:

| Con số | Nguồn |
|---|---|
| Số gửi đi | số thư có mã thư (id) trả về |
| Số tới nơi | trạng thái `delivered` |
| Trả về cứng (địa chỉ chết) | trạng thái `bounced`, và **tỉ lệ phần trăm** |
| Chậm tới nơi (giống "trả về mềm" của Brevo) | trạng thái `delivery_delayed` |
| Báo là thư rác | trạng thái `complained` |
| Số huỷ nhận | CHIEN_DICH: số người `unsubscribed` trong segment · CA_NHAN_HOA: số dòng mới trong sổ huỷ nhận |
| Số lượt mở, nhấp | **chỉ có khi tên miền đã bật theo dõi mở và nhấp.** Tính đến 05/12/2026 tên miền skypaths.vn **chưa bật**; ghi "chưa đo", không ghi 0 |

**CỔNG KIỂM 3.7:** tới nơi + trả về + chậm tới nơi ≈ số gửi đi. Lệch lớn ⇒ số liệu chưa chốt, đợi thêm.

---

## 4. LÀM SẠCH DANH SÁCH — việc đáng tiền nhất

Trả về cứng cao làm hộp thư lớn hạ uy tín tên miền skypaths.vn, lượt sau vào thư rác. Resend còn có thể tạm khoá tài khoản khi tỉ lệ trả về hoặc báo thư rác cao.

**Quy tắc:** trước mỗi lượt gửi, loại khỏi danh sách: mọi địa chỉ trong danh sách chặn của Resend, mọi địa chỉ trong sổ huỷ nhận thư, và mọi địa chỉ trả về cứng của lượt gần nhất.

Số đo thật khi còn dùng Brevo: lượt chưa làm sạch trả về cứng **2,36%** (907 địa chỉ); lượt ngay sau khi làm sạch chỉ còn **0,07%** (27 địa chỉ), giảm **34 lần**.

Tên miền skypaths.vn **mới dùng để gửi hàng loạt**. Lượt lớn đầu tiên phải gửi làm quen theo lô tăng dần (ví dụ 500 → 2.000 → 5.000 → phần còn lại, mỗi lô cách nhau ít nhất một ngày), và danh sách chưa gửi bao giờ phải kiểm thư chết bằng dịch vụ ngoài (Bouncer hoặc ZeroBounce) trước.

---

## 5. DANH SÁCH VÀ NGƯỜI GỬI

### 5.1 Danh sách

| Nơi | Tình trạng ngày 05/12/2026 |
|---|---|
| Resend, segment `General` | đang có, 0 người nhận |
| Danh sách cũ trên Brevo (danh sách sạch nhất 37.331 người; danh sách thử nội bộ 3 người) | **phải xuất về Google Drive, kèm danh sách chặn và huỷ đăng ký, trước khi đóng tài khoản Brevo.** Danh sách huỷ đăng ký của Brevo nạp vào sổ huỷ nhận thư (mục 1) với `NGUON` = `brevo` |

### 5.2 Người gửi

Tên miền đã xác minh trên Resend: **skypaths.vn** (gửi được, chưa bật nhận thư). Địa chỉ đuôi `@racejungle.com` **không còn dùng** cho thư hàng loạt.

| Địa chỉ | Dùng cho |
|---|---|
| `support@skypaths.vn` | địa chỉ mặc định: chăm sóc, nhắc hạn, hỏi đáp, giữ chân, sinh nhật, bản tin |
| Địa chỉ khác đuôi `@skypaths.vn` (ví dụ `product@`, `care@`, `ceo@`) | **chưa chốt.** Chỉ dùng khi chủ giải chỉ định đích danh |

**Tên hiển thị người gửi: luôn là `Sky Paths`** (anh chốt 05/12/2026), viết đầy đủ `Sky Paths <support@skypaths.vn>`, cho mọi giải và mọi loại thư gửi qua Resend. Không dùng `Race Jungle` hay `SkyPaths` (viết liền) làm tên người gửi.

---

## 6. CẤP ĐỘ TINH XẢO

Cấp được **tính ra**, không chọn theo cảm tính. Bốn câu hỏi có/không:
tiêu tiền thật trên 500.000 đồng? · **tới tay người ngoài?** · ghi vào hệ thống thật? · sửa lại được trong một giờ?

Thư hàng loạt **luôn tới tay người ngoài** và **không lấy lại được** ⇒ mặc định **Cấp 3**. Người giao việc được **nâng**, **không được hạ**.

| | **Cấp 1 — Sửa được** | **Cấp 2 — Ra ngoài** | **Cấp 3 — Không lấy lại được** *(mặc định)* |
|---|---|---|---|
| Dùng cho | gửi thử nội bộ | dưới 500 người nhận | **mọi lượt gửi thật** |
| Làm sạch danh sách (mục 4) | bỏ qua | bắt buộc | bắt buộc + báo tỉ lệ trả về lượt trước |
| Kiểm hạn mức tháng (mục 2.1) | bỏ qua | bắt buộc | bắt buộc |
| Gửi thử (3.5) | không cần | 1 hộp thư | 1 hộp thư + **chờ câu duyệt** |
| Agent soi lỗi độc lập | không | không | **có** — soát tiêu đề, lời chào, đường dẫn, dòng huỷ nhận |
| Báo cáo | số gửi | bốn con số | đủ các con số mục 3.7 + so với mốc mục 9 |
| Khi nghi ngờ | cứ làm | hỏi rồi làm | **DỪNG**, không gửi |

---

## 7. NGHIỆM THU

### 7.1 Máy tự chấm — tám câu, phải đúng tất cả

1. Đủ tám đầu vào bắt buộc?
2. Mọi cổng kiểm 3.1–3.7 đều qua?
3. Tiêu đề khớp **từng ký tự** với câu người giao việc gõ, ở cả ba chỗ?
4. Người giao việc đã **nhận thư thử** và đã **nói câu duyệt**?
5. Địa chỉ gửi là đuôi `@skypaths.vn`, đúng `NGUOI_GUI`?
6. Danh sách đã loại hết người huỷ nhận, danh sách chặn và trả về cứng lượt trước?
7. Thư marketing có dòng huỷ nhận thư?
8. Ba tệp đầu ra đủ, đúng tên, không ghi đè?

Một câu sai ⇒ sửa rồi chấm lại. Câu 4 sai ⇒ **đã gửi khi chưa được phép**, phải báo lên ngay.

### 7.2 Hỏi người giao việc — gửi nguyên văn

> **Phiếu nghiệm thu — lượt gửi thư `<TenDot>`**
> Chấm 1 đến 5, kèm lý do nếu dưới 4:
> 1. **Thư thử có đúng ý anh không?** Tiêu đề, câu chữ, ngày tháng?
> 2. **Lời chào có ra đủ họ tên không?**
> 3. **Đúng người nhận không?** Có nhóm nào không nên nhận mà vẫn nhận?
> 4. **Báo cáo kết quả có đủ và dễ hiểu không?**
> 5. **Giờ gửi có đúng không?**

**Ngưỡng:** câu nào dưới 4 ⇒ sửa phần đó và ghi vào nhật ký phiên bản. Câu 1 hoặc 3 dưới 4 ⇒ **dừng ngay**, huỷ lịch gửi nếu chưa tới giờ (`cancel-broadcast` hoặc dừng tiến trình gửi lô).

---

## 8. LỖI ĐÃ MẮC VÀ BẪY

| # | Lỗi | Dấu hiệu | Cách tránh |
|---|---|---|---|
| 1 | Gọi `api.resend.com` từ máy ảo hoặc từ trình duyệt | lỗi kết nối | chạy trên máy thật hoặc dùng MCP, mục 2.2 |
| 2 | Chỉ có tên gọi khi chào | "Dear Đức" | đủ `FIRSTNAME` + `LASTNAME`, bước 3.2 |
| 3 | Đổi tiêu đề mà chỉ đổi một chỗ | tiêu đề trong thư khác tiêu đề hộp thư | cổng kiểm 3.1 |
| 4 | Gửi khi chưa có câu duyệt | — | cổng kiểm 3.5 |
| 5 | Gửi lại vào danh sách chưa loại địa chỉ chết | trả về cứng 2,36% (Brevo, lượt 1) | mục 4 |
| 6 | Thấy tỉ lệ mở rất thấp rồi kết luận "nội dung dở" | — | mục 9 |
| 7 | Gửi từng thư mà quên dòng huỷ nhận và quên lọc sổ huỷ nhận | gửi vào người đã từ chối, bị báo thư rác | bước 3.2 và 3.3 |
| 8 | Lượt lớn vượt hạn mức tháng | Resend dừng gửi giữa chừng | kiểm `get-usage`, mục 2.1 |
| 9 | Chạy lại lô sau hơn 24 giờ mà không lọc người đã nhận | khách nhận hai thư | lọc theo `report.json`, mục 2.3 |
| 10 | (Từ thời Brevo) truyền người gửi bằng mã số thay vì địa chỉ | tên người gửi hiện `[DEFAULT_FROM_NAME]` | luôn ghi rõ `Tên <địa chỉ>` ở trường `from` |

---

## 9. MỐC THỰC ĐO

Mốc của Brevo (giữ để so, vì cùng danh sách khách):

| | Lượt 1 — danh sách chưa làm sạch | Lượt 2 — 09/09/2026, sau khi làm sạch |
|---|---|---|
| Gửi đi | 38.425 | **37.394** |
| Tới nơi | — | **36.588** |
| Trả về cứng | 907 — **2,36%** | 27 — **0,07%** |
| Tỉ lệ mở | **0,6%** | **12,98%** |

🔴 Con số **0,6%** của lượt 1 **không tin được**: khi đó việc đo lượt mở hỏng, không phải nội dung kém. Quy tắc: **tỉ lệ mở dưới 2% thì kiểm lại việc đo trước, đừng đổ tại nội dung.**

Mốc để so: trả về cứng **dưới 0,5%**, báo thư rác **dưới 0,1%**, tỉ lệ mở **trên 10%** (khi đã bật theo dõi mở). Lượt đầu tiên trên Resend ghi vào bảng này làm mốc mới.

---

## 10. NHẬT KÝ PHIÊN BẢN

- **v2.1 — 05/12/2026.** Tên người gửi chốt là `Sky Paths <support@skypaths.vn>` cho mọi thư qua Resend.
- **v2.0 — 05/12/2026.** Thành kênh thư hàng loạt duy nhất (bỏ Brevo). Chép quy trình 7 bước, cổng kiểm, cấp tinh xảo, nghiệm thu, làm sạch danh sách và mốc thực đo từ skill Brevo v1.0. Thêm: chọn chế độ theo hạn mức gói Resend (1.000 người nhận lưu, 50.000 thư mỗi tháng), lọc sổ huỷ nhận và danh sách chặn, dòng huỷ nhận bắt buộc, gửi làm quen tên miền mới, địa chỉ gửi đổi sang `support@skypaths.vn`.
- v1.1 — 28/07/2026. Tách từ skill thư sinh nhật; chỉ có công cụ gửi lô.
