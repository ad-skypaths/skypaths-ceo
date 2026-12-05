---
name: "sky-course-dich-vu-tram"
description: "Lập bảng dịch vụ tại các trạm và thẻ thông tin từng trạm cho giải chạy Race Jungle: món ăn, đồ gửi, logo nhà tài trợ, giờ mở và đóng trạm, xe đón DNF. Dùng sau khi đã có GPS và checkpoint từ sky-course-lam-duong-chay."
---

# Dịch vụ tại trạm (lớp Đường đua, việc 6 — task "[p] RJ P - Layer: Course")

Đức dạy và chốt các quy tắc dưới đây ngày 05/11/2026, áp cho Ultra Trail Cao Bằng 2026. Skill này nối tiếp `sky-course-lam-duong-chay`, phụ trách việc 1–5: đọc GPS bằng gpx.studio/app, checkpoint, biểu đồ cung đường, giờ đóng trạm.

**Phạm vi:** task "[p] RJ P - Layer: Course" dừng ở việc 6, gồm hai skill `sky-course-lam-duong-chay` và `sky-course-dich-vu-tram`.
- Mảng nhân sự từ việc 7 trở đi KHÔNG làm trong skill này: chia ca, chia tổ, nhân sự chức năng, đào tạo, hậu cần nhân sự.
- Mảng đó thuộc task "[skill] RJ P - Layer: Couse Staffs" (giữ đúng tên Đức gõ).
- Bản lịch ca trực v6 (54 người, 13 tổ) để lại làm đầu vào cho task đó.

## Đầu vào cần có trước
- Từ `sky-course-lam-duong-chay`:
  - km chính xác 2 số lẻ của mọi trạm, theo từng cự ly;
  - độ cao từng trạm;
  - leo và xuống tổng, leo và xuống từ trạm trước;
  - giờ người nhanh nhất và người cuối cùng tới từng trạm;
  - giờ đóng trạm (COT).
- Nhà tài trợ hiện vật của giải và **danh vị chính xác** của từng nhãn.
  - Đọc bảng `RJ Sponsor/RJ_Sponsor_DangChao_*.xlsx` và bộ nhớ từng nhãn.
  - Không có thì hỏi Đức, không tự đặt.
- Bộ nhận diện chuẩn của giải (cụm logo dựng sẵn, màu, phông, biểu tượng, yếu tố): tra theo mục "Nhận diện theo giải" ngay dưới.
- Logo nhà tài trợ hiện vật (không thuộc bộ nhận diện): trong `assets/` của skill.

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

## Công cụ trên máy Đức
Thư mục `Documents/Claude/Projects/Race Jungle/RJ Product/00 He Thong Van Hanh (RD)/rj-course-service/`:
- `du_lieu_tram_utcb2026_v4.py`: dữ liệu mẫu từng trạm.
  - T: tên, đường vào, dân cư, dịch vụ, xe theo lịch.
  - MON: món từng trạm (bản 8.1 theo tệp của Hải). MON_DICH: món ở đích.
  - COZY: các trạm có trà gừng Cozy.
  - SV: danh sách dịch vụ, gồm `tui` là đồ gửi.
  - Có hàm làm tròn giờ mở và đóng trạm.
- `ve_bang_dich_vu_tram_v5.py`: vẽ bảng tổng ra PNG và PDF theo khối nhận diện. Chạy: `python3 ve_bang_dich_vu_tram_v5.py "<Tên giải>" <năm> <gốc 2. RJ Design (update)> <thư mục logo nhà tài trợ> <tệp ra không đuôi> <bản>`.
- `ve_the_tram_v5.py`: vẽ thẻ từng trạm kiểu UTMB theo khối nhận diện, mỗi trạm một PNG và một PDF nhiều trang. Tham số như trên, tham số thứ 5 là thư mục ra.
- `../khoi-nhan-dien-giai/nhan_dien_giai.py`: khối nhận diện dùng chung với `sky-course-lam-duong-chay`.
- `assets/`: khung giờ, số đo trạm, giờ đóng, logo nhà tài trợ đã tách nền (revive, cozy, vanxuan, thelion, 4ps_slice, 4ps_market, lecka_word).
- `Old rj-course-service/`: các bản script cũ.

Lưu ý trước khi chạy:
- Các script đang trỏ đường dẫn tạm của phiên cũ. Sửa biến `P` và đường dẫn logo cho đúng.
- Thư mục sâu quá 7 tầng nên không đưa thẳng vào máy ảo của phiên được. Chép ra `~/Downloads/_layer_course_tam/` rồi mới đưa vào phiên.

## Quy trình
1. **Soi bản đồ từng trạm** bằng gpx.studio/app, Mapbox (tính bảng khoảng cách, tra ngược địa chỉ từ toạ độ) và ảnh vệ tinh.
   - Xác định đường vào: quốc lộ, tỉnh lộ hay đường đất.
   - Xác định cụm dân cư quanh trạm.
   - Trạm gần đường lớn hoặc gần nhà dân mới phục vụ được nhà vệ sinh, chỗ ngủ, sưởi, nấu đồ nóng, xe đón.
2. **Hỏi Đức danh sách dịch vụ, món và đồ gửi của từng trạm.**
   - Sếp chọn món, Claude chỉ đề xuất.
   - Mỗi trạm có thể có nhiều món.
3. **Tính giờ mở và đóng trạm.**
   - Giờ người nhanh nhất tới = giờ xuất phát + (km + mét leo ÷ 100) × tốc độ người nhanh nhất.
   - Tốc độ người nhanh nhất ở Cao Bằng 2026, tính bằng phút cho mỗi ki lô mét quy đổi: 70KM 4,3 · 42KM 4,0 · 25KM 3,8 · 10KM 3,6 · 5KM 3,5. Nên hiệu chỉnh bằng thành tích người về nhất năm trước.
   - Giờ người cuối tới = giờ đóng đích − km còn lại × 17 phút.
   - Giờ mở = giờ người nhanh nhất sớm nhất − 30 phút.
   - Giờ đóng = giờ người cuối muộn nhất + 30 phút.
   - Sau đó làm tròn về mốc 30 phút: giờ mở làm tròn xuống, giờ đóng làm tròn lên. Không vượt quá giờ đóng đích (giữ 23:59).
4. **Dựng bảng tổng.**
   - Các cột: Trạm · đường vào | Cự ly đi qua · km (nhãn viên thuốc màu mảng phụ, chữ phông tiêu đề; tệp nhãn cự ly gốc quá nhỏ ở cỡ bảng nên không dùng trong dòng bảng) | Mở – đóng | Món ăn tại trạm | Nước uống | Điện giải | Đồ ăn nhẹ, hoa quả theo mùa | Đồ uống nóng | Y tế | Nhà vệ sinh | Chỗ ngủ | Sưởi ấm | Xe đón DNF | Chiếu sáng ban đêm.
   - Dòng cuối là ĐÍCH.
5. **Dựng thẻ từng trạm theo mẫu UTMB** (Chiang Mai by UTMB).
   - Vòng tròn mã trạm: tô đặc là trạm có giờ đóng, nét đứt là trạm thường.
   - Phần đầu thẻ: địa điểm, độ cao, giờ mở – đóng.
   - Bảng mỗi cự ly một dòng: tổng km, km từ trạm trước, leo và xuống tổng, leo và xuống từ trạm trước, giờ đóng.
   - Bảng mỗi cự ly mở đầu bằng tệp nhãn cự ly gốc bản đậm.
   - Dịch vụ chia 3 cột, mỗi dịch vụ một thẻ màu thẻ thông tin viền mảng phụ, biểu tượng bản huy hiệu của bộ nhận diện. Đường vào ghi ở góc phải.
6. **Xuất và lưu.**
   - Xuất PNG, PDF và Excel, đặt số phiên bản ở cuối tên tệp.
   - Bản cũ chuyển vào `Old Layer Course/`.
   - Soi lỗi số liệu độc lập trước khi giao.

## Đồ gửi là một phần của dịch vụ trạm
- Trạm đồ gửi là nơi vận động viên cự ly dài nhận lại đồ đã gửi trước, giống SPARE BAG của UTMB.
- Ở Cao Bằng 2026, trạm đồ gửi là **CP5 và ĐÍCH**, dành cho 70KM, 100KM, 160KM.
- Trên bảng tổng:
  - KHÔNG thêm cột riêng.
  - Đặt nhãn nhỏ **"ĐỒ GỬI"** ngay dưới mã trạm (dưới chữ "CP5", dưới chữ "ĐÍCH"): nền màu chữ chính, chữ màu nền, phông tiêu đề. Không dùng màu ngoài bảng màu của giải (bản 8.1 trở về trước dùng nền cam, đã bỏ).
  - Chú thích cuối bảng ghi rõ cự ly nào nhận đồ ở những trạm nào.
- Trên thẻ trạm: thêm một dòng dịch vụ "ĐỒ GỬI (70KM TRỞ LÊN)" với biểu tượng `GuiDo` của bộ nhận diện.
- Hỏi Đức trạm nào có đồ gửi ngay từ bước 2.

## Luật trình bày Đức đã chốt
- **Bảng và thẻ là bản cho vận động viên và lực lượng làm việc.** KHÔNG ghi giải thích nội bộ ở bất kỳ bản nào:
  - không ghi "sếp chọn lại", tốc độ vận động viên, cách tính giờ, "dự thảo";
  - không ghi chú dân cư, không liệt kê việc cần chốt;
  - cuối bảng chỉ có chú thích biểu tượng (xe đón, đồ gửi) và dòng bản số;
  - câu cần chốt thì hỏi Đức trong tin nhắn.
- Ghi "DNF (không hoàn thành)" thay cho "bỏ cuộc". Không viết tắt.
- **Xe đón DNF:**
  - biểu tượng đậm: xe đón theo lịch, ở trạm có giờ đóng;
  - biểu tượng nhạt: gọi xe khi cần;
  - trạm không có xe đón thì để trống hẳn. Cao Bằng 2026 không có xe ở CP1, CP1.1, CP4, CP6.
- Biểu tượng QUẢ TÁO cho "Đồ ăn nhẹ, hoa quả theo mùa". Bộ của giải không có quả táo thì dùng Font Awesome (mã f5d1) theo luật biểu tượng thiếu. CẤM thay bằng biểu tượng bát đồ ăn: lỗi Đức đã bắt ngày 06/11/2026.
- **Nhà tài trợ hiện vật:** dùng logo thật thay biểu tượng, đặt đúng ô dịch vụ.
  - Điện giải: logo Revive ở mọi trạm.
  - Đồ uống nóng: logo Cozy ở trạm có vận động viên tới vào buổi chiều và tối. Không đặt ở CP1.1, CP2.1.
  - Nước uống ở đích: logo Vạn Xuân.
  - Món ở đích: miếng pizza lấy từ logo 4P's.
  - Thanh năng lượng: chữ "lecka" màu xanh trên nền trong, KHÔNG dùng ô nền xanh.
  - Trạm ngoài phạm vi tài trợ thì dùng biểu tượng thường.
- **Dải "Đồng hành cùng các trạm" cuối bảng:**
  - logo cao bằng nhau, nằm thẳng một hàng;
  - dưới mỗi logo: dòng đậm là danh vị chính xác, dòng nhỏ là dịch vụ tại trạm;
  - danh vị đã xác nhận: Revive = Official Sports Hydration Partner (có chữ "s" kiểu Mỹ) · Lecka = Official Gel Partner · Cozy = Official Tea Drink Partner · Vạn Xuân = Đối tác nước uống chính thức · Market 4P's = Official Finish Line Meal Partner · The Lion = Official Recovery Partner.
- **Trạm có nhiều món:**
  - mỗi món một dòng, có biểu tượng riêng;
  - ở đích, "Pizza 4P's" đứng riêng dòng đầu và in đậm, các món khác xuống các dòng dưới.
- **Cụm logo đầu trang:** dùng tệp cụm logo dựng sẵn của giải (`nd.logo('CumLogo','Sang')`), đặt ở góc trái trên. Không ghép tay từ logo lẻ.
- Viết tên món đúng như Đức gõ, ví dụ "Cơm-canh-thịt băm".

## Kết quả mẫu Cao Bằng 2026 (bản mới nhất 06/11/2026)
Tệp nằm ở `RJ Product/11-2026-UTCB/11 UTCB/UTCB 2026/RJ P - Layer Course/`:
- `UTCB2026 - Dich vu tai tram - Layer Course_20261106_v8.4.png`, `.pdf` (theo bộ nhận diện chuẩn); `_v8.1.xlsx` (số liệu không đổi).
- `The thong tin tram/UTCB2026 - The thong tin tram - Layer Course_20261106_v6.4.pdf` và 11 ảnh thẻ trạm `_20261106_v6.4.png`.
- `Nhan dien/`: tóm tắt nhận diện Cao Bằng 2026 và kết quả chấm 3 mẫu.

Món ăn: Hải quyết thực đơn. Bản 8.1, theo tệp pptx của Hải ngày 06/11/2026:
- CP1: bánh bò, cháo nóng
- CP1.1: không có món
- CP2: thanh năng lượng Lecka
- CP2.1: bánh bò
- CP3: mì tôm, cháo nóng
- CP4: không có món (Hải để trống, chờ Đức xác nhận)
- CP5: mì tôm, Cơm-canh-thịt băm
- CP6: thanh năng lượng Lecka
- CP7: cháo nóng, Cơm-canh-thịt băm
- CP8: bánh cuốn
- CP9: thạch đen
- Đích: Pizza 4P's, lợn quay, mì tôm, bánh cuốn, Cơm-canh-thịt băm, thạch đen

Dịch vụ khác:
- Chỗ ngủ: CP5, CP7, CP8.
- Sưởi ấm: CP2, CP3, CP5, CP7, CP8.
- Đồ gửi: CP5, ĐÍCH.
- Giờ đóng trạm: CP3, CP7.
- Trà gừng Cozy: CP4, CP5, CP6, CP7, CP8, CP9, đích.

## Đã thử và bỏ
- **Trang web bấm vào từng trạm để mở cửa sổ nổi trên biểu đồ cung đường:** Đức chê lộn xộn, không giống UTMB. Giữ ý tưởng này cho trang theo dõi kết quả trực tiếp (livescore) sau này: hiện số bib trên biểu đồ, bấm từng người ra giờ qua trạm.
- **Cột riêng cho đồ gửi:** Đức bỏ, chỉ dùng nhãn "ĐỒ GỬI" dưới mã trạm.

## Bẫy kỹ thuật
- Logo nhà tài trợ nằm sâu hơn 7 tầng thư mục: chép ra `~/Downloads/_layer_course_tam/logo/` rồi mới đưa vào phiên.
- Logo có nền màu (Lecka ô xanh, The Lion ô vuông): tách nền hoặc cắt tròn trước khi dùng.
- Logo Vạn Xuân hiện chỉ có bản độ phân giải thấp. In khổ lớn sẽ mờ, cần xin nhãn bản gốc.
- Biểu tượng Font Awesome không ghép được vào cùng một chuỗi chữ: phải vẽ biểu tượng và chữ riêng.
- Vòng tròn trong toạ độ hình bị méo thành hình bầu dục khi khổ hình không vuông: dùng `Ellipse` với chiều cao nhân tỉ lệ rộng ÷ cao.
- Tệp nhãn cự ly gốc thu nhỏ dưới khoảng 50 điểm ảnh chiều cao thì chữ không đọc được: trong bảng dày chữ dùng nhãn viên thuốc của khối.
- Mỗi lần thêm cột hoặc dòng, kiểm lại hai lỗi đã gặp: chú thích ba dòng đè vào hàng đầu, tên món dài đè vào logo ở cột bên cạnh.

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
- Script lên bản v5 (bảng, thẻ). Không còn mã màu, phông hay đường dẫn logo chép cứng.
- Nhãn "ĐỒ GỬI" dùng màu chữ chính thay màu cam. Biểu tượng đồ gửi lấy từ bộ nhận diện.
- Món ăn cập nhật theo bản 8.1 của Hải.
- Tên tệp xuất có ngày và bản ở cuối: `_<yyyymmdd>_v<bản>`.