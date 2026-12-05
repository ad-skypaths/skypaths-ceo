---
name: update-master-race-data
description: 'Cập nhật TỰ ĐỘNG file RJ_CRM_Data_MASTER (mỗi giải 1 tab, có Số BIB) hằng tuần: tải danh sách VĐV từng giải từ admin.racejungle.com (qua skill get-race-data, REST — không cần Chrome), so sánh với bản mới nhất, ghi thêm người MỚI đăng ký thành công, lưu phiên bản mới theo ngày, dựng bảng so sánh với lần chạy trước và gửi báo cáo Slack; có giải mới thì tạo tab mới; xoá file tải về sau khi xong. Dùng skill này khi cần "cập nhật master VĐV", "đồng bộ đăng ký mới", "update master race data", hoặc theo lịch Thứ 2 & Thứ 6 hằng tuần.'
---

# Update-master-race-data — Đồng bộ master VĐV hằng tuần

**Mục tiêu:** giữ `RJ_CRM_Data_MASTER.xlsx` luôn cập nhật số VĐV đăng ký **thành công** mới nhất, mỗi giải 1 tab (có Số BIB), theo đúng quy ước versioning; báo cáo tăng trưởng qua Slack.

**Lịch:** tự động **Thứ 2 và Thứ 6 hằng tuần** (scheduled task). Cũng chạy tay khi cần.

---

## Nguồn & vị trí (SSOT)

- **Nguồn tải VĐV:** **admin.racejungle.com** (RJ CRM — hệ quản trị VĐV DUY NHẤT từ 12/07/2026; org.5bib.com đã NGỪNG DÙNG). **Lấy data qua skill [[reference-rj-get-race-data-skill]] (`get-race-data`) — REST thuần, KHÔNG cần Chrome.** Script `get_race_data.py` tự login + refresh token (creds ở `get-race-data/references/secret.local.json` hoặc env `RJ_ADMIN_EMAIL`/`RJ_ADMIN_PASSWORD`). ⚠️ **PHẢI chạy trên MÁY HOST** (Desktop Commander/terminal) — sandbox bị proxy chặn admin (403). Chi tiết endpoint: `references/admin-api.md`.
  - Giải OPEN: `get_race_data.py --list-races` → lọc dòng `OPEN` (bỏ `code==null`). `race.code` = CODE/tab (FSP2026, CPJP2026, UTCB2026…). `OPEN` = giải đang mở (chấm xanh).
  - VĐV theo giải: `get_race_data.py --race <CODE> --status CONFIRMED --out _weekly/<CODE>.json` → JSON mảng registration (đủ field `runner*` + object `runner{}`), **chỉ CONFIRMED** (DRAFT/CANCELLED tự loại server-side).
  - Bib: chưa có trên admin (module trống) ⇒ người mới sync để **Số BIB trống**; KHÔNG ghi đè bib cũ đã có.
  - Nếu `get_race_data.py` báo `LOGIN FAIL`/refresh hỏng → Slack cảnh báo "Cần kiểm tra creds admin.racejungle.com" rồi DỪNG.
  - **Phạm vi tuần:** chỉ sync các giải **OPEN** — giải CLOSED không phát sinh đăng ký mới. Giải OPEN chưa có tab → tạo tab mới (B4).
- **File master gốc:** bản MỚI NHẤT trong `…/RJ CRM Data/RJ All Data/RJ All Data saved <YYYYMMDD>/RJ_CRM_Data_MASTER.xlsx`. Luôn đọc snapshot mới nhất theo ngày.
- **Lưu phiên bản mới:** tạo folder snapshot MỚI `RJ All Data saved <hôm nay>` (KHÔNG sửa bản cũ) — theo [[feedback-rj-all-data-snapshots]]. Copy toàn bộ file canonical của snapshot cũ sang, rồi ghi đè MASTER đã cập nhật.
- **State giữa các lần chạy:** `…/RJ All Data/_update_master_state.json` (tổng mỗi giải lần chạy trước, để dựng bảng so sánh).
- **Thư mục tải tạm:** `…/RJ CRM Data/raw_5bib_json/_weekly/` — **xoá sạch sau khi xong**.
- **Log chạy:** `…/RJ All Data/_update_master_runs.log`.

---

## Quy trình 1 lần chạy (agent thực hiện tuần tự)

### B1 — Danh sách giải OPEN (qua get-race-data, trên MÁY HOST)
Chạy trên host (Desktop Commander `start_process`), thư mục skill get-race-data:
```
python3 "/Users/dangduc/Documents/Claude/Projects/Race Jungle/RJ App/RJ AI Skill/get-race-data/scripts/get_race_data.py" --list-races
```
→ lọc các dòng có `OPEN` & `code!=null`. Danh sách CODE này = các giải cần sync tuần.
- Nếu in `LOGIN FAIL` hoặc lỗi auth → Slack cảnh báo "Cần kiểm tra creds admin.racejungle.com (get-race-data)" rồi DỪNG.

### B2 — Tải VĐV từng giải OPEN (qua get-race-data)
Với mỗi CODE giải OPEN, tải thẳng vào thư mục tải tạm `_weekly`:
```
python3 "/Users/dangduc/Documents/Claude/Projects/Race Jungle/RJ App/RJ AI Skill/get-race-data/scripts/get_race_data.py" \
  --race <CODE> --status CONFIRMED --with-order \
  --out <…>/RJ CRM Data/raw_5bib_json/_weekly/<CODE>.json
```
- **`--with-order` BẮT BUỘC** — gắn NGUỒN ĐƠN + ĐẠI LÝ + MÃ KHUYẾN MẠI vào mỗi đăng ký: `order_source`, `order_agency`, `order_discount_code` (suy từ đại lý+giải khi đơn có giảm giá), `order_discount_amount`. → MASTER thêm 4 cột **"Nguồn đơn" / "Đại lý" / "Mã khuyến mại" / "Số tiền giảm"** (tab cũ tự mở rộng header; dòng cũ để trống; dòng MỚI điền đủ). Mã KM là SUY LUẬN (đại lý mỗi giải thường 1 mã); chính xác 100% ai-nhập-mã-gì phải join Haravan.
- `get_race_data.py` tự phân trang tới hết + tự refresh token; `--status CONFIRMED` lọc sẵn (DRAFT/CANCELLED bỏ). Output = JSON mảng registration đủ field `runner*` **kèm object `runner{}`** (record cũ field top-level null → data thật trong `runner`).
- `scripts/update_master.py` hàm `load_json` map đúng schema này (đọc `runner*` + fallback `runner{}` + `order_*`); Số BIB chưa có trên admin → để trống.
- Không cần Chrome, không cần đăng nhập tay. Chạy tuần tự từng CODE (mỗi lệnh 1 file), hoặc 1 lệnh `--open-all --status CONFIRMED --out _weekly/_openall.json` rồi tách theo `_code` — **cách khuyến nghị: mỗi CODE 1 file** để B3 đọc theo tên tab.

### B3 — Cập nhật CẢ master và data-all
Chạy `scripts/update_master.py` với **cả 4 đường dẫn** master + all:
```
python3 update_master.py --weekly <_weekly> \
  --master <MASTER snapshot mới nhất> --out <MASTER snapshot hôm nay> \
  --allin  <ALL snapshot mới nhất>    --allout <ALL snapshot hôm nay> \
  --state <RJ All Data/_update_master_state.json> --report <report.json tạm>
```
- **MASTER** (mỗi giải 1 tab, lượt đăng ký):
- Nạp MASTER snapshot mới nhất. Với mỗi tab giải: dựng **tập khoá đã có** = union của `CCCD`, `(namekey+ngày sinh)`, `Số BIB` (khoá nào có thì dùng).
- Nạp JSON tải về của giải đó → chuẩn hoá record (họ/tên tách theo quy tắc RJ, SĐT/CCCD giữ dạng text, cự ly chuẩn hoá) → **loại trừ** (email @racejungle/@5bib, người & SĐT trong danh sách loại — xem `references/exclusions.md`).
- **Người MỚI** = record không trùng bất kỳ khoá đã có ⇒ append vào cuối tab, đánh lại STT.
- Đếm: `prev_total`, `added`, `new_total` cho từng giải. KHÔNG sửa/xoá dòng cũ; chỉ THÊM.
- **DATA-ALL** (1 dòng/người, gộp trùng toàn hệ) — chạy cùng lệnh (`--allin/--allout`): với mỗi registration, khớp identity (CCCD / namekey+dob / email+namekey / phone+namekey) vào ALL. **Khớp** → điền ô cột-giải (cự ly) nếu trống + điền field cá nhân trống. **Chưa khớp** → thêm dòng người mới. Giải chưa có cột trong ALL → **thêm cột giải mới**. Báo cáo `report["all"]`: `appended_people`, `filled_cells`, `new_cols`, `total_people`.
- MASTER = full lịch sử **44 tab** (25 giải 5bib/admin + 19 giải cũ backfill từ ALL 2018–2021).
- **RJ MARKETING MIX** (file email marketing) — thêm `--mixout <mix snapshot mới> --subcsv <đường dẫn subscribed_..._export.csv của 5bib>`: union email khách RJ từ **data-ALL đã cập nhật** (CRM-RJ) + **5bib subscribed export phần RJ** (opt-in). **GIỮ alias `user+xyz@` + Ngày sinh** (cho tool chúc mừng sinh nhật). Cột: Email/Họ tên/Ngày sinh/Giới tính/SĐT/Nguồn(CRM-RJ|5bib-RJ)/Giải(RJ)/**loyalty_level**/Số race (tổng)/Số race (2 năm gần). Chỉ khử email trùng y hệt (khi gộp: điền dob/gender/phone thiếu + giữ loyalty từ bản CRM). subcsv nằm ở `RJ CRM Data/RJ DATA (2025-09)/5bib export all data/` (file tĩnh, không đổi). Báo cáo `report["mix"]`: total/with_dob/alias_kept/by_source/**loyalty** (phân bố cấp).
  - **`loyalty_level` (cấp độ thân thiết, để CSKH/ưu đãi):** giá trị ô = chuỗi **"Cấp 1".."Cấp 5"**. Tính từ số RACE đã tham gia trong ALL (mua bib = tham gia). `recent` = số race trong **2 năm gần nhất** (năm ≥ nay−1, dynamic theo `date.today()`; vd 2026 → 2025+2026); `total` = tổng race mọi thời. **L5**: ≥3 recent · **L4**: ≥2 recent · **L3**: ≥2 total & ≥1 recent · **L2**: đúng 1 race (recent) · **L1**: còn lại — **MẶC ĐỊNH cấp 1 cho MỌI người**, kể cả 5bib chưa map được race / không rõ lịch sử (không để trống). Gộp trùng giữ bản có nhiều race hơn. Hàm `loyalty_level()`/`race_year()` trong update_master.py.

### B4 — (nếu có) Giải mới → tab mới
Giải trong download mà chưa có tab ⇒ tạo tab mới đúng schema 25 cột (như các tab hiện có), đổ toàn bộ VĐV kept vào, thêm vào bảng báo cáo với `prev_total=0`.

### B5 — Lưu phiên bản mới
- Tạo folder `…/RJ All Data/RJ All Data saved <YYYYMMDD hôm nay>/`.
- Copy canonical phụ (Danh_Muc_Giai, Top100, Top_3nam, Knowledge) từ snapshot cũ sang **giữ nguyên**. Script ghi **MASTER, ALL và RJ_Marketing_Mix đã cập nhật** vào folder mới (`--out`/`--allout`/`--mixout` trỏ vào folder mới; `--master`/`--allin` trỏ snapshot cũ; `--subcsv` trỏ file subscribed 5bib tĩnh).
- Ghi `_update_master_state.json` = tổng mỗi giải lần này (để lần sau so sánh).

### B6 — Báo cáo Slack (ĐỊNH DẠNG KIỂU BẢNG KPI CỦA HOÀ)
Đếm **chỉ CONFIRMED**. Dữ liệu lấy từ `report.json` (`byDistance`, `kpi`, `pct`, `pctTotal`, `race_day`, `added`, `now`).

**MỖI giải OPEN = 1 bảng riêng, dạng monospace (code block ``` để Slack canh cột)**, y layout bảng KPI của Hoà — cột: **Cự ly | Chỉ tiêu (KPI) | Đăng ký | Đạt%**, có dòng tiêu đề CODE + Race day, và dòng **TỔNG CỘNG**. Ví dụ:
```
🏔️ UTCB2026        Cập nhật: 13/07/2026
Race day: 27–29/11/2026
Cự ly    Chỉ tiêu   Đăng ký   Đạt%
10KM        380        70     18.4%
25KM        650       128     19.7%
42KM        350       110     31.4%
70KM        250        53     21.2%
100KM       220        56     25.5%
160KM       150        19     12.7%
────────────────────────────────
TỔNG       2000       436     21.8%    (+X tuần này)
```
Quy tắc render:
- Canh cột phải cho số; TỔNG = tổng CONFIRMED của giải; `(+X tuần này)` = `added` (bỏ nếu 0).
- Cự ly nào chưa có KPI (`kpi=null`) → cột Chỉ tiêu để trống, Đạt% để "—".
- Gửi lần lượt: mỗi giải OPEN một message/bảng (FSP2026, UTCB2026, CPJP2026…), header ghi tên giải + "Cập nhật: <ngày>" + Race day.
- **Số đăng ký = CONFIRMED trong hệ thống** (KHÔNG cộng bib ký quỹ theo lô như báo cáo tay Hoà — nếu cần thì thêm dòng ghi chú "gồm N bib ký quỹ" bên dưới, KHÔNG cộng vào số).
- Cuối cùng 1 dòng tóm tắt MIX: "RJ Marketing Mix: <total> email (<with_dob> có ngày sinh) — loyalty L5/L4/L3/L2/L1: <phân bố>". Và tên snapshot mới.

Gửi **DM Slack cho CEO** (`references/slack-target.md`). Slack chưa kết nối → lưu `.md` (giữ nguyên các bảng monospace) trong snapshot + ghi log.

### B7 — Dọn dẹp
Xoá sạch `raw_5bib_json/_weekly/`. Ghi 1 dòng vào `_update_master_runs.log` (thời gian, tổng, +thêm, snapshot).

---

## Nguyên tắc bất biến
- **CHỈ THÊM, không sửa/ghi đè** dòng VĐV cũ. Không đổi tab cũ ngoài việc append + đánh lại STT.
- **Không bịa dữ liệu**; giữ SĐT/CCCD/BIB dạng text (số 0 đầu).
- Versioning: mỗi lần chạy = 1 snapshot mới theo ngày; không đụng snapshot cũ.
- Chỉ tính VĐV trạng thái đăng ký **thành công** (ACTIVE/SENT).
- Tôn trọng exclusions chuẩn của CRM.

## Tài liệu tham chiếu
- `scripts/update_master.py` — diff/append/version/report (chạy trong sandbox).
- `references/race-map.md` — bảng id 5bib → mã giải.
- `references/exclusions.md` — email/tên/SĐT loại trừ.
- `references/slack-target.md` — đích gửi báo cáo.
- Liên quan: [[project-rj-crm]], [[reference-rj-5bib-organizer]], [[feedback-rj-all-data-snapshots]], [[reference-rj-admin-crm]].
