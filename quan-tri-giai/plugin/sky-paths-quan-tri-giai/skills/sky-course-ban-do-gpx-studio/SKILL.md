---
name: "sky-course-ban-do-gpx-studio"
description: "Làm bản đồ cung đường và tệp GPS giải chạy Race Jungle bằng gpx.studio/app cùng các script đọc, ghép GPS. Dùng khi vẽ, sửa, ghép, cắt tuyến, gắn checkpoint, tính độ cao leo, lấy lại độ cao bằng gpx.studio, làm bảng PDF cự ly, độ cao leo, giờ COT, giờ xuất phát và điều kiện tham gia, dựng hoặc cập nhật bản đồ My Maps (trạm tên đủ vị trí, biểu tượng có chữ CP)."
---

# Bản đồ cung đường và tệp GPS giải chạy (lớp Đường đua — task "[p] RJ P - Layer: Course")

Đức chốt 05/11/2026: dùng **https://gpx.studio/app** làm công cụ chính để làm bản đồ cung đường cho các giải sau này.

## 1. gpx.studio/app làm được gì

Mở bằng trình duyệt trong ứng dụng (nạp skill built-in-browser trước). Không cần đăng nhập, tệp xử lý ngay trong trình duyệt.

| Công cụ | Dùng vào việc gì trong lớp Đường đua |
|---|---|
| Routing (vẽ tuyến) | Bấm điểm neo trên bản đồ, tuyến bám đường theo kiểu hoạt động "run/hike"; tắt bám đường để vẽ thẳng đoạn đường mòn. Có đảo chiều, quay về điểm xuất phát, tạo vòng lặp |
| Scissors (cắt) | Cắt bớt đầu cuối bằng thanh trượt, hoặc bấm trên bản đồ để tách tuyến tại một điểm (ví dụ tách cự ly ngắn từ cự ly dài) |
| Merge (ghép) | Nối nhiều đoạn thành một tuyến liền, hoặc gộp nội dung nhiều tệp vào tệp đầu |
| Extract (tách) | Tách các phần trong tệp ra riêng |
| Waypoint (điểm) | Tạo và sửa điểm checkpoint, điểm xuất phát, về đích, điểm nước |
| Reduce (giảm điểm) | Giảm số điểm GPS theo dung sai — dùng khi tệp quá nặng cho đồng hồ |
| Clean (dọn) | Khoanh vùng chữ nhật để xoá điểm GPS hoặc điểm checkpoint thừa |
| Time (thời gian) | Gán hoặc sửa tốc độ, thời gian |
| Style (kiểu nét) | Đổi màu tuyến khi xuất ảnh |
| Elevation profile (biểu đồ độ cao) | Xem biểu đồ độ cao, độ dốc, mặt đường |
| Lớp bản đồ | OpenStreetMap, OpenTopoMap, Mapbox, **Strava Heatmap chạy bộ và đi bộ** (xem đường mòn người ta hay chạy), Waymarked Trails, chế độ 3D, mốc ki lô mét và mũi tên hướng chạy |
| File (tệp) | Mở từ máy hoặc Google Drive, xuất một tệp hoặc tất cả |

CHƯA THỬ, phải kiểm trước khi dựa vào: tham số đường dẫn nạp tệp từ xa (`/app?files=[...]`), chế độ nhúng (`/embed`), nguồn độ cao khi "thêm độ cao".

## 2. Quy trình chuẩn mười sáu việc

Danh sách đủ mười sáu việc nằm trong bộ nhớ task `rj-p-layer-course`. Đọc tệp đó trước. Việc 1 đến 3 làm như sau:

1. **Lấy mẫu UTMB** (ví dụ chiangmai.utmb.world/races/CHIANGDAO160). Từ trang cự ly lấy tệp GPS có trạm và ảnh bảng thời gian giới hạn.
2. **Kiểm kê GPS của giải trên máy Đức.** Tìm `*.gpx`, `*.kml`, `*.kmz` trong Downloads, Documents, Shared drives. Chọn bộ có ngày sửa MỚI NHẤT. Hỏi Đức nếu hai bộ cùng tên.
3. **Dò checkpoint trên từng tuyến**: điểm checkpoint cách tuyến dưới hoặc bằng 200 mét thì tính là đi qua. Một trạm có thể đi qua NHIỀU lần.
4. **Ghép**: một tuyến, một đoạn liền, độ cao từng điểm; điểm START (cờ xanh), các CP (cờ xanh dương), FINISH (cờ đỏ). Tên điểm thống nhất dạng `CP1 - Bồng Sơn` (có cả vị trí, xem mục 5B). Phần mô tả của điểm ghi `Km x | Cao y m | D+ | D-`.
5. **Bảng đọc hiểu** theo đúng các cột bảng thời gian giới hạn của UTMB: từ điểm trước, cộng dồn, độ cao, leo và xuống từ điểm trước, leo và xuống cộng dồn, giờ người nhanh nhất, giờ người chậm nhất, giờ đóng trạm, dịch vụ.

Script dùng lại trên máy Đức: `~/rjtools/gpxsum.py` (tóm tắt nhiều tệp), `~/rjtools/cpmatch.py` (dò checkpoint), `~/rjtools/dplus.py` (độ cao leo theo nhiều ngưỡng), `~/rjtools/merge.py` (ghép và xuất bảng), `~/rjtools/xlsx1.py` (Excel). Lưu ý: các script nằm ngoài thư mục đã kết nối nên có thể mất khi đổi phiên. Mất thì dựng lại theo mô tả ở trên.

## 3. Luật số liệu

- **Độ cao leo: lọc nhiễu 2 mét.** Cách này áp lên tệp Chiang Dao 160 ra 9.846 mét, khớp số UTMB công bố 9.840. Cộng thô bị thừa, lọc 10 mét bị thiếu. Đức chốt dùng cách UTMB.
- Khoảng cách đo trên tệp thường ngắn hơn số công bố khoảng 1 đến 2 phần trăm (Chiang Dao: đo 170,86 ki lô mét, công bố 173). Muốn làm tròn để công bố thì phải hỏi Đức.
- Tệp phát cho vận động viên lưu tên `<GIAI><NAM>_<CỰ LY>_GPS_VDV_v<n>.gpx`; tệp checkpoint riêng lưu tên `<GIAI><NAM>_Checkpoint_v<n>.gpx`. Không ghi đè: bản cũ chuyển vào `Old Layer Course/`.
- Mẫu UTMB: cứ khoảng 10 ki lô mét có một trạm. Chỉ khoảng một nửa số trạm có giờ đóng trạm, và đó là trạm xe vào đón được người bỏ cuộc.

## 4. Bẫy kỹ thuật đã gặp

- Tên miền tải tệp của UTMB (`pdf.utmb.world`) bị chặn ở cả máy chủ đám mây lẫn dòng lệnh trên máy Đức. Đường vòng: mở trang cự ly trong trình duyệt trong ứng dụng, chạy `fetch` tệp bằng JavaScript, phân tích ngay trong trình duyệt. Lệnh tải xuống bằng đường dẫn blob có về `~/Downloads`, nhưng về CHẬM, phải đợi rồi mới tìm.
- Ổ `Extreme SSD` không gắn được vào dòng lệnh. Dùng device_list_dir hoặc device_stage_files thay.
- Tệp GPS vẽ bằng GPS Visualizer có độ cao nội suy từ mô hình địa hình, nên số leo và xuống của tuyến vòng gần như bằng nhau. Tuyến xuất phát và về đích ở hai nơi khác nhau (ví dụ 42 ki lô mét Cao Bằng) thì leo khác xuống.
- Xong việc phải ĐÓNG tab trình duyệt đã mở.

## 4B. Lấy lại độ cao bằng gpx.studio khi không mở được hộp chọn tệp (chạy thật 06–07/12/2026, UTHG2027)

Dùng khi tệp GPX có độ cao cũ, nội suy, hoặc không có độ cao. Mọi số độ cao leo đưa vào bảng phải đo trên cùng một nguồn độ cao: gpx.studio (nguồn Mapterhorn), lọc nhiễu 2 mét.

1. Bỏ thẻ `<time>` trong GPX. Ghi mỗi dòng GPX thành một dòng CSV (cột `g`), đưa lên Drive qua trình kết nối, vào thư mục riêng tư; Drive đổi thành Google Trang tính. Không chia sẻ công khai: trình kết nối Drive từ chối việc này, đừng thử lại.
2. Trên một thẻ `docs.google.com`, `fetch` trang tính dạng `gviz/tq?tqx=out:csv`, ghép lại thành chuỗi GPX.
3. Chèn nút, bấm thật để `window.open('https://gpx.studio/app')`, rồi `postMessage` chuỗi GPX sang.
4. Trong thẻ gpx.studio: dựng `File`, cho vào `DataTransfer`, phát `dragenter`, `dragover`, `drop` lên `.maplibregl-canvas`.
5. Công cụ độ cao ở thanh trái, rồi bấm "Request elevation data". Toạ độ tham khảo ở cửa sổ 1456×839: công cụ (14,393), nút (188,238). Luôn chụp màn hình kiểm lại toạ độ trước khi bấm.
6. Xuất tệp: File → Export… → Download. Tệp về `~/Downloads`.
7. Lưu bản có độ cao mới tên `<tên gốc>_cao do gpxstudio_v1.gpx` cạnh bản gốc; không ghi đè bản gốc. Không xoá được tệp trong Downloads thì để nguyên và báo người dùng.

## 4C. Bảng PDF cự ly, độ cao leo, giờ COT, giờ xuất phát và điều kiện tham gia (mẫu UTHG2027, 07/12/2026)

Khi chủ giải cần một bảng tổng hợp các cự ly để gửi nhóm làm việc hoặc tiếp thị:
- **Một trang A4 ngang.** Dựng bằng HTML rồi in PDF bằng Chromium (Playwright), có `printBackground`. Kiểm bằng `pdfinfo` (Pages: 1) và xem ảnh trang trước khi giao. Bảng tràn sang trang 2 thì dùng `table-layout:fixed`, đặt độ rộng cột, giảm cỡ chữ ghi chú.
- **Cột:** cự ly; cự ly đo GPS; độ cao leo; độ cao xuống; thời gian giới hạn; tốc độ tối thiểu (phút:giây mỗi ki lô mét = thời gian giới hạn ÷ cự ly đo); giờ xuất phát; giờ đóng đường chạy; tuyến dùng để đo; điều kiện tham gia.
- **Giờ xuất phát theo giờ đóng đường chạy chung:** giờ xuất phát = giờ đóng đường chạy − thời gian giới hạn. Chủ giải có thể đặt riêng cho từng cự ly (UTHG2027: 25 km chạy 06:00 đến 18:00). Ghi rõ ngày trong tuần; cự ly xuất phát từ hôm trước thì phải báo chủ giải.
- **Đối chiếu ngày đua với trang bán vé** trước khi ghi thứ trong tuần. Lệch thì hỏi chủ giải bằng thẻ lựa chọn.
- **Điều kiện tham gia** lấy theo quyết định mới nhất của chủ giải, ghi vào bộ nhớ dự án. Mỗi khi chủ giải đổi một con số, ra bản mới có số phiên bản; bản cũ vào thư mục "Old …".
- Bảng số liệu phải được soát độc lập (agent khác hoặc đối chiếu tự động với tệp đo) trước khi giao.

## 5. Sửa tuyến đã công bố (Đức chốt 17/11 và 26/11/2026)

Khi Đức gửi ảnh vẽ tay hoặc tệp sửa một đoạn tuyến đã công bố:

1. **Đặt ảnh vẽ tay lên toạ độ thật.** Lấy nét đỏ (tuyến cũ) trên ảnh chụp bản đồ, khớp với tệp GPX bản đang dùng (co giãn, xoay, dịch) cho tới khi trùng. Từ đó đổi nét đen Đức vẽ thành toạ độ.
2. **Bám đường thật.** Đoạn nét vẽ chạy trên đường có sẵn thì lấy hình đường thật bằng công cụ chỉ đường đi bộ Mapbox. Đoạn đường mòn không có trên bản đồ thì giữ nét vẽ đã làm mượt. Ghép vào tuyến cũ, giữ nguyên toạ độ mọi trạm.
3. **Độ cao đoạn mới.** Nếu không có tệp đo thực địa, ước theo đường đồng mức 10 m của bản đồ Mapbox Outdoors và ghi rõ là ước tính.
4. **Tính lại bảng trạm** theo luật hiện hành:
   - người nhanh nhất = giờ xuất phát + 4 phút 30 giây × ki lô mét đường thật;
   - mở trạm = người nhanh nhất − 30 phút, làm tròn xuống mốc 30 phút;
   - giờ COT giữ nguyên.
   Nếu giờ mở trạm tính ra khác giờ đã gửi ra ngoài, giữ giờ cũ và hỏi Đức.
5. **Soát độc lập** bằng một agent trước khi đưa ra ngoài.
6. **Lưu máy.** Bản mới có số phiên bản; bản cũ chuyển vào thư mục Old.
7. **Cập nhật ba bản đồ My Maps**, giữ đường dẫn cũ, theo đúng mục 5B:
   - Ba bản đồ: Prepare, Public, Đánh dấu đường.
   - Kiểm lại lớp Checkpoint theo mục 5B (tên đủ vị trí, biểu tượng có chữ); trạm dời chỗ thì dời điểm, giữ tên và biểu tượng.
   - Thay lớp đường: xoá lớp cũ → Thêm lớp → Nhập từ tệp KMZ đã đưa lên Drive. Lệnh "Nhập lại → Thay thế" lỗi với lớp tạo từ KML.
   - Đổi tên lớp "Đường chạy 160KM" và đổi màu đỏ trên Public và Đánh dấu đường.
   - Sửa số ki lô mét trong mô tả các trạm và các biển chỉ đường bằng JavaScript, mỗi lần khoảng 4 điểm.

## 5B. Hồ sơ đường chạy trên My Maps: checkpoint có tên và biểu tượng có chữ (chủ giải chốt 06/12/2026, sửa lại bản 1.1.6)

Mẫu: các bản đồ Prepare và Public của Ultra Trail Cao Bằng. Áp cho cả ba bản đồ của mỗi giải: **Prepare** (nội bộ), **Public** (công khai), **Đánh dấu đường**.

### Tên trạm: luôn có cả vị trí, giống UTCB
1. Ở MỌI sản phẩm (bảng trạm, bảng đọc hiểu GPS, thẻ trạm, thẻ CP giao việc, biểu đồ cung đường, course profile, tệp GPX, điểm trên My Maps), tên trạm viết đủ `CP4 - Giốc Rùng`: mã trạm, gạch ngang, địa danh. KHÔNG được chỉ ghi `CP4`.
2. Trạm chưa có tên địa danh: tra theo toạ độ, ghi tên đề xuất và báo Race Director; không để trống phần vị trí.
3. START và FINISH cũng ghi vị trí: `START - <địa danh>`, `FINISH - <địa danh>` (chung chỗ: `START / FINISH - <địa danh>`).

### Biểu tượng trạm trên My Maps: có chữ CP3, CP4…, không dùng chấm giống nhau
4. Mỗi bản đồ có lớp đường chạy và một lớp **Checkpoint** riêng. Mọi trạm của mọi cự ly một điểm (trạm đi qua nhiều lần vẫn một điểm), cộng START và FINISH. Toạ độ lấy từ tệp checkpoint bản mới nhất `<GIẢI><NĂM>_Checkpoint_v<n>.gpx`, không chấm tay; cách tuyến không quá 200 mét.
5. Tên điểm theo điểm 1 (`CP4 - Giốc Rùng`). Biểu tượng của điểm là **hình có chữ mã trạm** (`CP4`), mỗi trạm một hình riêng. CẤM để chấm hay ghim mặc định giống nhau cho mọi trạm.
6. Tạo hình bằng `scripts/tao_icon_checkpoint.py`: thẻ bo góc có chữ, mũi nhọn chỉ xuống đúng vị trí trạm, nền trong suốt. Màu và phông lấy theo vai trò từ bộ nhận diện của ĐÚNG giải (`kv_nap.py`, tệp `NhanDien_<MaGiai><Nam>`), không chép cứng mã màu. Lưu vào `Icon CP <GIẢI><NĂM>/` trong thư mục lớp Đường đua; không ghi đè, bản cũ vào Old.
7. Gắn hình lên từng điểm trên My Maps: bấm điểm → biểu tượng sơn (Kiểu) → Thêm biểu tượng → Biểu tượng tuỳ chỉnh → tải tệp PNG của đúng trạm đó. Làm cho đủ ba bản đồ. **CHƯA THỬ trên tài khoản của giải**: lần đầu làm phải kiểm trên một điểm trước. Không có mục biểu tượng tuỳ chỉnh thì dừng, báo Race Director, không thay bằng chấm màu.
8. Bật nhãn tên trạm trên lớp Checkpoint (Kiểu → Đặt nhãn theo tên) nếu chữ không đè lấp đường chạy; đè lấp thì tắt và ghi vào báo cáo.
9. Bản Public không ghi số điện thoại, tên chủ nhà, ghi chú nội bộ.
10. Kiểm trước khi báo xong: số điểm trên lớp Checkpoint = số trạm trong bảng trạm + START + FINISH; mỗi điểm tên đủ vị trí và có hình đúng mã (mở ngẫu nhiên 3 điểm, chụp ảnh màn hình một đoạn bản đồ). Ghi kết quả vào báo cáo.

### Tải phiên bản mới cho tệp GPX đã chia sẻ cho vận động viên

Thư mục "GPX UTCB" của chủ mkt@skypaths.vn. Tài khoản Chrome {{SKY_SEC:EMAIL_CHROME_TGD}} có quyền sửa, nên Claude tự làm được. Tài khoản kết nối Drive ceo@racejungle.com chỉ được xem.

Cách tay: chuột phải vào tệp → Thông tin về tệp → Quản lý phiên bản → Tải phiên bản mới lên.

Cách tự động bằng Claude in Chrome:

1. Mở `https://drive.google.com/drive/u/1/folders/1rdYkpEpjo38vDgjfn0nvt0iNC8bgiBB4`.
2. Chuột phải tệp → Thông tin về tệp → Quản lý phiên bản.
3. Chạy JavaScript để chặn hộp chọn tệp của máy. Ghi đè `HTMLInputElement.prototype.click` và `showPicker`: khi `type==='file'` thì gán `id`, thêm aria-label "rj tep phien ban moi", gắn vào `document.body` và `return`.
4. Tìm nút có chữ "phiên bản mới" (chuẩn hoá chữ bằng `normalize('NFC')`, vì Drive dùng dấu tách rời). Bấm nút bằng chuỗi sự kiện pointerdown, mousedown, pointerup, mouseup, click. Lệnh `.click()` đơn không chạy.
5. Dùng find tìm ô "rj tep phien ban moi" rồi gọi file_upload. Đường dẫn tệp phải nằm trong thư mục làm việc `/home/claude/...`; đường dẫn trên máy Mac hay `/mnt/user-data/outputs` bị từ chối.
6. Kiểm lại: hộp thoại phải hiện "Phiên bản hiện tại" là tên tệp mới, và kích thước tệp trên Drive bằng kích thước tệp gốc.

Không đổi tên, không xoá, không chuyển thư mục. Sau khi tải, Drive ghi loại tệp là XML nhưng tên vẫn đuôi .gpx.

Chỉ tải lại cự ly nào có nội dung khác bản đang chia sẻ. So từng tệp: điểm tuyến và điểm trạm.

## 6. Kết quả mẫu đã làm

Ultra Trail Cao Bằng 2026, bản 1 ngày 05/11/2026: `Documents/Claude/Projects/Race Jungle/RJ Product/11-2026-UTCB/11 UTCB/UTCB 2026/RJ P - Layer Course/`. Sổ tay bài học trong dự án: `claude/layer-course-so-tay-v1-20261105-...md`.