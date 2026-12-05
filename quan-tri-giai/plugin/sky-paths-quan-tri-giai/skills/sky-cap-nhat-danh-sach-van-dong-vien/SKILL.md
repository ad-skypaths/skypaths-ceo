---
name: sky-cap-nhat-danh-sach-van-dong-vien
description: 'Cập nhật TỰ ĐỘNG tệp RJ_CRM_Data_MASTER (mỗi giải 1 trang tính, có Số BIB) hằng tuần: tải danh sách vận động viên từng giải từ admin.racejungle.com (qua skill sky-lay-du-lieu-he-quan-tri, gọi API trực tiếp — không cần Chrome), so sánh với bản mới nhất, ghi thêm người MỚI đăng ký thành công, lưu phiên bản mới theo ngày, dựng bảng so sánh với lần chạy trước và gửi báo cáo Slack; có giải mới thì tạo trang tính mới; xoá tệp tải về sau khi xong. Dùng skill này khi cần "cập nhật master VĐV", "đồng bộ đăng ký mới", "update master race data", hoặc theo lịch Thứ 2 & Thứ 6 hằng tuần.'
---

# Update-master-race-data — Đồng bộ tệp master vận động viên hằng tuần

**Mục tiêu:** giữ `RJ_CRM_Data_MASTER.xlsx` luôn cập nhật số vận động viên đăng ký **thành công** mới nhất, mỗi giải 1 trang tính (có Số BIB), theo đúng quy ước lưu phiên bản; báo cáo tăng trưởng qua Slack.

**Lịch:** tự động **Thứ 2 và Thứ 6 hằng tuần** (tác vụ hẹn giờ). Cũng chạy tay khi cần.

---

## Nguồn & vị trí (nguồn dữ liệu duy nhất)

- **Nguồn tải vận động viên:** **admin.racejungle.com** (RJ CRM — hệ quản trị vận động viên DUY NHẤT từ 12/07/2026; org.5bib.com đã NGỪNG DÙNG). **Lấy dữ liệu qua skill [[reference-rj-get-race-data-skill]] (`sky-lay-du-lieu-he-quan-tri`) — gọi API trực tiếp, KHÔNG cần Chrome.** Script `get_race_data.py` tự đăng nhập + làm mới token (thông tin đăng nhập ở `get-race-data/references/secret.local.json` hoặc biến môi trường `RJ_ADMIN_EMAIL`/`RJ_ADMIN_PASSWORD`). ⚠️ **PHẢI chạy trên MÁY CHÍNH** (máy thật của người dùng, qua Desktop Commander/cửa sổ lệnh) — môi trường cách ly bị máy chủ trung gian chặn trang quản trị (403). Chi tiết đường dẫn API: `references/admin-api.md`.
  - Giải OPEN: `get_race_data.py --list-races` → lọc dòng `OPEN` (bỏ `code==null`). `race.code` = CODE/tên trang tính (FSP2026, CPJP2026, UTCB2026…). `OPEN` = giải đang mở (chấm xanh).
  - Vận động viên theo giải: `get_race_data.py --race <CODE> --status CONFIRMED --out _weekly/<CODE>.json` → JSON mảng bản đăng ký (đủ trường `runner*` + đối tượng `runner{}`), **chỉ CONFIRMED** (DRAFT/CANCELLED tự loại ở phía máy chủ).
  - Bib: chưa có trên trang quản trị (mô-đun trống) ⇒ người mới đồng bộ để **Số BIB trống**; KHÔNG ghi đè bib cũ đã có.
  - Nếu `get_race_data.py` báo `LOGIN FAIL`/làm mới token hỏng → gửi Slack cảnh báo "Cần kiểm tra thông tin đăng nhập admin.racejungle.com" rồi DỪNG.
  - **Phạm vi tuần:** chỉ đồng bộ các giải **OPEN** — giải CLOSED không phát sinh đăng ký mới. Giải OPEN chưa có trang tính → tạo trang tính mới (B4).
- **Tệp master gốc:** bản MỚI NHẤT trong `…/RJ CRM Data/RJ All Data/RJ All Data saved <YYYYMMDD>/RJ_CRM_Data_MASTER.xlsx`. Luôn đọc bản lưu theo ngày mới nhất.
- **Lưu phiên bản mới:** tạo thư mục lưu theo ngày MỚI `RJ All Data saved <hôm nay>` (KHÔNG sửa bản cũ) — theo [[feedback-rj-all-data-snapshots]]. Chép toàn bộ tệp chuẩn của bản lưu cũ sang, rồi ghi đè MASTER đã cập nhật.
- **Trạng thái giữa các lần chạy:** `…/RJ All Data/_update_master_state.json` (tổng mỗi giải lần chạy trước, để dựng bảng so sánh).
- **Thư mục tải tạm:** `…/RJ CRM Data/raw_5bib_json/_weekly/` — **xoá sạch sau khi xong**.
- **Nhật ký chạy:** `…/RJ All Data/_update_master_runs.log`.

---

## Quy trình 1 lần chạy (agent thực hiện tuần tự)

### B1 — Danh sách giải OPEN (qua sky-lay-du-lieu-he-quan-tri, trên MÁY CHÍNH)
Chạy trên máy chính (Desktop Commander `start_process`), thư mục skill sky-lay-du-lieu-he-quan-tri:
```
python3 "/Users/dangduc/Documents/Claude/Projects/Race Jungle/RJ App/RJ AI Skill/get-race-data/scripts/get_race_data.py" --list-races
```
→ lọc các dòng có `OPEN` & `code!=null`. Danh sách CODE này = các giải cần đồng bộ trong tuần.
- Nếu in `LOGIN FAIL` hoặc lỗi xác thực → gửi Slack cảnh báo "Cần kiểm tra thông tin đăng nhập admin.racejungle.com (sky-lay-du-lieu-he-quan-tri)" rồi DỪNG.

### B2 — Tải vận động viên từng giải OPEN (qua sky-lay-du-lieu-he-quan-tri)
Với mỗi CODE giải OPEN, tải thẳng vào thư mục tải tạm `_weekly`:
```
python3 "/Users/dangduc/Documents/Claude/Projects/Race Jungle/RJ App/RJ AI Skill/get-race-data/scripts/get_race_data.py" \
  --race <CODE> --status CONFIRMED --with-order \
  --out <…>/RJ CRM Data/raw_5bib_json/_weekly/<CODE>.json
```
- **`--with-order` BẮT BUỘC** — gắn NGUỒN ĐƠN + ĐẠI LÝ + MÃ KHUYẾN MẠI vào mỗi đăng ký: `order_source`, `order_agency`, `order_discount_code` (suy từ đại lý+giải khi đơn có giảm giá), `order_discount_amount`. → MASTER thêm 4 cột **"Nguồn đơn" / "Đại lý" / "Mã khuyến mại" / "Số tiền giảm"** (trang tính cũ tự mở rộng dòng tiêu đề; dòng cũ để trống; dòng MỚI điền đủ). Mã khuyến mại là SUY LUẬN (đại lý mỗi giải thường 1 mã); muốn chính xác 100% ai nhập mã gì thì phải ghép với dữ liệu Haravan.
- `get_race_data.py` tự lật trang tới hết + tự làm mới token; `--status CONFIRMED` lọc sẵn (bỏ DRAFT/CANCELLED). Đầu ra = JSON mảng bản đăng ký đủ trường `runner*` **kèm đối tượng `runner{}`** (bản ghi cũ có trường cấp ngoài cùng là null → dữ liệu thật nằm trong `runner`).
- Hàm `load_json` trong `scripts/update_master.py` khớp đúng cấu trúc dữ liệu này (đọc `runner*` + đường dự phòng `runner{}` + `order_*`); Số BIB chưa có trên trang quản trị → để trống.
- Không cần Chrome, không cần đăng nhập tay. Chạy tuần tự từng CODE (mỗi lệnh 1 tệp), hoặc 1 lệnh `--open-all --status CONFIRMED --out _weekly/_openall.json` rồi tách theo `_code` — **cách khuyến nghị: mỗi CODE 1 tệp** để B3 đọc theo tên trang tính.

### B3 — Cập nhật CẢ master và data-all
Chạy `scripts/update_master.py` với **cả 4 đường dẫn** master + all:
```
python3 update_master.py --weekly <_weekly> \
  --master <MASTER snapshot mới nhất> --out <MASTER snapshot hôm nay> \
  --allin  <ALL snapshot mới nhất>    --allout <ALL snapshot hôm nay> \
  --state <RJ All Data/_update_master_state.json> --report <report.json tạm>
```
- **MASTER** (mỗi giải 1 trang tính, theo lượt đăng ký):
- Nạp MASTER bản lưu mới nhất. Với mỗi trang tính của giải: dựng **tập khoá đã có** = hợp của `CCCD`, `(namekey+ngày sinh)`, `Số BIB` (khoá nào có thì dùng).
- Nạp JSON tải về của giải đó → chuẩn hoá bản ghi (họ/tên tách theo quy tắc RJ, số điện thoại/căn cước giữ dạng chữ, cự ly chuẩn hoá) → **loại trừ** (email @racejungle/@5bib, người & số điện thoại trong danh sách loại — xem `references/exclusions.md`).
- **Người MỚI** = bản ghi không trùng bất kỳ khoá đã có ⇒ thêm vào cuối trang tính, đánh lại STT.
- Đếm: `prev_total`, `added`, `new_total` cho từng giải. KHÔNG sửa/xoá dòng cũ; chỉ THÊM.
- **DATA-ALL** (1 dòng/người, gộp trùng toàn hệ) — chạy cùng lệnh (`--allin/--allout`): với mỗi bản đăng ký, khớp danh tính (căn cước / namekey+ngày sinh / email+namekey / số điện thoại+namekey) vào ALL. **Khớp** → điền ô cột giải (cự ly) nếu trống + điền trường cá nhân còn trống. **Chưa khớp** → thêm dòng người mới. Giải chưa có cột trong ALL → **thêm cột giải mới**. Báo cáo `report["all"]`: `appended_people`, `filled_cells`, `new_cols`, `total_people`.
- MASTER = đầy đủ lịch sử **44 trang tính** (25 giải 5bib/trang quản trị + 19 giải cũ bổ sung ngược từ ALL 2018–2021).
- **RJ MARKETING MIX** (tệp email tiếp thị) — thêm `--mixout <mix snapshot mới> --subcsv <đường dẫn subscribed_..._export.csv của 5bib>`: gộp email khách RJ từ **data-ALL đã cập nhật** (CRM-RJ) + **tệp xuất người đăng ký nhận tin của 5bib, phần RJ** (đã đồng ý nhận tin). **GIỮ bí danh `user+xyz@` + Ngày sinh** (cho công cụ chúc mừng sinh nhật). Cột: Email/Họ tên/Ngày sinh/Giới tính/SĐT/Nguồn(CRM-RJ|5bib-RJ)/Giải(RJ)/**loyalty_level**/Số race (tổng)/Số race (2 năm gần). Chỉ khử email trùng y hệt (khi gộp: điền ngày sinh/giới tính/số điện thoại còn thiếu + giữ cấp thân thiết từ bản CRM). subcsv nằm ở `RJ CRM Data/RJ DATA (2025-09)/5bib export all data/` (tệp tĩnh, không đổi). Báo cáo `report["mix"]`: total/with_dob/alias_kept/by_source/**loyalty** (phân bố cấp).
  - **`loyalty_level` (cấp độ thân thiết, để chăm sóc khách hàng/ưu đãi):** giá trị ô = chuỗi **"Cấp 1".."Cấp 5"**. Tính từ số GIẢI đã tham gia trong ALL (mua bib = tham gia). `recent` = số giải trong **2 năm gần nhất** (năm ≥ nay−1, tự đổi theo `date.today()`; ví dụ 2026 → 2025+2026); `total` = tổng số giải mọi thời. **L5**: ≥3 giải gần · **L4**: ≥2 giải gần · **L3**: ≥2 giải tổng & ≥1 giải gần · **L2**: đúng 1 giải (gần) · **L1**: còn lại — **MẶC ĐỊNH cấp 1 cho MỌI người**, kể cả người từ 5bib chưa khớp được giải / không rõ lịch sử (không để trống). Gộp trùng thì giữ bản có nhiều giải hơn. Hàm `loyalty_level()`/`race_year()` trong update_master.py.

### B4 — (nếu có) Giải mới → trang tính mới
Giải trong dữ liệu tải về mà chưa có trang tính ⇒ tạo trang tính mới đúng cấu trúc 25 cột (như các trang tính hiện có), đổ toàn bộ vận động viên được giữ lại vào, thêm vào bảng báo cáo với `prev_total=0`.

### B5 — Lưu phiên bản mới
- Tạo thư mục `…/RJ All Data/RJ All Data saved <YYYYMMDD hôm nay>/`.
- Chép các tệp chuẩn phụ (Danh_Muc_Giai, Top100, Top_3nam, Knowledge) từ bản lưu cũ sang **giữ nguyên**. Script ghi **MASTER, ALL và RJ_Marketing_Mix đã cập nhật** vào thư mục mới (`--out`/`--allout`/`--mixout` trỏ vào thư mục mới; `--master`/`--allin` trỏ bản lưu cũ; `--subcsv` trỏ tệp người đăng ký nhận tin tĩnh của 5bib).
- Ghi `_update_master_state.json` = tổng mỗi giải lần này (để lần sau so sánh).

### B6 — Báo cáo Slack (ĐỊNH DẠNG KIỂU BẢNG KPI CỦA HOÀ)
Đếm **chỉ CONFIRMED**. Dữ liệu lấy từ `report.json` (`byDistance`, `kpi`, `pct`, `pctTotal`, `race_day`, `added`, `now`).

**MỖI giải OPEN = 1 bảng riêng, dạng phông chữ đều (khung mã ``` để Slack canh cột)**, y bố cục bảng KPI của Hoà — cột: **Cự ly | Chỉ tiêu (KPI) | Đăng ký | Đạt%**, có dòng tiêu đề CODE + dòng Race day (ngày đua), và dòng **TỔNG CỘNG**. Ví dụ:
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
Quy tắc trình bày:
- Canh phải cột số; TỔNG = tổng CONFIRMED của giải; `(+X tuần này)` = `added` (bỏ nếu 0).
- Cự ly nào chưa có KPI (`kpi=null`) → cột Chỉ tiêu để trống, Đạt% để "—".
- Gửi lần lượt: mỗi giải OPEN một tin nhắn/bảng (FSP2026, UTCB2026, CPJP2026…), phần đầu ghi tên giải + "Cập nhật: <ngày>" + dòng Race day.
- **Số đăng ký = CONFIRMED trong hệ thống** (KHÔNG cộng bib ký quỹ theo lô như báo cáo tay của Hoà — nếu cần thì thêm dòng ghi chú "gồm N bib ký quỹ" bên dưới, KHÔNG cộng vào số).
- Cuối cùng 1 dòng tóm tắt MIX: "RJ Marketing Mix: <total> email (<with_dob> có ngày sinh) — cấp thân thiết L5/L4/L3/L2/L1: <phân bố>". Và tên bản lưu mới.

Gửi **tin nhắn riêng trên Slack cho CEO** (`references/slack-target.md`). Slack chưa kết nối → lưu tệp `.md` (giữ nguyên các bảng phông chữ đều) trong bản lưu mới + ghi nhật ký.

### B7 — Dọn dẹp
Xoá sạch `raw_5bib_json/_weekly/`. Ghi 1 dòng vào `_update_master_runs.log` (thời gian, tổng, số thêm, bản lưu).

---

## Nguyên tắc bất biến
- **CHỈ THÊM, không sửa/ghi đè** dòng vận động viên cũ. Không đổi trang tính cũ ngoài việc thêm vào cuối + đánh lại STT.
- **Không bịa dữ liệu**; giữ số điện thoại/căn cước/BIB dạng chữ (giữ số 0 đầu).
- Lưu phiên bản: mỗi lần chạy = 1 bản lưu mới theo ngày; không đụng bản lưu cũ.
- Chỉ tính vận động viên trạng thái đăng ký **thành công** (ACTIVE/SENT).
- Tôn trọng danh sách loại trừ chuẩn của CRM.

## Tài liệu tham chiếu
- `scripts/update_master.py` — so sánh/thêm/lưu phiên bản/báo cáo (chạy trong môi trường cách ly).
- `references/race-map.md` — bảng mã số 5bib → mã giải.
- `references/exclusions.md` — email/tên/số điện thoại loại trừ.
- `references/slack-target.md` — đích gửi báo cáo.
- Liên quan: [[project-rj-crm]], [[reference-rj-5bib-organizer]], [[feedback-rj-all-data-snapshots]], [[reference-rj-admin-crm]].
