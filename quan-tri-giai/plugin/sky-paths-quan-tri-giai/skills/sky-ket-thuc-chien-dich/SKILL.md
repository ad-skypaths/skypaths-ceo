---
name: sky-ket-thuc-chien-dich
description: "Đóng một chiến dịch khuyến mại Race Jungle sau ngày kết thúc: rà 8 vùng tồn dư (mã giảm giá, quảng cáo, tác vụ hẹn giờ, tài sản công khai, khoá, giá web, máy trả lời tự động, task bị tạm tắt) và dựng báo cáo tổng kết bốn nhóm số. Gọi khi nghe \"đóng chiến dịch\", \"tổng kết chiến dịch\", \"chiến dịch hết hạn rồi kiểm lại\"."
---

# sky-ket-thuc-chien-dich — phiên bản 1.0

---

## 0. HỢP ĐỒNG CỦA SKILL

**LÀM:** rà soát tồn dư sau chiến dịch + dựng báo cáo tổng kết.
**KHÔNG LÀM:** không tắt, không xoá, không huỷ, không sửa bất cứ thứ gì. Mọi hành động ghi là việc của phiên sau, sau khi người giao việc duyệt từng mục.

### ĐẦU VÀO BẮT BUỘC — thiếu thì DỪNG và hỏi, tuyệt đối không đoán

| # | Tham số | Ví dụ | Dùng ở bước |
|---|---|---|---|
| 1 | `TEN_CHIEN_DICH` | `KM29` | 1–8 |
| 2 | `NGAY_BAT_DAU` (giờ Việt Nam) | `2026-08-31` | 1, 2, 7 |
| 3 | `NGAY_KET_THUC` (giờ Việt Nam) | `2026-09-09` | 1, 2, 7 |
| 4 | `DANH_SACH_GIAI` (mã + UUID) | `UTCB2026 = 2bdd3df0-bb53-4318-aa90-55f886612630` | 7 |
| 5 | `TIEN_TO_MA` | `KM29`, `RJOA31`, `VIPRJ32`, `…29`, `…32` | 1 |
| 6 | `CAP_TINH_XAO` | `1` \| `2` \| `3` (mặc định `2`) | toàn bộ |

Lấy UUID giải: `GET /api/v1/races?page=1&limit=50` (xem mục 2.1).

### ĐẦU RA CAM KẾT

Một tệp duy nhất, ghi tại:
```
/Users/dangduc/Documents/Claude/Projects/Race Jungle/RJ Marketing/RJ M - <TEN_CHIEN_DICH>/<TEN_CHIEN_DICH>_TongKet_<YYYYMMDD>_v1.md
```
Không ghi đè bản cũ; trùng tên thì tăng `v2`, `v3`… và chuyển bản cũ vào `Old <TEN_CHIEN_DICH> TongKet/`.

Bố cục tệp, đúng thứ tự này:
1. **Việc cần tác động ngay** — mỗi dòng có mức độ: 🔴 mất tiền hoặc mất giá · 🟡 rác vận hành · 🟢 đã sạch
2. **Số liệu tổng kết** — bốn nhóm ở mục 3.7
3. **Bài học rút ra**
4. **Phụ lục** — lệnh đã chạy và dữ liệu thô

### ĐỐI TƯỢNG DÙNG

Agent độc lập, hoặc orchestrator giao việc. Skill này **tự đủ**: không được dựa vào bất cứ ngữ cảnh nào của task đang mở. Mọi đường dẫn, lệnh, mã nguồn cần dùng đều nằm trong chính tệp này.

---

## 1. NGUYÊN LIỆU — nguồn, cách lấy, cách kiểm đúng

| Nguyên liệu | Nguồn chính xác | Cách lấy | Cách kiểm đúng | Thiếu thì |
|---|---|---|---|---|
| Khoá quản trị Race Jungle | `{{SKY_SEC_DIR}}/rj_admin_crm_secret.json` | đọc JSON `{email, password}` | đăng nhập trả `token` | dừng, báo thiếu khoá |
| Token Meta | `{{SKY_SEC_DIR}}/meta_system_user_token_RJA_20260901.txt` | `grep -o 'EAA[A-Za-z0-9]*' <file> \| head -1` | gọi `/me` trả 200 | bỏ qua mục 3.2, ghi rõ "chưa kiểm được" |
| Khoá Resend | `{{SKY_SEC_DIR}}/.resend_key` (dự phòng: `.../RJ Marketing/RJ Birthday Mail/.resend_key`) | `cat \| tr -d '\n\r '` | `GET https://api.resend.com/domains` trả 200 và có `skypaths.vn` | bỏ qua phần email |
| Danh mục tác vụ hẹn giờ | công cụ `list_triggers` | gọi trực tiếp | có trường `id` bắt đầu `trig_` | dừng mục 3.3 |
| Đường dẫn tài sản công khai | `https://chat.racejungle.com/<tien-to-chien-dich>/` | `curl -o /dev/null -w "%{http_code}"` | 200 = còn, 404 = đã gỡ | hỏi người giao việc đường dẫn |

⚠️ Khoá chỉ được đọc, KHÔNG in ra màn hình, KHÔNG ghi vào báo cáo, KHÔNG ghi vào bộ nhớ.

---

## 2. CÔNG CỤ — chạy ở đâu, lệnh gì, bẫy gì

### 2.1 API quản trị Race Jungle — máy Mac hoặc máy ảo đám mây

Từ 07/12/2026 máy ảo đám mây đã gọi được `admin.racejungle.com` (trước đó bị chặn, phải dùng `Desktop_Commander__start_process`). Trên máy Mac vẫn chạy qua Desktop Commander như cũ. Khoá: ưu tiên dùng `get_race_data.py` của skill `sky-lay-du-lieu-he-quan-tri` (tự lấy khoá qua `sky_khoa.py`: biến môi trường → Keychain → tệp Sky's SEC); khung dưới đây chỉ đọc tệp Sky's SEC.

Mỗi lệnh **không quá 45 giây**, nếu lâu hơn thì chạy nền rồi đọc tệp kết quả:
```bash
nohup python3 /tmp/<ten>.py > /tmp/<ten>.txt 2>&1 &
sleep 45; cat /tmp/<ten>.txt
```

Khung đăng nhập dùng chung cho mọi script trong skill này:
```python
import json, urllib.request, os
B = "https://admin.racejungle.com/api/v1"
c = json.load(open(os.path.join(os.path.expanduser(os.environ.get("SKY_SEC_DIR", "~/Documents/Sky Paths/[DẠY AI]/Sky's SEC")), "rj_admin_crm_secret.json")))
r = urllib.request.Request(B+"/auth/email/login",
        data=json.dumps({"email": c["email"], "password": c["password"]}).encode(),
        headers={"Content-Type": "application/json"})
tok = json.load(urllib.request.urlopen(r))["token"]
def g(p):
    return json.load(urllib.request.urlopen(
        urllib.request.Request(B+p, headers={"Authorization": "Bearer "+tok}), timeout=90))
```

### 2.2 Graph API của Meta — chỉ gọi được từ thẻ Chrome

Cả hai môi trường dòng lệnh đều bị chặn ra `graph.facebook.com`. Đường DUY NHẤT:
1. `tabs_context_mcp{createIfEmpty:true}` → `navigate` tới `https://business.facebook.com/`
2. `javascript_tool` chạy `fetch` với phần đầu yêu cầu `Authorization: Bearer <token>` — **không đưa token vào đường dẫn**
3. Xong việc **bắt buộc** `tabs_close_mcp`

Hai tài khoản quảng cáo, phải kiểm **cả hai**:
- `act_688640940739097` — múi giờ `Asia/Singapore` (UTC+8)
- `act_10208454580342768` — múi giờ `Asia/Ho_Chi_Minh` (UTC+7)

### 2.3 Resend — gọi được từ công cụ MCP trong phiên
- Chiến dịch gửi theo danh sách: `list-broadcasts` rồi `get-broadcast` từng chiến dịch. Chiến dịch nào có trạng thái `scheduled` sau ngày kết thúc thì **huỷ** (`cancel-broadcast`) hoặc hỏi người giao việc.
- Thư gửi từng người: `list-emails` lọc theo thẻ (`tags`) của chiến dịch. Thư hẹn giờ chưa đi thì huỷ bằng `cancel-email`.
- Số liệu: trạng thái từng thư (`delivered`, `bounced`, `complained`, `opened`, `clicked`) và `get-email-metrics`. Chỉ có số mở và số nhấp khi tên miền đã bật theo dõi mở và nhấp; tính đến 05/12/2026 tên miền skypaths.vn **chưa bật**, nên ghi "chưa đo" chứ không ghi 0.
- Từ 05/12/2026 công ty đã bỏ Brevo. Nếu tài khoản Brevo còn mở thì kiểm thêm một lần, nhưng không gửi thêm gì qua Brevo.

---

## 3. CÁC BƯỚC LÀM

Tám bước rà soát (3.1–3.6) và một bước gom số (3.7). Làm đúng thứ tự. Mỗi bước có **CHUẨN TINH XẢO** (đo được) và **CỔNG KIỂM** (không qua thì quay lại, không đi tiếp).

---

### Bước 3.1 — Mã giảm giá *(vùng nguy hiểm nhất)*

**Mục tiêu:** biết chính xác mã nào còn áp được sau ngày kết thúc.

**Việc làm:**
```python
page, rows = 1, []
while True:
    d = g(f"/agencies/discounts?page={page}&limit=100"); rows += d.get("data", [])
    if not d.get("hasNextPage"): break
    page += 1
```
Với mỗi mã đọc: `code`, `value`, `discountType`, `endsAt`, `timesUsed`, `usageLimit`, `status`, `raceIds`.
Chia ba rổ: **(a)** còn hiệu lực hôm nay · **(b)** quá `endsAt` nhưng `status = active` · **(c)** đã tắt hẳn.

🔴 **BẪY ĐÃ MẮC (09/2026):** mã quá hạn theo ngày **vẫn giữ `status: "active"`**. Giá trị `status` KHÔNG nói lên mã còn dùng được hay không. Nơi áp mã thật là **Haravan**, không phải máy chủ này. Rổ (b) phải được đề nghị kiểm tay trên Haravan.

**CHUẨN TINH XẢO:** mọi mã khớp `TIEN_TO_MA` đều xuất hiện đúng một lần trong đúng một rổ; có tổng số mã từng rổ; có `timesUsed` từng mã.

**CỔNG KIỂM 3.1:** `số mã rổ a + b + c == tổng mã tải về`. Sai ⇒ chạy lại phân trang, không đi tiếp.

---

### Bước 3.2 — Quảng cáo Meta

**Mục tiêu:** khẳng định không còn đồng nào chảy ra ngoài chiến dịch.

**Việc làm** — với **từng** tài khoản trong hai tài khoản ở mục 2.2:
```js
/act_<id>/campaigns?fields=name,status,effective_status,stop_time&effective_status=['ACTIVE']
/act_<id>/insights?fields=spend,impressions&time_range={'since':'<hom nay>','until':'<hom nay>'}
/act_<id>/insights?level=campaign&fields=campaign_name,spend,impressions,reach,inline_link_clicks,ctr,cpc&time_range={'since':'<NGAY_BAT_DAU>','until':'<NGAY_KET_THUC>'}
```

⚠️ **Múi giờ:** tài khoản `…9097` chạy UTC+8, ngân sách ngày đặt lại lúc **23:00 giờ Việt Nam**. Chi tiêu của giờ cuối rơi sang "ngày hôm sau" theo lịch tài khoản. **Thấy có chi tiêu vào ngày sau ngày kết thúc là BÌNH THƯỜNG** — đừng báo động. Chỉ `effective_status` mới nói chiến dịch còn chạy hay không.

⚠️ Nguy hiểm nhất là chiến dịch ACTIVE mà **không có `stop_time`** — chạy vô hạn. Lọc riêng nhóm này và liệt kê từng cái.

⚠️ Lấy **mã số đầy đủ** từ danh sách trả về. Ghép mã số từ 8 chữ số cuối là sai, Graph API báo lỗi 100/33.

**CHUẨN TINH XẢO:** có đủ ba con số cho mỗi tài khoản (số chiến dịch ACTIVE · chi tiêu hôm nay · chi tiêu cả đợt tách theo chiến dịch), và có cột đồng-mỗi-nhấp.

**CỔNG KIỂM 3.2:** tổng chi từng chiến dịch = chi cả tài khoản, lệch dưới 1%. Sai ⇒ kiểm lại khoảng ngày. **Thẻ Chrome phải đóng trước khi sang bước 3.3.**

---

### Bước 3.3 — Tác vụ hẹn giờ

**Mục tiêu:** không để task của chiến dịch sống lại, và không bỏ quên task thường ngày đã bị tạm tắt.

**Việc làm:** gọi `list_triggers`. Kết quả thường quá dài cho một lượt đọc → cắt lấy đúng sáu trường: `id`, `name`, `enabled`, `cron_expression`, `next_run_at`, `last_run.status`.

Phân hai loại:
- **Task của chiến dịch** (tên chứa `TEN_CHIEN_DICH`) → đề nghị **XOÁ**, không phải chỉ tắt.
- **Task thường ngày đang `enabled = false`** → liệt kê kèm **số ngày đã lỡ** = hôm nay trừ `next_run_at`.

🔴 **BẪY ĐÃ MẮC:** biểu thức cron dạng `0 1 7 9 *` KHÔNG phải chạy một lần — nó là **8 giờ sáng ngày 7 tháng 9 HẰNG NĂM**. Task tắt nhưng không xoá sẽ tự chạy lại vào năm sau và làm việc sai bối cảnh.

**CHUẨN TINH XẢO:** mỗi dòng đủ sáu trường; mỗi task của chiến dịch có khuyến nghị rõ "xoá" hoặc "giữ"; task đang tắt có số ngày đã lỡ.

**CỔNG KIỂM 3.3:** không còn task nào mang tên chiến dịch mà chưa có khuyến nghị.

---

### Bước 3.4 — Tài sản công khai

**Mục tiêu:** ảnh, poster, trang đích dựng riêng cho chiến dịch không còn ai tải được.

**Việc làm:** với mọi đường dẫn công khai của chiến dịch:
```bash
curl -s -o /dev/null -w "%{http_code}" <url>
```
Kiểm **cả thư mục lẫn một tệp cụ thể bên trong** — thư mục trả 404 không có nghĩa tệp bên trong đã gỡ (nhiều máy chủ tắt liệt kê thư mục nhưng vẫn phục vụ tệp).

**CHUẨN TINH XẢO:** mỗi đường dẫn có hai phép đo (thư mục + một tệp thật) và kết luận còn/đã gỡ.

**CỔNG KIỂM 3.4:** không được kết luận "đã gỡ" khi chỉ đo thư mục.

---

### Bước 3.5 — Khoá và token

**Mục tiêu:** liệt kê khoá cần xoay lại.

**Việc làm:** liệt kê mọi khoá đã dùng trong chiến dịch, kèm **nơi bị phơi nhiễm**: cửa sổ trò chuyện · mã nguồn đã đẩy lên kho · tệp nhật ký · không lộ. Chỉ ghi **tên khoá và nơi lộ**, tuyệt đối không ghi giá trị.

**CHUẨN TINH XẢO:** mỗi khoá có cột "nơi lộ" và cột "cần xoay: có/không".

**CỔNG KIỂM 3.5:** tìm chuỗi `EAA`, `xkeysib`, `re_` trong báo cáo — phải không có kết quả nào.

---

### Bước 3.6 — Giá web và máy trả lời tự động

**Mục tiêu:** khách mới không còn thấy thông điệp khuyến mại đã hết.

**Việc làm:** mở trang bán của từng giải, tìm tên mã và câu chữ khuyến mại còn sót. Hỏi máy trả lời tự động **một câu thật** kiểu "giờ đăng ký có ưu đãi gì không" và đọc câu trả lời.

**CHUẨN TINH XẢO:** có trích nguyên văn câu trả lời của máy trả lời tự động trong báo cáo.

**CỔNG KIỂM 3.6:** không được kết luận "máy trả lời tự động đã sạch" nếu chưa hỏi thật một câu.

---

### Bước 3.7 — Gom số liệu tổng kết

Bốn nhóm, đủ cả bốn:

| Nhóm | Nguồn | Chỉ số bắt buộc |
|---|---|---|
| **Chi phí** | số liệu thống kê Meta · số tin nhắn × đơn giá · gói email | chi từng kênh + tổng |
| **Tiếp cận** | số liệu thống kê (lượt tiếp cận, nhấp đường dẫn) · số liệu Resend (mục 2.3) · tệp tiến độ tin nhắn | số người chạm tới từng kênh |
| **Chuyển đổi** | `/orders` và `/registrations` lọc `createdAt` trong khoảng chiến dịch | số đơn · số người · số đã thanh toán |
| **Hiệu quả mã** | `timesUsed` từng mã (lấy ở bước 3.1) | mã nào ăn, mã nào chết |

Lọc đúng khoảng thời gian — `createdAt` lưu theo giờ UTC, giờ Việt Nam là UTC+7:
```python
moc = "2026-08-30T17:00:00"   # = 00:00 ngay 31/08 gio Viet Nam
sel = [o for o in don if (o.get("createdAt") or "")[:19] >= moc and o.get("raceId") in DANH_SACH_GIAI]
```

🔴 **BẪY LỚN NHẤT — không được gọi tổng `totalAmount` là doanh thu.** Máy chủ Race Jungle **ghi giá NIÊM YẾT**, không ghi số tiền thực trả:
- Đơn qua web đã thanh toán: ghi **đúng 100% giá web**, `discountCode` và `discountAmount` **luôn rỗng**, vì mã được áp bên Haravan.
- Đơn qua đại lý: ghi **giá đại lý**, cũng không phải số nhóm thực chuyển.
- Đơn `PENDING` qua web: `totalAmount = 0` — cộng vào là ra số sai.

⇒ Phải ghi rõ "giá niêm yết", và nói thẳng rằng muốn con số thật phải đối chiếu Haravan hoặc sao kê ngân hàng.

**CHUẨN TINH XẢO:** đủ bốn nhóm; mọi số tiền có nhãn "giá niêm yết" hoặc "tiền thực"; có cột đồng-mỗi-nhấp và chi phí-mỗi-người-đăng-ký.

**CỔNG KIỂM 3.7:** `số đơn đã thanh toán + chờ + hết hạn + huỷ == tổng đơn`. Sai ⇒ tính lại.

---

## 4. CẤP ĐỘ TINH XẢO

Người giao việc chọn cấp. Không nói gì thì làm **Cấp 2**.

| | **Cấp 1 — Nhanh** | **Cấp 2 — Chuẩn** *(mặc định)* | **Cấp 3 — Tinh xảo** |
|---|---|---|---|
| Phạm vi | bước 3.1 + 3.2 | đủ 3.1 → 3.7 | đủ 3.1 → 3.7 |
| Mã giảm giá | đếm theo rổ | liệt kê từng mã + số lượt dùng | thêm kiểm tay trên Haravan một mã đại diện |
| Quảng cáo | tổng chi | tách theo chiến dịch | thêm so sánh đồng-mỗi-nhấp giữa các bộ và nhận định bộ nào đáng giữ |
| Số liệu | không | đủ bốn nhóm | thêm quy đổi chi phí trên mỗi lượt dùng mã và trên mỗi người đăng ký |
| Soi lỗi | không | agent độc lập soi bảng số | agent độc lập soi bảng số **và** soi lại kết luận |
| Thời gian | ~10 phút | ~30 phút | ~60 phút |

---

## 5. NGHIỆM THU — hai lớp, không được bỏ lớp nào

### 5.1 Máy tự chấm — tám câu, phải đúng **tất cả**

1. Đủ sáu đầu vào bắt buộc, không cái nào do tôi tự đoán?
2. Mọi cổng kiểm 3.1–3.7 đều qua?
3. Đã kiểm **cả hai** tài khoản quảng cáo?
4. Báo cáo không chứa chuỗi `EAA`, `xkeysib`, `re_`?
5. Mọi số tiền đều có nhãn "giá niêm yết" hoặc "tiền thực"?
6. Mỗi việc tồn dư đều có mức độ 🔴/🟡/🟢?
7. Thẻ Chrome đã đóng hết?
8. Tệp đặt đúng đường dẫn, đúng tên, không ghi đè bản cũ?

Một câu sai ⇒ sửa rồi chấm lại từ đầu. Không được giao bài.

### 5.2 Hỏi người giao việc — gửi nguyên văn phiếu này

> **Phiếu nghiệm thu — đóng chiến dịch `<TEN_CHIEN_DICH>`**
> Chấm từ 1 đến 5, kèm lý do nếu dưới 4:
> 1. **Đủ vùng rà không?** Có vùng nào đáng lo mà tôi bỏ sót?
> 2. **Số liệu có tin được không?** Có con số nào anh thấy sai hoặc vô lý?
> 3. **Mức độ khẩn xếp đúng không?** Có cái nào tôi báo 🔴 mà thực ra không đáng, hoặc ngược lại?
> 4. **Bài học có dùng được không?**
> 5. **Cấp tinh xảo đã đúng nhu cầu chưa?** Cần sâu hơn hay gọn hơn?

**Ngưỡng:** bất cứ câu nào **dưới 4** ⇒ sửa đúng phần đó rồi trình lại, không coi là xong. Câu 2 **dưới 4** ⇒ làm lại **toàn bộ** bước 3.7.

Nếu người giao việc là một agent orchestrator: gửi phiếu dưới dạng JSON `{"cau_1": n, …, "cau_5": n, "ly_do": "…"}` và xử lý theo cùng ngưỡng.

---

## 6. LỖI ĐÃ MẮC — đừng lặp lại

| # | Lỗi | Dấu hiệu | Cách tránh |
|---|---|---|---|
| 1 | Kết luận mã đã tắt chỉ vì quá `endsAt` | mã vẫn `status: active` | bước 3.1, phải đề nghị kiểm Haravan |
| 2 | Báo động "quảng cáo còn tiêu tiền" oan | chi tiêu ngày sau ngày kết thúc | múi giờ UTC+8, xem 3.2 |
| 3 | Gọi tổng `totalAmount` là doanh thu | số cao bất thường | xem 3.7 |
| 4 | Cộng cả đơn `PENDING` | đơn web `PENDING` = 0 đồng | lọc `status == PAID` |
| 5 | Chỉ kiểm một tài khoản quảng cáo | bỏ sót chiến dịch đẩy bài | 3.2, kiểm cả hai |
| 6 | Ghép mã số chiến dịch từ 8 chữ số cuối | Graph API lỗi 100/33 | lấy mã số đầy đủ từ danh sách |
| 7 | Để thẻ Chrome mở | thẻ thừa trong Chrome của người dùng | đóng ngay sau 3.2 |
| 8 | Chạy lệnh dài quá 45 giây | "Device did not respond within 60s" | `nohup … &` rồi đọc tệp |
| 9 | Tự tắt, tự xoá khi thấy rác | — | skill này chỉ báo cáo, xem mục 0 |

---

## 7. NHẬT KÝ PHIÊN BẢN

**v1.0 — 10/09/2026.** Bản đầu tiên, đúc từ đợt đóng chiến dịch KM29 (31/08 → 09/09/2026). Chín lỗi ở mục 6 đều là lỗi thật đã mắc trong đợt đó.