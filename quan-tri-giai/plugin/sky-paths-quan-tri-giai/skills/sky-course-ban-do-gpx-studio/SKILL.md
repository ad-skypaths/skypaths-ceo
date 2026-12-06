---
name: "sky-course-ban-do-gpx-studio"
description: "Làm bản đồ cung đường và tệp GPS giải chạy Race Jungle bằng gpx.studio/app cùng các script đọc, ghép GPS. Dùng khi vẽ, sửa, ghép, cắt tuyến, gắn checkpoint, tính độ cao leo, dựng hoặc cập nhật bản đồ My Maps (bắt buộc có lớp checkpoint có tên)."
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
4. **Ghép**: một tuyến, một đoạn liền, độ cao từng điểm; điểm START (cờ xanh), các CP (cờ xanh dương), FINISH (cờ đỏ). Tên điểm thống nhất dạng `CP1 - Bồng Sơn`. Phần mô tả của điểm ghi `Km x | Cao y m | D+ | D-`.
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
   - Kiểm lại lớp checkpoint có tên theo mục 5B; trạm dời chỗ thì dời điểm, giữ tên.
   - Thay lớp đường: xoá lớp cũ → Thêm lớp → Nhập từ tệp KMZ đã đưa lên Drive. Lệnh "Nhập lại → Thay thế" lỗi với lớp tạo từ KML.
   - Đổi tên lớp "Đường chạy 160KM" và đổi màu đỏ trên Public và Đánh dấu đường.
   - Sửa số ki lô mét trong mô tả các trạm và các biển chỉ đường bằng JavaScript, mỗi lần khoảng 4 điểm.

## 5B. Hồ sơ đường chạy trên My Maps: BẮT BUỘC có checkpoint có tên (chủ giải chốt 06/12/2026)

Mẫu: các bản đồ Prepare và Public của Ultra Trail Cao Bằng. Áp cho cả ba bản đồ của mỗi giải: **Prepare** (nội bộ), **Public** (công khai), **Đánh dấu đường**.

1. Mỗi bản đồ có lớp đường chạy (mỗi cự ly một lớp hoặc một nét, đặt tên theo cự ly) VÀ một lớp **Checkpoint** riêng. Không có lớp Checkpoint thì bản đồ CHƯA đạt, không gửi đường dẫn ra ngoài.
2. Mọi trạm của mọi cự ly đều phải có điểm trên lớp Checkpoint, kể cả trạm riêng của cự ly ngắn và trạm đi qua nhiều lần (một điểm cho một trạm). Thêm điểm **START** và **FINISH**; xuất phát và về đích chung chỗ thì một điểm tên `START / FINISH`.
3. **Tên điểm chỉ ghi mã trạm**: `CP1`, `CP2`, `CP4`… (trạm riêng cự ly ngắn giữ mã của nó, ví dụ `CP1.1`). Không để tên mặc định như "Điểm 1", "Untitled", tên tệp hay toạ độ. Phần mô tả không bắt buộc.
4. Toạ độ điểm lấy từ tệp checkpoint bản mới nhất `<GIẢI><NĂM>_Checkpoint_v<n>.gpx`, không chấm tay trên bản đồ. Điểm phải cách tuyến không quá 200 mét.
5. Nhập nhanh: đưa tệp checkpoint (GPX hoặc KML) vào lớp Checkpoint bằng Nhập; nhập xong soát tên từng điểm đúng mã trạm, sửa tên nào sai.
6. Bản Public không ghi số điện thoại, tên chủ nhà hay ghi chú nội bộ trên điểm.
7. Kiểm trước khi báo xong: đếm số điểm trên lớp Checkpoint bằng số trạm trong bảng trạm cộng START và FINISH; mở ngẫu nhiên vài điểm xem tên đúng mã. Ghi kết quả đếm vào báo cáo.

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