# BÀI DẠY COURSE o: BỘ HỒ SƠ ĐƯỜNG CHẠY THEO CHUẨN CAO BẰNG (bản 4)

Race Director soạn ngày 05/12/2026, 18:54 giờ Việt Nam; bản 4 sửa 06/12/2026: tên trạm đủ vị trí trên mọi sản phẩm, biểu tượng My Maps có chữ CP (plugin 1.1.7). Tài liệu nội bộ, không gửi ra ngoài.
Áp cho: COURSE o (khối Đường đua) của mọi giải. Hai giải áp dụng trước là UTHG và CPJP.
Chuẩn lấy từ giải mẫu Ultra Trail Cao Bằng 2026 (UTCB2026), qua các skill `sky-course-lam-duong-chay`, `sky-course-ban-do-gpx-studio`, `sky-course-dich-vu-tram` và mục 11 của skill `sky-race-director`.

Từ dùng trong bài:
- **Giờ COT** (cut-off time): giờ muộn nhất vận động viên phải RỜI trạm. Không viết "giờ cắt".
- **DNF** (did not finish): không hoàn thành. Không viết "bỏ cuộc".
- **D+ / D−**: tổng mét leo / tổng mét xuống.
- **KV** (Key Visual): bộ nhận diện chính thức của giải.
- **Bảng số chung**: bảng trạm và giờ của mọi cự ly do COURSE o giữ. Mọi o khác đọc số từ bảng này.

---

## 1. Hồ sơ đường chạy gồm những gì

Một bộ hồ sơ đủ có 12 sản phẩm, làm theo thứ tự dưới đây. Sản phẩm sau lấy số từ sản phẩm trước, không tự đặt số.

| Số | Sản phẩm | Dạng tệp | Ai dùng | Skill |
|---|---|---|---|---|
| 1 | Bảng kiểm kê GPS: các bộ GPS tìm thấy, ngày sửa, số điểm, km, D+, tên điểm | Excel, nội bộ | COURSE o | sky-course-lam-duong-chay |
| 2 | File checkpoint: mọi trạm của mọi cự ly | `<GIẢI><NĂM>_Checkpoint_v<n>.gpx` | Tính giờ, bản đồ | sky-course-lam-duong-chay, sky-course-ban-do-gpx-studio |
| 3 | GPS phát vận động viên, mỗi cự ly một tệp | `<GIẢI><NĂM>_<CỰ LY>_GPS_VDV_v<n>.gpx` | Vận động viên | sky-course-lam-duong-chay, sky-course-ban-do-gpx-studio |
| 4 | Bảng đọc hiểu GPS theo cột time chart UTMB | Excel | Mọi o | sky-course-lam-duong-chay |
| 5 | **Bảng trạm và giờ COT** (bảng số chung) | Excel có công thức + PDF | Mọi o | sky-course-lam-duong-chay |
| 6 | Biểu đồ cung đường (graph), mỗi cự ly một trang | PNG + PDF | Vận động viên, Thiết kế | sky-course-lam-duong-chay, sky-design-orches |
| 7 | Course profile: bản đồ ghép graph, mỗi cự ly đúng một trang; kèm bản vector .ai | PDF + .ai | Thiết kế, in ấn, biển bảng | sky-course-lam-duong-chay, sky-design-orches |
| 8 | Bảng dịch vụ tại trạm | PNG + PDF + Excel | Vận động viên, Hậu cần | sky-course-dich-vu-tram |
| 9 | Thẻ thông tin từng trạm (mẫu UTMB) | PDF + PNG từng trạm | Vận động viên, sổ tay | sky-course-dich-vu-tram |
| 10 | Bộ thẻ CP giao việc: mỗi trạm gọn một tờ A4, có bản đồ | PDF | Nhân lực, trưởng trạm | sky-course-dich-vu-tram |
| 11 | Ba bản đồ My Maps: Prepare (nội bộ), Public (công khai), Đánh dấu đường; mỗi bản đồ BẮT BUỘC có lớp Checkpoint: tên trạm đủ vị trí (`CP4 - Giốc Rùng`), biểu tượng mỗi trạm là hình có chữ mã trạm (CP4), không dùng chấm giống nhau | Đường dẫn Google My Maps | Nội bộ, vận động viên, đội đánh dấu | sky-course-ban-do-gpx-studio |
| 12 | Bảng đầu mối từng trạm: trạm · chủ nhà và người liên hệ · số điện thoại · thuê người tại chỗ được không · nguồn nước · trạm cung cấp được gì · còn thiếu gì | Excel, **chỉ dùng nội bộ** | Mọi o | sky-course-dich-vu-tram |

Sau bộ 12 sản phẩm, COURSE o làm tiếp phần vận hành theo sổ tay: danh mục đồ từng trạm ba mức, bảng ca người trực, thẻ đội đánh dấu, danh mục dựng trạm, thẻ đội quét cuối. Phần này có lệnh riêng.

---

## 2. Đầu vào phải có trước khi làm (thiếu mục nào thì hỏi Race Director, không tự đặt)

1. Bộ GPS khảo sát mới nhất của MỌI cự ly (`.gpx`, `.kml`, `.kmz`). Hai bộ trùng tên thì hỏi.
2. Danh sách cự ly, giờ xuất phát và ngày, giờ đóng đích của từng cự ly.
3. Số vận động viên dự tính từng cự ly.
4. KV chuẩn của giải: tra sổ đăng ký `00_SoDangKy_KV_ChuanTheoGiai_v*.md` (lấy bản số lớn nhất), mở thư mục `<Tên giải>/<Năm>/KV/<… - CHUAN>`.
5. Trạm nào giữ giờ COT: Giám đốc chọn. COURSE o chỉ đề xuất.
6. Dịch vụ và món từng trạm: Giám đốc chọn. COURSE o chỉ đề xuất.
7. Trạm đồ gửi và cự ly được gửi đồ.
8. Nhà tài trợ hiện vật ĐÃ ký hợp đồng (logo, danh vị chính xác, trạm áp dụng).
9. Cự ly nào được có pacer, và pacer chờ ở trạm nào.

---

## 3. Luật số liệu (chuẩn Cao Bằng)

1. **D+ lọc nhiễu 2 mét** (cách của UTMB: Chiang Dao ra 9.846 mét so với 9.840 mét công bố). Không cộng thô, không lọc 10 mét.
2. **Trạm nằm trên tuyến** khi cách tuyến không quá 200 mét. Một trạm có thể bị đi qua nhiều lần.
3. **Đọc điểm của MỌI file tuyến**, không chỉ file checkpoint chung. Ở Cao Bằng, trạm riêng của cự ly ngắn (CP1.1 của 10KM, CP2.1 của 25KM) nằm bên trong file tuyến. Điểm bắt đầu bằng chữ M là của cự ly 100KM và 160KM, làm riêng.
4. **Tên trạm một kiểu:** `CP4 - Giốc Rùng`, ĐỦ mã và vị trí trên MỌI bảng biểu và sản phẩm (bảng trạm, bảng đọc hiểu, biểu đồ, thẻ trạm, thẻ CP, GPX, My Maps), như UTCB. Không ghi riêng `CP4`. Trạm chưa có tên địa danh thì tra theo toạ độ rồi báo là tên đề xuất.
5. **Khoảng cách:** số đo trên tệp thường ngắn hơn số công bố 1 đến 2 phần trăm. Muốn làm tròn để công bố thì hỏi Giám đốc.
6. **Giờ COT** = giờ đóng đích − (km còn lại × 17 phút), làm tròn XUỐNG mốc 30 phút. Km lấy đủ 2 số lẻ. KHÔNG in công thức và chữ "17 phút" lên bất kỳ sản phẩm nào.
7. **Trạm có giờ COT** phải là trạm xe vào đón được. Theo mẫu UTMB, khoảng một nửa số trạm có giờ COT.
8. **Trạm chung nhiều cự ly** dùng chung điểm đón. Xe đón theo giờ COT của cự ly DÀI hơn. Một xe quét theo đuôi cự ly dài nhất.
9. **Giờ mở và đóng trạm** theo `sky-course-dich-vu-tram`:
   - giờ người nhanh nhất tới = giờ xuất phát + (km + D+ ÷ 100) × tốc độ người nhanh nhất của cự ly (Cao Bằng, phút cho mỗi km quy đổi: 70KM 4,3 · 42KM 4,0 · 25KM 3,8 · 10KM 3,6 · 5KM 3,5; hiệu chỉnh bằng thành tích người về nhất năm trước);
   - giờ mở = giờ người nhanh nhất sớm nhất − 30 phút, làm tròn XUỐNG mốc 30 phút;
   - giờ đóng = giờ người cuối muộn nhất + 30 phút, làm tròn LÊN mốc 30 phút, không vượt giờ đóng đích.
10. **Trước khi đề xuất giờ COT**, báo Race Director các hệ quả: người cự ly ngắn phải chờ bao lâu; quãng dài nhất không có giờ COT (so với 28 km của mẫu UTMB); chờ ban đêm (giờ trời tối ở địa điểm và mùa đua).
11. **Thời gian xe** giữa các trạm: công cụ đo thời gian của Mapbox × 1,5 cho đường núi. Trạm mà bản đồ bắt điểm xa trạm thật thì ghi "cần xác nhận thực địa". Đối chiếu lại mọi thời gian xe ghi trong bảng với số đo trước khi lưu.

---

## 4. Chuẩn từng sản phẩm

### 4.1. GPS (sản phẩm 2, 3)
- Một tuyến, một đoạn liền, có độ cao từng điểm.
- START cờ xanh lá, các CP cờ xanh dương, FINISH cờ đỏ.
- Mô tả mỗi điểm: `Km x | Cao y m | D+ | D-`.
- GPS phát cho vận động viên có đủ checkpoint. Không làm thêm GPS "rút gọn" khi không ai yêu cầu.
- Đường dẫn GPS đã chia sẻ cho vận động viên KHÔNG bao giờ đổi. Cập nhật bằng chức năng "Tải phiên bản mới" của Google Drive, và chỉ tải lại cự ly có nội dung khác.

### 4.2. Bảng đọc hiểu và bảng trạm (sản phẩm 4, 5)
- Cột theo time chart UTMB: từ điểm trước · cộng dồn · độ cao · leo và xuống từ điểm trước · leo và xuống cộng dồn · giờ người nhanh nhất · giờ người chậm nhất · giờ COT · dịch vụ.
- Excel có công thức. Tổng tự tính lại. Một agent soát độc lập trước khi giao.

### 4.3. Biểu đồ cung đường (sản phẩm 6): làm đúng ngay từ đầu (bản mẫu phải sửa 8 lần)
- **Bố cục hàng lối như UTMB**, từ trên xuống, mỗi thứ một hàng thẳng:
  1. vòng tròn mã trạm: tô đặc màu chữ chính là trạm có giờ COT; nền trắng viền nét đứt là trạm thường;
  2. biểu đồ độ cao;
  3. hàng đoạn đường: km, ▲ mét leo, ▼ mét xuống của từng đoạn;
  4. nhãn km cộng dồn;
  5. mã trạm, tên địa danh, độ cao trạm;
  6. giờ xuất phát hoặc giờ COT.
- KHÔNG dùng khung chữ chồng lên nhau.
- Dòng đầu: nhãn cự ly gốc bản đậm, km, D+, D−, nơi xuất phát → nơi về đích, giờ xuất phát và ngày.
- Số leo và xuống từng đoạn lấy từ mô tả trong GPS đã ghép, để khớp bảng Excel.
- Trục độ cao chỉ ghi trong khoảng độ cao thật của tuyến.
- Nhãn ghi "COT".
- Xuất PNG (để xem) và PDF (để người thiết kế dùng tiếp).

### 4.4. Course profile (sản phẩm 7)
- Mỗi cự ly đúng MỘT trang, ghép bản đồ và graph. TUYỆT ĐỐI không cắt đôi.
- Có bản .ai vector đầy đủ để Thiết kế làm ấn phẩm và biển bảng khổ lớn.

### 4.5. Bảng dịch vụ tại trạm và thẻ trạm (sản phẩm 8, 9)
- Cột bảng tổng: Trạm · đường vào | Cự ly đi qua · km | Mở – đóng | Món ăn | Nước uống | Điện giải | Đồ ăn nhẹ, hoa quả theo mùa | Đồ uống nóng | Y tế | Nhà vệ sinh | Chỗ ngủ | Sưởi ấm | Xe đón DNF | Chiếu sáng ban đêm. Dòng cuối là ĐÍCH.
- Đồ gửi: không thêm cột. Đặt nhãn nhỏ "ĐỒ GỬI" dưới mã trạm, chú thích cuối bảng ghi cự ly nào nhận đồ ở trạm nào.
- Xe đón DNF: biểu tượng đậm là xe theo lịch ở trạm có giờ COT; biểu tượng nhạt là gọi xe khi cần; trạm không có xe thì để trống.
- "Đồ ăn nhẹ, hoa quả theo mùa" dùng biểu tượng QUẢ TÁO. Cấm dùng biểu tượng bát đồ ăn.
- Nhà tài trợ hiện vật: logo thật đặt đúng ô dịch vụ, chỉ của nhãn đã ký. Dải "Đồng hành cùng các trạm" cuối bảng: logo cao bằng nhau, thẳng hàng, dưới mỗi logo ghi danh vị chính xác và dịch vụ tại trạm.
- Mỗi món một dòng, viết tên món đúng như Giám đốc gõ.
- Thẻ trạm theo mẫu UTMB: phần đầu có địa điểm, độ cao, giờ mở – đóng; mỗi cự ly một dòng (tổng km, km từ trạm trước, leo và xuống tổng, leo và xuống từ trạm trước, giờ COT); dịch vụ chia 3 cột; đường vào ghi ở góc phải.

### 4.6. Thẻ CP giao việc, bản đồ, bảng đầu mối (sản phẩm 10, 11, 12)
- Thẻ CP: mỗi trạm gọn một tờ A4, có bản đồ. Nhân lực và các o khác dùng bộ này, không dựng bộ khác.
- My Maps: ba bản đồ Prepare, Public, Đánh dấu đường. Khi tuyến đổi thì thay lớp, giữ nguyên đường dẫn.
- **Lớp Checkpoint bắt buộc (chủ giải chốt 06/12/2026, giống bản đồ Prepare và Public của Cao Bằng).** Làm đúng `sky-course-ban-do-gpx-studio` mục 5B:
  1. Cả ba bản đồ có lớp riêng tên "Checkpoint"; mọi trạm của mọi cự ly một điểm, cộng START và FINISH.
  2. Tên điểm đủ vị trí: `CP4 - Giốc Rùng`, `START - <địa danh>`, `FINISH - <địa danh>`.
  3. Biểu tượng mỗi điểm là hình có chữ mã trạm (CP3, CP4…), tạo bằng `scripts/tao_icon_checkpoint.py` theo màu và phông bộ nhận diện của giải, gắn qua Biểu tượng tuỳ chỉnh. CẤM chấm hay ghim mặc định giống nhau cho mọi trạm.
  4. Toạ độ lấy từ tệp checkpoint bản mới nhất, không chấm tay; cách tuyến không quá 200 mét.
  5. Bản Public không ghi số điện thoại, tên chủ nhà, ghi chú nội bộ.
  6. Đếm số điểm = số trạm + START + FINISH; mở ngẫu nhiên 3 điểm xem tên và hình; ghi vào báo cáo. Thiếu lớp Checkpoint, tên thiếu vị trí hoặc còn chấm giống nhau thì sản phẩm 11 CHƯA đạt.

---

## 5. Chuẩn trình bày (mọi sản phẩm in hoặc phát ra)

1. **KV của ĐÚNG giải**, nạp qua khối nhận diện `nhan_dien_giai.py` theo tên giải và năm. Màu gọi theo vai trò: nền, chữ chính, chữ phụ, nét kẻ, thẻ thông tin, mảng phụ. KHÔNG chép cứng mã màu, phông, đường dẫn logo.
2. Cụm logo dựng sẵn của giải đặt ở góc trái trên. Không vẽ lại logo, không ghép tay từ logo lẻ, không vẽ phỏng yếu tố trang trí.
3. Chỉ dùng tệp có `_ChinhThuc_` trong tên. Bỏ thư mục `Old*`.
4. Không dùng màu ngoài bảng màu của giải (không xanh lá, không đỏ cho xuất phát và đích), trừ logo nhà tài trợ.
5. Giải chưa có bộ KV chuẩn: dùng logo và KV của chính giải đó, năm gần nhất, ghi "chưa có bộ nhận diện chính thức" và báo Race Director. KHÔNG mượn nhận diện của giải khác. Nghĩa là UTHG không mượn bộ của CPJP, và ngược lại.
6. Bản phát cho vận động viên và lực lượng làm việc KHÔNG có ghi chú nội bộ: không "dự thảo", không cách tính giờ, không tốc độ, không việc cần chốt. Cuối bảng chỉ có chú thích biểu tượng và dòng bản số.
7. Không viết tắt. Viết "giờ COT", "DNF (không hoàn thành)".
8. Tên tệp: `<GIẢI><NĂM> - <tên sản phẩm>_<yyyymmdd>_v<bản>`. Không ghi đè. Bản cũ vào `Old Layer Course/`.

---

## 6. Kiểm trước khi nộp Race Director

1. Số trong mọi sản phẩm khớp bảng số chung bản đang dùng. Tổng tự tính lại.
2. Một agent soát số liệu độc lập.
3. Chạy danh sách kiểm trong quy chuẩn KV của giải, ghi đạt hoặc không đạt từng dòng; đo diện tích màu; phóng to 200 % chữ có mũ và cụm logo; một agent chấm nhận diện độc lập.
4. Mở từng tệp ra nhìn: không ảnh mẫu cũ, không dữ liệu bản cũ, course profile không bị cắt đôi.
5. GPS mở lại được trong gpx.studio/app, đủ checkpoint, đủ độ cao.

---

## 7. Báo cáo nộp Race Director

```
[<MÃ GIẢI> - COURSE-ORCHES · báo cáo <giờ> <ngày>]
Lệnh: LENH RD 05122026 1854 - COURSE - Ho so duong chay chuan Cao Bang
Đã xong: <số sản phẩm> → <đường dẫn đầy đủ tệp bản mới>
Chưa xong: <số sản phẩm> · lý do · hạn mới
Cần o khác: <o> · <cần gì>
Cần Giám đốc chốt: <câu hỏi, đánh số>
Đề xuất skill: <tên skill> · <thêm hay sửa gì>
```

---

## 8. Hai chỗ lệch giữa các skill: COURSE o hỏi trước, không tự chọn

1. **Giờ mở trạm.** `sky-course-dich-vu-tram` tính theo km quy đổi ((km + D+ ÷ 100) × tốc độ từng cự ly). `sky-course-ban-do-gpx-studio` (mục sửa tuyến) tính 4 phút 30 giây × km. Race Director đang hỏi Giám đốc chốt một cách. Trong lúc chờ, dùng cách của `sky-course-dich-vu-tram` và ghi rõ trong báo cáo.
2. **Giờ đóng trạm và giờ COT là hai số khác nhau.** Giờ đóng trạm = giờ người cuối muộn nhất + 30 phút, làm tròn LÊN. Giờ COT = giờ đóng đích − km còn lại × 17 phút, làm tròn XUỐNG. Thẻ trạm mẫu Cao Bằng in "giờ mở – đóng" và giờ COT trên cùng một thẻ. Race Director đang hỏi Giám đốc: in cả hai số hay chỉ in giờ COT. Trong lúc chờ, làm đúng như bản mẫu Cao Bằng.
