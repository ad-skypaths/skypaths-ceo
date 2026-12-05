---
name: send-oa-zns
description: "GỬI TIN ZNS hàng loạt từ Zalo Official Account Race Jungle qua Zalo Open API. Quy trình 7 bước tự đủ: đọc tham số và thân template, kiểm chất lượng dữ liệu, dựng file gửi, gửi thử, chạy lô có ghi tiến độ, đếm từng mã lỗi, nghiệm thu. Dùng khi cần \"gửi ZNS\", \"gửi Zalo OA cho khách\", \"nhắc thanh toán qua Zalo\", \"gửi Zalo sinh nhật\". GỬI = GHI + TÍNH PHÍ, mặc định không gửi."
---

# send-oa-zns — v1.0

---

## 0. HỢP ĐỒNG CỦA SKILL

**LÀM:** gửi tin ZNS tới một danh sách số điện thoại, bằng một template đã có.
**KHÔNG LÀM:** không viết nội dung, không tạo template, không tự chọn danh sách người nhận, không tự quyết định gửi.

🔴 **GỬI ZNS LÀ TIÊU TIỀN THẬT.** Một lượt 17.211 tin tốn 13.768.800 đồng. Skill này **mặc định KHÔNG GỬI**. Chỉ gửi khi có đủ hai điều: người giao việc **đã xem tin mẫu thật** và **đã duyệt tổng chi phí dự kiến bằng con số**.

### ĐẦU VÀO BẮT BUỘC — thiếu thì DỪNG và hỏi

| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `TEMPLATE_ID` | `632880` |
| 2 | `FILE_NGUOI_NHAN` — đường dẫn tuyệt đối tới file CSV | `…/Email & ZNS/KM29_ZNS_DS_…csv` |
| 3 | `GIA_TRI_THAM_SO` — giá trị cố định cho mọi người | `nhan_dip = "Quốc khánh"` |
| 4 | `SO_TEST` — số quản trị để gửi thử | `{{SKY_SEC:SDT_TGD}}` |
| 5 | `CAP_TINH_XAO` | `1` \| `2` \| `3` (mặc định `2`) |

### ĐẦU RA CAM KẾT

Ba file, cùng thư mục với `FILE_NGUOI_NHAN`:
- `<TenDot>_Gui_<YYYYMMDD>_v<N>.csv` — bản gửi cuối, đủ mọi cột tham số
- `<TenDot>_TienDo_<YYYYMMDD>_v1.csv` — `phone,error,message`, ghi từng dòng
- `<TenDot>_Log_<YYYYMMDD>_v1.txt`

Không ghi đè; bản cũ chuyển vào `Old <TenDot>/`.

### ĐỐI TƯỢNG DÙNG

Agent độc lập hoặc orchestrator. Skill **tự đủ** — mã nguồn công cụ nằm ngay trong mục 2.3, không phải đi tìm file của task khác.

---

## 1. NGUYÊN LIỆU

| Nguyên liệu | Nguồn chính xác | Cách kiểm đúng | Thiếu thì |
|---|---|---|---|
| Secret Official Account | `{{SKY_SEC_DIR}}/zalo_oa_secret.json` — có `token_server`, `token_secret` | `GET <token_server>/token?key=<token_secret>` trả `access_token` | dừng, báo thiếu |
| Danh sách người nhận | `FILE_NGUOI_NHAN` do người giao việc chỉ định | cột `phone` 10 chữ số bắt đầu `0` | dừng, **không tự chọn danh sách** |
| Bộ tham số template | `GET /template/info/v2?template_id=` | có `listParams` | dừng |
| Thân template | `previewUrl` trong kết quả trên | bóc chữ, thấy `<ten_tham_so>` | dừng |

---

## 2. CÔNG CỤ

### 2.1 Chạy ở đâu
MÁY THẬT qua `Desktop_Commander__start_process`. Mỗi lệnh dưới 45 giây; lâu hơn thì `nohup … &` rồi đọc file.

### 2.2 Ba endpoint
```
GET  https://business.openapi.zalo.me/template/info/v2?template_id=<id>   (header access_token)
GET  https://business.openapi.zalo.me/message/quota                        (header access_token)
POST https://business.openapi.zalo.me/message/template                     (header access_token)
     body {phone, template_id, template_data, tracking_id}
```

### 2.3 CÔNG CỤ GỬI LÔ — chép nguyên văn, chỉ sửa 4 hằng số đầu

🔴 **KHÔNG dùng `zalo_zns.py` cho lô trên 200 tin.** Nó đã làm hỏng một lượt 18.400 tin vì hai lỗi: gặp `-124` thì tự làm mới bằng `refresh_token` cũ → chết với `-14014` sau khoảng một giờ; và chỉ ghi báo cáo khi chạy xong → chết giữa chừng là mất sạch dấu vết.

```python
# -*- coding: utf-8 -*-
import csv, json, os, time, urllib.request, urllib.parse

TEMPLATE_ID = "632880"                                  # <-- sua
LIST        = "<TenDot>_Gui_<YYYYMMDD>_v1.csv"          # <-- sua
PROG        = "<TenDot>_TienDo_<YYYYMMDD>_v1.csv"       # <-- sua
P           = ["customer_name","voucher_code","start_date","muc_giam",
               "end_date","nhan_dip","neo_gia","dien_thoai","san_pham"]  # <-- sua theo listParams

sec = json.load(open(os.path.join(os.path.expanduser(os.environ.get("SKY_SEC_DIR", "~/Documents/Sky's SEC")), "zalo_oa_secret.json")))
_t = {"tok": None, "exp": 0}
def token(force=False):
    if force or not _t["tok"] or time.time() > _t["exp"]:
        u = sec["token_server"].rstrip("/") + "/token?key=" + urllib.parse.quote(sec.get("token_secret",""))
        _t["tok"] = json.load(urllib.request.urlopen(u, timeout=30))["access_token"]
        _t["exp"] = time.time() + 2400          # lay lai token moi 40 phut
    return _t["tok"]

def send(row, retry=True):
    p = {"phone": "84" + row["phone"][1:], "template_id": TEMPLATE_ID,
         "tracking_id": "rj-zns", "template_data": {k: row[k] for k in P}}
    r = urllib.request.Request("https://business.openapi.zalo.me/message/template",
            data=json.dumps(p, ensure_ascii=False).encode(),
            headers={"Content-Type": "application/json", "access_token": token()})
    try:
        j = json.load(urllib.request.urlopen(r, timeout=45))
    except Exception as e:
        return {"error": "EXC", "message": str(e)[:120]}
    if j.get("error") == -124 and retry:        # token het han -> lay lai tu SERVER
        token(force=True); return send(row, retry=False)
    return j

done = set()
if os.path.exists(PROG):
    for x in csv.DictReader(open(PROG, encoding="utf-8")): done.add(x["phone"])
rows = list(csv.DictReader(open(LIST, encoding="utf-8-sig")))
new  = not os.path.exists(PROG)
f = open(PROG, "a", newline="", encoding="utf-8"); w = csv.writer(f)
if new: w.writerow(["phone", "error", "message"])
n = 0
for row in rows:
    if row["phone"] in done: continue
    j = send(row); n += 1
    w.writerow([row["phone"], j.get("error"), str(j.get("message"))[:80]])
    if n % 50 == 0: f.flush()
f.flush(); f.close()
print("XONG. Da xu ly them", n, "dong.")
```

Chạy nền: `nohup python3 gui_zns.py > <TenDot>_Log_<ngay>_v1.txt 2>&1 &`

💡 **Chạy lại cả danh sách sau sự cố là AN TOÀN VỀ TIỀN.** Người đã nhận trong ngày bị chặn bằng `-1472` và không bị tính phí — đã kiểm chứng bằng lệnh gửi thật. Không cần đoán đã gửi tới dòng nào.

---

## 3. CÁC BƯỚC LÀM

### Bước 3.1 — Đọc tham số thật của template

`GET /template/info/v2?template_id=<TEMPLATE_ID>` → ghi lại từng tham sả: **tên · kiểu · `maxLength` · bắt buộc**. Ghi thêm `templateTag`, `price_sdt`, `status`.

**CHUẨN TINH XẢO:** có bảng đủ mọi tham số, không thiếu cái nào.
**CỔNG KIỂM 3.1:** số cột tham số trong file gửi = số tham số `require: true`. Thiếu ⇒ không đi tiếp.

---

### Bước 3.2 — Đọc THÂN template *(bước hay bị bỏ, gây lỗi nặng)*

Tải `previewUrl`, bóc thẻ HTML, đọc chữ cố định quanh từng tham số:
```bash
curl -s -L "<previewUrl>" | python3 -c "
import sys,re,html
t=sys.stdin.read()
t=re.sub(r'<script.*?</script>','',t,flags=re.S)
t=re.sub(r'<style.*?</style>','',t,flags=re.S)
print(re.sub(r'\\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))[:2500])"
```

🔴 **BẪY ĐÃ MẮC:** template ghi `Mức giảm <muc_giam> %` — dấu `%` đã có sẵn. Điền `"29%"` vào tham số sẽ thành `29% %`, và vì `muc_giam` kiểu `NUMBER` nên Zalo từ chối thẳng: `-1124 muc_giam has invalid format`.

**Luật:** tham số `NUMBER` **chỉ nhận con số trần**. Dấu phần trăm, đơn vị tiền, dấu phân cách đều thuộc chữ cố định của template. `DATE` truyền `dd/mm/yyyy`.

**CHUẨN TINH XẢO:** viết ra câu hoàn chỉnh sau khi ghép, đọc lại xem có cấn không.
**CỔNG KIỂM 3.2:** câu ghép không có ký tự lặp (`% %`, `đồng đồng`) và không có khoảng trắng đôi.

---

### Bước 3.3 — Kiểm chất lượng dữ liệu người nhận

Đếm và in ra bốn con số: tên rỗng · tên dài hơn `maxLength` · số điện thoại sai định dạng (khác 10 chữ số hoặc không bắt đầu `0`) · số trùng.

**CHUẨN TINH XẢO:** cả bốn con số đều bằng 0, hoặc được báo lên và người giao việc đã quyết.
**CỔNG KIỂM 3.3:** không dựng file gửi khi còn số sai định dạng hoặc số trùng.

---

### Bước 3.4 — Dựng file gửi và báo chi phí

Dựng `<TenDot>_Gui_<ngay>_v<N>.csv` đủ mọi cột. Tính và **báo lên bằng con số**:
```
Tổng chi phí dự kiến = số dòng × price_sdt
```
So với `remainingQuota` trong ngày (`GET /message/quota`).

**CHUẨN TINH XẢO:** có tổng chi phí bằng đồng, có số hạn mức còn lại, có in ra `template_data` của dòng đầu tiên dưới dạng JSON.
**CỔNG KIỂM 3.4:** người giao việc **đã duyệt con số chi phí**. Chưa duyệt ⇒ dừng hẳn.

---

### Bước 3.5 — Gửi một tin thật vào `SO_TEST`

Gửi đúng **một** tin. `error == 0` là đạt. Báo cho người giao việc: tin đã gửi, `msg_id`, và những chỗ bản thử sẽ khác bản thật.

💡 Mẫu ở trạng thái `PENDING_REVIEW` **vẫn gửi được vào số quản trị** — không phải chờ Zalo duyệt mới xem được tin thật. Số khách thường thì báo `-127`.

💡 Tin lỗi không bị tính phí ⇒ gửi 1 tin tới `SO_TEST`, `error == 0` cũng chính là cách kiểm ví còn tiền miễn phí.

**CỔNG KIỂM 3.5:** người giao việc **xác nhận đã xem và đồng ý**. Chưa xác nhận ⇒ không chạy lô.

---

### Bước 3.6 — Chạy lô

Chạy công cụ ở mục 2.3, chạy nền. Theo dõi **hai** chỉ số: số dòng trong file tiến độ, và `remainingQuota`. Tốc độ thực đo khoảng **80 tin mỗi phút**; lệch xa mức này là dấu hiệu có vấn đề.

🔴 `remainingQuota` **đứng yên** trong khi file tiến độ vẫn dài ra ⇒ nghi ví hết tiền ⇒ xem có `-137` không, có thì **dừng ngay và báo**.

**CHUẨN TINH XẢO:** báo tiến độ ít nhất mỗi 60 phút, mỗi lần có: số dòng đã xử lý · phân bổ mã lỗi · hạn mức còn lại · giờ dự kiến xong.
**CỔNG KIỂM 3.6:** `số dòng file tiến độ == số dòng file gửi`. Thiếu ⇒ chạy lại công cụ (nó tự bỏ qua số đã xử lý).

---

### Bước 3.7 — Đếm từng mã lỗi và báo cáo

```bash
tail -n +2 <TenDot>_TienDo_*.csv | cut -d, -f2 | sort | uniq -c | sort -rn
```

| Mã | Nghĩa | Phí | Xử lý |
|---|---|---|---|
| `0` | gửi thành công | có | — |
| `-1472` | đã nhận một tin khuyến mại trong ngày | **không** | bình thường, không gửi lại |
| `-118` | số không dùng Zalo | không | bình thường (thực đo 6,3%), ⛔ **đừng gộp với lỗi ví** |
| `-108` | số không hợp lệ | không | phần lớn là đầu số 11 chữ số trước 2018 — gom để đề xuất làm sạch dữ liệu |
| `-110` | Zalo máy khách quá cũ | không | gửi lại vẫn hỏng, bỏ |
| `-141` | người dùng tắt nhận tin qua số điện thoại | không | gửi lại vẫn hỏng, bỏ |
| `-1124` | sai định dạng tham số | không | về bước 3.2 |
| `-124` | token hết hạn | không | công cụ tự xử |
| `-127` | template chưa duyệt | không | chỉ gửi được số quản trị |
| `-136` / `-137` | ví Zalo Business chưa liên kết hoặc hết tiền | — | 🚨 dừng lô, báo ngay |
| `EXC` | lỗi mạng tạm thời | không | gửi lại được ngay |

Gửi lại nhóm `EXC`; **không** gửi lại `-110`, `-141`, `-118`, `-108`.

**CHUẨN TINH XẢO:** báo cáo có từng mã riêng, tỉ lệ tới nơi, và chi phí thực = số mã `0` × `price_sdt`.
**CỔNG KIỂM 3.7:** `tổng mọi mã == số dòng file gửi`.

---

## 4. HẠN MỨC — đọc cho đúng

`GET /message/quota` trả hai cặp số **khác hẳn nhau**:

| Trường | Nghĩa | Dùng để |
|---|---|---|
| `dailyQuota` / `remainingQuota` | hạn mức gửi **TÍNH PHÍ** trong ngày (Race Jungle: 20.000) | **đây là con số quyết định** và là cách theo dõi tiến độ |
| `monthlyPromotionQuota` / `remainingMonthlyPromotionQuota` | số tin khuyến mại **MIỄN PHÍ** kèm gói Official Account (khoảng 120) | không dùng để quyết định gì |

🔴 **BẪY ĐÃ MẮC:** thấy `remainingMonthlyPromotionQuota = 122` rồi kết luận "không gửi được 18.400 tin" — **SAI hoàn toàn**. Đó là hạn mức tin **miễn phí**, không phải trần của tin trả phí.

---

## 5. THƯ VIỆN TEMPLATE

Quản trị: `account.zalo.solutions/BAUGYR66R77BZYRE/tool/zns/manage/template`. Mẫu đang duyệt không sửa được → nhân bản. Zalo duyệt 2–3 ngày.

| ID | Mục đích | Tham số | Nhãn | Giá |
|---|---|---|---|---|
| **632880** | Voucher dịp đặc biệt | `customer_name`(30) · `voucher_code`(30) · `start_date` · `muc_giam`(NUMBER) · `end_date` · `nhan_dip`(30) · `neo_gia`(30) · `dien_thoai`(15) · `san_pham`(200) | PROMOTION | 800đ |
| **614136** | Chúc mừng sinh nhật | `customer_name`(30) · `customer_tel`(15) · `start_date` · `discount_percent`(NUMBER) · `voucher_code`(30) · `expire_date` · `list_race`(200) · `loyalty_level`(30) | CUSTOMER_CARE | 800đ |
| 576915 | Nhắc trạng thái thanh toán | đóng gói trong `payment_reminder.py` | TRANSACTION | 400đ |
| 615441 | Thông báo nội bộ đại lý | — | CUSTOMER_CARE | 400đ |
| 574693 | Voucher bản cũ, thiếu tên sản phẩm | — | PROMOTION | ⛔ không dùng |
| 614101 | sinh nhật bản cũ | — | — | ⛔ bị từ chối |

`list_race` của 614136 phải đồng bộ với `BIRTHDAY_RACE_CODES` trong `make_discount.py` — đổi thì đổi **cả hai**.

---

## 6. CẤP ĐỘ TINH XẢO

| | **Cấp 1 — Nhanh** | **Cấp 2 — Chuẩn** *(mặc định)* | **Cấp 3 — Tinh xảo** |
|---|---|---|---|
| Dùng cho | dưới 200 tin | mọi lô lớn | lô trên 10.000 tin hoặc trên 5 triệu đồng |
| Đọc thân template (3.2) | bỏ qua được | bắt buộc | bắt buộc + viết ra câu ghép hoàn chỉnh |
| Kiểm dữ liệu (3.3) | đếm số sai | đủ bốn con số | thêm mẫu 10 dòng để người giao việc soát mắt |
| Gửi thử (3.5) | 1 số | 1 số + chờ xác nhận | 2 số khác nhau + chờ xác nhận |
| Báo tiến độ | khi xong | mỗi 60 phút | mỗi 30 phút |
| Báo cáo cuối | số thành công | đủ bảng mã lỗi + chi phí thực | thêm so sánh với mốc 93,5% và đề xuất làm sạch dữ liệu |

---

## 7. NGHIỆM THU

### 7.1 Máy tự chấm — bảy câu, phải đúng tất cả

1. Đủ năm đầu vào bắt buộc?
2. Mọi cổng kiểm 3.1–3.7 đều qua?
3. Người giao việc đã duyệt **con số chi phí** trước khi chạy lô?
4. Người giao việc đã **xác nhận tin mẫu**?
5. `tổng mọi mã lỗi == số dòng file gửi`?
6. Chi phí thực tính từ số mã `0`, không tính từ tổng số dòng?
7. Ba file đầu ra đủ, đúng tên, không ghi đè?

Một câu sai ⇒ sửa rồi chấm lại. Câu 3 hoặc 4 sai ⇒ **đã gửi khi chưa được phép**, phải báo lên ngay.

### 7.2 Hỏi người giao việc — gửi nguyên văn

> **Phiếu nghiệm thu — lượt gửi ZNS `<TenDot>`**
> Chấm 1 đến 5, kèm lý do nếu dưới 4:
> 1. **Tin mẫu có đúng ý anh không?** Câu chữ, số liệu, ngày tháng?
> 2. **Đúng người nhận không?** Có nhóm nào không nên nhận mà vẫn nhận?
> 3. **Chi phí có đúng dự tính không?**
> 4. **Báo cáo lỗi có đủ và dễ hiểu không?**
> 5. **Tiến độ báo có đúng nhịp không?** Dày quá hay thưa quá?

**Ngưỡng:** câu nào dưới 4 ⇒ sửa phần đó và ghi vào nhật ký phiên bản. Câu 1 hoặc 2 dưới 4 ⇒ **dừng ngay**, không gửi tiếp dù lô đang chạy.

---

## 8. LỖI ĐÃ MẮC

| # | Lỗi | Dấu hiệu | Cách tránh |
|---|---|---|---|
| 1 | Điền `"29%"` vào tham số `NUMBER` | `-1124` | bước 3.2 |
| 2 | Nhầm hạn mức khuyến mại miễn phí là trần tin trả phí | kết luận "chỉ gửi được 122 tin" | mục 4 |
| 3 | Dùng `zalo_zns.py` cho lô lớn | chết với `-14014` sau ~1 giờ | dùng công cụ mục 2.3 |
| 4 | Không ghi tiến độ từng dòng | chết giữa chừng, không biết đã gửi tới ai | công cụ mục 2.3 |
| 5 | Sợ gửi trùng nên không dám chạy lại | — | `-1472` chặn miễn phí, xem 2.3 |
| 6 | Gộp `-118` vào "lỗi hệ thống" | báo động oan | `-118` là bình thường |
| 7 | Tính chi phí bằng tổng số dòng | chi phí cao hơn thực tế | chỉ đếm mã `0` |
| 8 | Chạy lệnh dài quá 45 giây | "Device did not respond within 60s" | `nohup … &` |
| 9 | Gửi khi chưa được duyệt chi phí | — | cổng kiểm 3.4 và 3.5 |

---

## 9. MỐC THỰC ĐO

Lượt KM29, 08/09/2026, template 632880: 18.400 số → **17.211 tin tới nơi (93,5%)** · `-118` 1.152 (6,3%) · `-108` 31 · `-110` 5 · `-141` 1 · chi phí **13.768.800 đồng** · tốc độ 80 tin/phút.
Lượt sau lệch nhiều so với mốc này thì phải giải thích được vì sao.

---

## 10. NHẬT KÝ PHIÊN BẢN

**v1.0 — 10/09/2026.** Viết lại toàn bộ theo khổ chuẩn có cổng kiểm và nghiệm thu. Thay ba bản ghi chú rời trước đó. Chín lỗi ở mục 8 đều là lỗi thật đã mắc trong đợt KM29.