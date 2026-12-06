---
name: "sky-course-lam-duong-chay"
description: "Làm phần đường chạy cho giải Race Jungle: đọc GPS theo mẫu UTMB, tệp checkpoint, ghép GPS phát vận động viên, biểu đồ cung đường theo Key Visual, tính giờ đóng trạm và xe vét (việc 1–5 lớp Đường đua)."
---

# sky-course-lam-duong-chay — việc 1 đến 5 của lớp Đường đua

Đức dạy trong task "[p] RJ P - Layer: Course" ngày 05/11/2026, làm mẫu trên Ultra Trail Cao Bằng 2026. Phần tiếp theo (việc 6 trở đi: dịch vụ trạm, ca kíp, đào tạo, tính giờ, số lượng đồ, hậu cần) sẽ thành skill riêng `sky-course-dich-vu-tram`.

Trước khi làm: đọc bộ nhớ task `rj-p-layer-course` (mười sáu việc và mọi quyết định của Đức). Công cụ vẽ bản đồ cung đường xem skill `sky-course-ban-do-gpx-studio` (gpx.studio/app).

## Nhận diện theo giải (BẮT BUỘC trước khi trình bày bất kỳ sản phẩm nào)

Skill không gắn cứng Key Visual của giải nào. Đầu vào là **tên giải + năm**. Mỗi lần chạy, tra và dùng Key Visual chuẩn của ĐÚNG giải đó.

1. **Tra sổ đăng ký.**
   - Đường dẫn: `Shared drives/Race Jungle/RJ Marketing/Ads, Content & Media/Design/RJ Design/2. RJ Design (update)/00_SoDangKy_KV_ChuanTheoGiai_v*.md`. Lấy bản có số lớn nhất.
   - Từ sổ, mở thư mục `<Tên giải>/<Năm>/KV/<thư mục có đuôi " - CHUAN">`.
2. **Đọc trước khi vẽ.**
   - Đọc `00_DOC_TRUOC_*.pdf` và quy chuẩn trong `07_QuyChuan/`.
   - Xem logo (`05_Logo_CumLogo/`), các yếu tố (`01`–`04`) và 17 bố cục mẫu (`06_BoCucMau_PDF/`).
   - Tóm tắt riêng cho sản phẩm của skill này lưu ở `NhanDien_<MaGiai><Nam>_v<n>.md`, đặt trong thư mục `Nhan dien/` cạnh thư mục làm việc lớp Đường đua của giải đó. Có tệp này thì đọc nó trước. Chưa có thì đọc hết bộ rồi viết tệp mới.
3. **Đưa bộ nhận diện vào phiên.** Thư mục chuẩn nằm quá sâu, không chuyển thẳng vào phiên được.
   - Trên máy Đức, nén thư mục chuẩn, bỏ tệp `.svg`, `.zip`, `Old*` và `04_Nen_Background`. Ghi ra luồng, vì cửa sổ lệnh không xoá hay ghi đè được tệp:
     `cd "<thư mục CHUAN>" && zip -qr - . -x "*.svg" "*.zip" "Old*" "*/Old*" "04_Nen_Background/*" > ~/Downloads/_layer_course_tam/kv_<MaGiai><Nam>_<chữ cái mới>.zip`
   - Chép sổ đăng ký vào cùng thư mục tạm.
   - Đưa 2 tệp đó vào phiên, rồi giải nén vào một bản chép giữ nguyên đường dẫn tương đối: `<gốc>/2. RJ Design (update)/<Tên giải>/<Năm>/KV/<thư mục CHUAN>/`.
4. **Nạp khối nhận diện.**
   - Tệp: `RJ Product/00 He Thong Van Hanh (RD)/khoi-nhan-dien-giai/nhan_dien_giai.py`.
   - Gọi: `nd = nap('<Tên giải>', <năm>, '<gốc 2. RJ Design (update)>')`.
   - Khối đọc sổ, rồi nạp:
     - bảng màu từ tệp bảng màu của giải (bản biến CSS hoặc bảng mã, cùng nội dung với tệp Illustrator), gọi theo **vai trò**: `nd.mau['nen' | 'chu' | 'chu_phu' | 'ke' | 'the' | 'mang_phu']`;
     - hai dải chuyển màu;
     - phông tiêu đề (`nd.phong_tieu_de`) và phông thân bài từ `00_Font/`. Khối tự nhận ra phông chỉ có chữ hoa và tự viết hoa.
   - Truy tệp gốc qua các hàm:
     - cụm logo: `nd.logo('CumLogo','Sang' | 'Toi')`;
     - biểu tượng: `nd.icon(ten, 'Nau' | 'Kem' | 'HuyHieu')`;
     - yếu tố: `nd.yeu_to(nhom, bien_the)`;
     - nhãn cự ly: `nd.nhan_cu_ly(cu_ly, 'Cat' | 'Nau')`;
     - hoạ tiết: `nd.hoa_tiet()`.
   - Bộ vẽ `Ve(nd, rộng, cao)` có sẵn: nền chuyển màu, cụm logo (tự kiểm cỡ nhỏ nhất), thẻ thông tin, dải tiêu đề cột, nhãn viên thuốc, nón lá, thác, núi chân trang, hoạ tiết.
   - Chỉ nhận tệp có `_ChinhThuc_` trong tên, bỏ qua thư mục `Old*`.
   - Trong script sản phẩm, KHÔNG chép cứng mã màu, tên phông hay đường dẫn logo. Mọi thứ gọi từ `nd`.

## Áp nhận diện cho sản phẩm của skill này

Màu gọi theo **tên vai trò** trong bảng màu của quy chuẩn, không gọi bằng mã:

| Tên trong khối | Vai trò trong quy chuẩn |
|---|---|
| `nen` | nền mặc định |
| `chu` | chữ chính |
| `chu_phu` | chữ phụ |
| `ke` | nét kẻ |
| `the` | thẻ thông tin |
| `mang_phu` | mảng phụ |

| Sản phẩm | Nền | Chữ, số liệu | Đường kẻ, ô nhấn | Cụm logo, yếu tố |
|---|---|---|---|---|
| Bảng tổng (dịch vụ trạm, giờ đóng, bảng đọc hiểu in ra) | Dải chuyển màu nền mặc định của giải | Tiêu đề, mã trạm, nhãn cự ly: phông tiêu đề màu chữ chính. Tên địa danh, số liệu: phông thân màu chữ chính. Chú thích: chữ phụ | Dải tiêu đề cột nền chữ chính, chữ màu nền. Mỗi dòng là thẻ màu thẻ thông tin, viền mảng phụ. Dòng ĐÍCH nền mảng phụ. Dấu "không có" màu nét kẻ | Cụm logo nền sáng ở góc trái trên. Nón lá ở một góc. Thác (bản nhạt làm nền) khi còn chỗ. Núi mờ chân trang |
| Thẻ in (thẻ trạm) | Như bảng | Số lớn (độ cao, giờ): phông tiêu đề | Bảng cự ly mở đầu bằng tệp nhãn cự ly gốc. Mỗi dịch vụ một thẻ, biểu tượng bản huy hiệu. Giờ đóng nhấn bằng ô mảng phụ | Như bảng |
| Sơ đồ (biểu đồ cung đường) | Như bảng | Mã trạm trong vòng tròn: phông tiêu đề | Đường độ cao màu chữ chính. Vùng dưới đường màu mảng phụ nhạt dần. Lưới màu nét kẻ. Trạm có giờ đóng tô đặc chữ chính, trạm thường viền nét đứt | Như bảng. Đầu biểu đồ đặt tệp nhãn cự ly gốc bản đậm |
| Bản đồ, biển trạm, trang sổ tay, biểu mẫu | Nền mặc định hoặc dải chuyển màu | Như bảng | Tuyến đường màu chữ chính. Mức cảnh báo chỉ dùng màu trong bảng (xem dưới) | Cụm logo, nón lá. Con dấu tròn ở góc dưới phải |

**Mức cảnh báo.** Nếu quy chuẩn của giải không quy định màu cảnh báo thì không thêm màu đỏ hay cam:
- **Khẩn:** nhãn viên thuốc nền thẻ thông tin, kèm biểu tượng nguy hiểm của bộ.
- **Bắt buộc hoặc thông tin mới:** khối nền chữ chính, chữ màu nền.
- **Khuyến nghị:** thẻ viền nét đứt màu nét kẻ.

**Biểu tượng thiếu.** Bộ của giải thiếu biểu tượng nào thì dùng Font Awesome Free tô màu chữ chính, đặt trong vòng tròn mảng phụ, ghi nguồn ở chân trang và báo Giám đốc.
- KHÔNG lấy tạm một biểu tượng sai nghĩa.
- LỖI ĐÃ MẮC, Đức bắt 06/11/2026: dùng biểu tượng bát đồ ăn cho "Đồ ăn nhẹ, hoa quả theo mùa".

**Nhà tài trợ.** Logo nhà tài trợ giữ màu gốc. Không đặt logo của nhãn chưa ký hợp đồng.

## Kiểm trước khi giao (trình bày)
1. Chạy danh sách kiểm trong quy chuẩn của giải, ghi đạt hoặc không đạt cho từng dòng.
2. `nd.kiem_dien_tich(png)`: diện tích từng màu so với giới hạn tỷ lệ trong quy chuẩn.
3. Phóng to 200 % mọi chữ có mũ và cụm logo. So chữ có mũ với bảng kiểm thử chữ trong `07_QuyChuan/`, nếu bộ có bảng này.
4. Một agent soát lỗi độc lập chấm lại theo cùng danh sách. Chưa đạt thì sửa tới khi đạt.
5. Lưu kết quả chấm cạnh tệp `NhanDien_*.md`.
6. Lỗi phông mà quy chuẩn hoặc tệp tóm tắt đã ghi là "đã biết" thì không sửa, chỉ ghi chỗ gặp.

## Giải chưa có bộ chuẩn
- Sổ không có thư mục " - CHUAN" cho giải và năm đó thì khối trả `nd.chinh_thuc = False`.
- Dùng logo và Key Visual của CHÍNH giải đó, lấy năm gần nhất.
- KHÔNG in dòng "chưa có bộ nhận diện chính thức" hay ghi chú nội bộ lên sản phẩm (anh chốt 06/12/2026); ghi tình trạng thiếu bộ nhận diện vào hồ sơ luồng và báo Giám đốc.
- KHÔNG mượn nhận diện của giải khác.
- Khi giải đó có bộ chuẩn thì làm đủ các bước:
  1. đọc hết bộ;
  2. viết `NhanDien_<MaGiai><Nam>_v1.md`;
  3. dựng thử 3 mẫu: một bảng, một thẻ, một sơ đồ;
  4. tự chấm, rồi một agent chấm độc lập.

## Điều CẤM khi trình bày
- Vẽ lại logo bằng chữ gõ. Kéo méo, xoay hay ghép lại cụm logo từ logo lẻ.
- Vẽ phỏng yếu tố (nón, thác, núi, nhãn cự ly, con dấu): luôn nhúng tệp gốc.
- Chồng thêm nón hay dấu mũ bằng mã khi phông đã có sẵn.
- Dùng tệp trong thư mục `Old*` hoặc tệp không có `_ChinhThuc_` trong tên.
- Dùng màu ngoài bảng màu của giải, trừ logo nhà tài trợ.
- Chép cứng mã màu, tên phông, đường dẫn logo của một giải vào skill hay script.

## Bộ công cụ cố định trên máy Đức

`Documents/Claude/Projects/Race Jungle/RJ Product/00 He Thong Van Hanh (RD)/rj-course-maker/`

| Tệp | Việc |
|---|---|
| `doc_tom_tat_gps.py` | Tóm tắt nhiều tệp GPS: ngày sửa, số điểm, ki lô mét, độ cao leo, tên các điểm |
| `do_tram_tren_tuyen.py` | Dò trạm nằm trên tuyến (cách tuyến ≤ 200 mét), ra ki lô mét từng lần đi qua |
| `do_cao_leo_theo_nguong.py` | Độ cao leo và xuống theo nhiều ngưỡng lọc nhiễu, dùng để căn với số UTMB |
| `ghep_gps_va_tram.py` | Ghép tuyến với trạm thành tệp phát vận động viên, xuất tệp checkpoint riêng và bảng đọc hiểu (đang ghi cứng thư mục nguồn, tên trạm riêng, số bản; sửa đầu tệp trước khi chạy) |
| `bang_doc_hieu_gps_excel.py` | Dựng Excel đọc hiểu GPS theo các cột bảng giờ qua trạm của UTMB |
| `xuat_profile.py` | Từ các tệp GPS đã ghép, xuất `profile.json` để vẽ biểu đồ |
| `tinh_gio_dong.py` | Tính giờ đóng trạm theo luật 17 phút/km (sửa bảng KM, FIN, GIU) |
| `ve_bieu_do_cung_duong_v4.py` | Vẽ biểu đồ cung đường theo khối nhận diện: `python3 ve_bieu_do_cung_duong_v4.py "<Tên giải>" <năm> <gốc 2. RJ Design (update)> <profile.json> <gio_dong.json> <thư mục ra> <bản>`. Bản cũ trong `Old rj-course-maker/` |
| `../khoi-nhan-dien-giai/nhan_dien_giai.py` | Khối nhận diện theo giải, dùng chung với `sky-course-dich-vu-tram` |
| `ve_bieu_do_dich_vu_tram.py` + `du_lieu_tram_utcb2026.py` | Biểu đồ dịch vụ trạm (thuộc việc 6, để sẵn) |
| `assets/` | Dữ liệu mẫu Cao Bằng 2026. Logo giải nay lấy từ bộ nhận diện chuẩn qua khối, không lấy ở đây |

Các script số liệu ghi cứng tên giải "UTCB2026" và các cự ly 5, 10, 25, 42, 70KM. Làm giải khác thì sửa các bảng đó. Phần trình bày (màu, phông, logo) không sửa tay: truyền tên giải và năm cho khối nhận diện.

Thư mục sâu quá 7 tầng thì không chuyển tệp vào phiên được (thư mục kết quả của giải nằm ở tầng 8). Muốn mở tệp ở đó bằng công cụ của phiên thì chép tạm ra `Downloads/_layer_course_tam/`.

## Việc 1 — Đọc hiểu GPS theo mẫu UTMB

1. Lấy mẫu UTMB (ví dụ chiangmai.utmb.world/races/CHIANGDAO160). Tên miền tải tệp của UTMB bị chặn ở cả máy chủ đám mây lẫn cửa sổ lệnh trên máy Đức. Đường vòng: mở trang cự ly bằng trình duyệt trong ứng dụng, `fetch` tệp bằng JavaScript, phân tích ngay trong trình duyệt. Lệnh tải xuống bằng đường dẫn dữ liệu tạm của trình duyệt có về `~/Downloads` nhưng về chậm. Xem biểu đồ của họ: trang có nút "Export as PNG"; khung biểu đồ là thẻ `race-profile_graph_wrapper` cuộn ngang. Xong việc phải đóng thẻ trình duyệt.
2. Bài học mẫu UTMB: một tuyến một đoạn liền; trạm nằm trong cùng tệp; khoảng 10 ki lô mét có một trạm; khoảng 20 ki lô mét có một bữa nóng; chỉ khoảng một nửa số trạm có giờ đóng và đó là trạm xe vào được.
3. **Độ cao leo: lọc nhiễu 2 mét** (khớp số UTMB công bố: Chiang Dao ra 9.846 mét so với 9.840 mét công bố). Đức chốt dùng cách này.
4. Kiểm kê GPS trên máy: tìm `*.gpx`, `*.kml`, `*.kmz` trong Downloads, Documents, Shared drives; chọn bộ có ngày sửa MỚI NHẤT; hai bộ trùng tên thì hỏi Đức.
5. Ra Excel đọc hiểu, đúng các cột bảng giờ qua trạm của UTMB: từ điểm trước, cộng dồn, độ cao, leo và xuống từ điểm trước, leo và xuống cộng dồn, giờ người nhanh nhất, giờ người chậm nhất, giờ đóng, dịch vụ.

## Việc 2 — Tệp checkpoint

- **LỖI ĐÃ MẮC, ĐỨC BẮT:** tệp "Main Checkpoint" chỉ có trạm chính. Trạm riêng của cự ly ngắn (Cao Bằng: CP1.1 của 10KM, CP2.1 của 25KM) nằm BÊN TRONG tệp tuyến. Phải đọc điểm của MỌI tệp, không chỉ tệp checkpoint chung.
- Điểm bắt đầu bằng chữ M là của 160KM và 100KM, làm riêng.
- Tên trạm chuẩn hoá một kiểu: `CP4 - Giốc Rùng`, dùng ĐỦ mã và vị trí trên MỌI bảng biểu và sản phẩm (bảng trạm, bảng đọc hiểu, biểu đồ, thẻ trạm, GPX, My Maps), như UTCB; không ghi riêng `CP4`. Trạm chưa có tên địa danh thì tra theo toạ độ (công cụ reverse_geocode) rồi báo Đức là tên đề xuất.
- Trạm phải nằm cách tuyến dưới 200 mét; một trạm có thể bị đi qua nhiều lần.

## Việc 3 — Ghép GPS phát vận động viên

- Một tuyến, một đoạn liền, độ cao từng điểm; START (cờ xanh lá), các CP (cờ xanh dương), FINISH (cờ đỏ); mô tả mỗi điểm `Km x | Cao y m | D+ | D-`.
- Tên tệp: `<GIẢI><NĂM>_<CỰ LY>_GPS_VDV_v<n>.gpx`; tệp trạm riêng: `<GIẢI><NĂM>_Checkpoint_v<n>.gpx`.
- Không ghi đè: bản cũ chuyển vào `Old Layer Course/`.

## Việc 4 — Biểu đồ cung đường (Đức chê bản đầu xấu, đã sửa 8 lần — làm đúng ngay từ đầu)

- **Bố cục hàng lối như UTMB**, mỗi thứ một hàng thẳng: vòng tròn mã trạm (tô đặc màu `chu` là trạm có giờ đóng, nền trắng viền nét đứt là trạm không có) → biểu đồ độ cao (tô chuyển màu kèm vạch nhiều lớp) → hàng đoạn đường: ki lô mét, ▲ mét leo, ▼ mét xuống của từng đoạn → nhãn ki lô mét cộng dồn → mã trạm, tên địa danh, độ cao trạm → giờ xuất phát hoặc giờ đóng. KHÔNG dùng khung chữ chồng lên nhau.
- **Màu, phông, logo theo bộ nhận diện chuẩn của giải**, nạp qua khối (mục "Nhận diện theo giải"):
  - đường độ cao màu chữ chính;
  - vùng dưới đường tô mảng phụ nhạt dần về màu thẻ thông tin, có lớp vạch mờ;
  - lưới màu nét kẻ;
  - nhãn ki lô mét là viên thuốc mảng phụ;
  - nhãn XUẤT PHÁT và VỀ ĐÍCH nền chữ chính, chữ màu nền.
  - Không dùng xanh lá hay đỏ cho xuất phát và đích, vì ngoài bảng màu. Bản 8 trở về trước dùng màu xanh ngọc và vàng đất, nay bỏ.
- **Cụm logo**: tệp cụm logo dựng sẵn của giải, góc trái trên. Các yếu tố trang trí theo mục "Áp nhận diện cho sản phẩm của skill này".
- Dòng đầu: nhãn cự ly gốc bản đậm, ki lô mét, D+, D-, nơi xuất phát → về đích, **giờ xuất phát** và ngày.
- Số leo và xuống từng đoạn lấy từ mô tả trong tệp GPS đã ghép, để khớp bảng Excel.
- Trục độ cao chỉ ghi trong khoảng độ cao thật của tuyến.
- Xuất cả PNG (xem) và PDF (người thiết kế dùng tiếp).

## Việc 5 — Giờ đóng trạm và xe vét (luật Đức chốt)

1. **Giờ đóng = giờ đóng đích − (ki lô mét còn lại × 17 phút), làm tròn XUỐNG mốc 30 phút.** Ki lô mét lấy đủ 2 số lẻ (làm tròn 1 số lẻ có thể nhảy sang mốc 30 phút khác).
2. **KHÔNG ghi 17 phút/km lên biểu đồ.**
3. **Trạm chung nhiều cự ly phải chung điểm đón.** Xe đón theo giờ đóng của cự ly DÀI hơn. Không cho xe chạy lẻ tẻ đón khắp các trạm.
4. Đức chọn trạm nào giữ giờ đóng. Cao Bằng 2026: chỉ CP3 và CP7 (và đích); bỏ CP5. Một xe vét theo đuôi cự ly dài nhất.
5. Trước khi đề xuất, phải báo Đức các hệ quả: số tiếng người cự ly ngắn phải chờ; quãng dài không có giờ đóng (so với quãng dài nhất của mẫu UTMB, 28 ki lô mét); chờ ban đêm (cuối tháng 11 ở Cao Bằng, trời tối khoảng 17:15).
6. Thời gian xe: công cụ tính thời gian di chuyển (ma trận) của Mapbox × 1,5 cho đường núi. Trạm nào bản đồ đường bắt điểm xa trạm (Cao Bằng: CP6 cách khoảng 1,5 ki lô mét) thì báo cần xác nhận thực địa.
7. Đối chiếu lại mọi thời gian xe ghi trong bảng với số đo trước khi lưu (đã từng ghi sai 70 phút thay vì 22 phút).

## Kết quả mẫu

Cao Bằng 2026: `Documents/Claude/Projects/Race Jungle/RJ Product/11-2026-UTCB/11 UTCB/UTCB 2026/RJ P - Layer Course/`. Biểu đồ cung đường bản mới nhất: `UTCB2026_<CỰ LY>_Bieu do cung duong_20261106_v10.png` và `.pdf`, theo bộ nhận diện chuẩn. Tóm tắt nhận diện và kết quả chấm: thư mục `Nhan dien/`. Sổ tay bài học trong dự án Claude: `claude/layer-course-so-tay-v1-20261105-...md`.

## Luật chung khi làm

- Không viết tắt trong mọi tài liệu và nhãn.
- Mỗi bảng có số phải qua một lượt soi lỗi trước khi giao.
- Việc chạm sang task khác (lịch trình, ngữ cảnh cho trợ lý trò chuyện, poster) thì báo Đức, không tự sửa.

## Thay đổi bản này (06/11/2026)
- Thêm mục "Nhận diện theo giải":
  - đầu vào là tên giải và năm;
  - tra sổ đăng ký Key Visual chuẩn bản số lớn nhất;
  - đọc tệp đọc trước và quy chuẩn;
  - nạp khối `khoi-nhan-dien-giai/nhan_dien_giai.py` lúc chạy (màu theo vai trò, phông, cụm logo, biểu tượng, yếu tố, chỉ tệp `_ChinhThuc_`).
- Thêm mục "Áp nhận diện cho sản phẩm của skill này": bảng theo loại sản phẩm, màu gọi theo tên vai trò, cách trình bày mức cảnh báo, cách xử lý biểu tượng thiếu.
- Thêm mục "Kiểm trước khi giao (trình bày)": danh sách kiểm của quy chuẩn, đo diện tích màu, phóng to chữ có mũ và cụm logo, một agent soát lỗi độc lập.
- Thêm mục "Giải chưa có bộ chuẩn" và mục "Điều CẤM khi trình bày".
- Chi tiết riêng của Cao Bằng 2026 không ghi trong skill. Nằm ở `RJ P - Layer Course/Nhan dien/NhanDien_UTCB2026_20261106_v1.md`, cùng kết quả chấm 3 mẫu.
- Biểu đồ cung đường lên bản 10 (script `ve_bieu_do_cung_duong_v4.py`). Số liệu, bố cục hàng lối, luật giờ đóng giữ nguyên. Bỏ các màu ngoài bảng màu của giải (xanh ngọc, vàng đất, xanh lá, đỏ).
- Bỏ hướng dẫn ghép tay cụm logo và tự tìm logo Sky Paths: nay dùng cụm logo dựng sẵn của bộ nhận diện.