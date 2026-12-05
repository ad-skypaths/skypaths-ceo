---
name: "sky-itra-utmb"
description: "Đăng ký giải Race Jungle / Sky Paths lên UTMB Index và ITRA, gắn GPX vào từng cự ly, và tải kết quả sau giải. Dùng khi mở giải mới, có GPX mới, hoặc giải vừa chạy xong."
---

# Đăng ký giải và tải kết quả lên UTMB Index và ITRA

Dựng từ Ultra Trail Cao Bằng 2026 (30/11 – 01/12/2026). Đứng tên ban tổ chức: Công ty Cổ phần Sky Paths. Phí hội viên ITRA đã đóng.

## 0. Luật
- Mở giải là tự vào tạo trên cả hai trang, không đợi hỏi. Có GPX mới nhất thì cập nhật luôn.
- Không gõ mật khẩu. Hết phiên đăng nhập (ITRA chuyển sang `/Account/Login?error=SessionExpired`) thì nhờ anh Đức đăng nhập lại.
- Hộp thông báo của trang ("GPX File Uploaded", "Results Published"...) trợ lý tự bấm, không chờ.
- Trước khi bấm gì trên ITRA: ghi đè `window.alert` để không treo trang, và ghi đè `window.confirm` trả về **false** — trong danh sách GPX, biểu tượng thùng rác cạnh mỗi tệp là nút XOÁ có hỏi xác nhận.
- Không viết tắt khi báo anh Đức. Đóng thẻ Chrome khi xong.

## 1. UTMB Index — https://dashboard.utmb.world/events/all
- Gia hạn giải năm mới: `/events/<id>/duplicate` (chọn năm, ngày dạng dd/mm/yyyy) → chấp nhận điều lệ → Save → `/events/<id>/<năm>/updateAfterDuplicate` chọn "everythingChanged", điền tên cự ly, km, leo, xuống, độ cao lớn nhất, nơi xuất phát, nơi về đích.
- Mã đã có: Ultra Trail Cao Bằng = 14924, Cúc Phương Jungle Paths = 14062.

## 2. ITRA — https://itra.run/Organizers/ManageEvents
- Tạo sự kiện "Create New Event" → từng cự ly ở `/Organizers/CreateRace/<eventId>/<năm>`. Phải điền vĩ độ, kinh độ điểm đích (điền lại sau khi chọn vùng). Tên thành phố không có dấu phẩy.
- Mã đã có: Ultra Trail Cao Bằng = 29763, Cúc Phương Jungle Paths = 29765.
- GPX nặng làm treo trang: làm bản nhẹ (mỗi 5 m một điểm), đuôi `_ITRA.gpx`.

### 2b. GẮN GPX VÀO TỪNG CỰ LY (bước hay sót — lỗi 30/11/2026)
Tải tệp vào thư viện CHƯA đủ; trang công khai vẫn báo "The race course has not been uploaded by the organizer!". Với từng cự ly ở `/Organizers/ManageEvents/<eventId>/<năm>`:
1. Bấm "Upload GPX" của cự ly đó.
2. Bấm THẬT (chuột) vào "Stage 1" → "VALIDATE".
3. Bấm THẬT vào nút tròn "Assign/Upload new GPX file" (bấm bằng mã không bật cờ → báo "Please select a file").
4. Chọn tệp trong "ITRA file list" (hoặc "UPLOAD A NEW GPX FILE" → chọn tệp → Upload). Kiểm dòng đang chọn đúng tên tệp.
5. Bấm "VALIDATE" → thấy "The evaluation request has been sent to ITRA" là đã gắn.
6. Mở trang công khai `/Races/RaceCourse/<tên>/<năm>/<raceId>` kiểm tra. ITRA có thể mất tới 15 ngày làm việc để chấm; hẹn lượt kiểm lại sau 1–2 ngày.

Tọa độ màn hình: vị trí trả về từ `getBoundingClientRect()` phải nhân `1316 / window.innerWidth`.

## 3. Tải kết quả sau giải
### 3a. Lấy dữ liệu
- Timing Connect: `https://www.timingconnect.com/organizer/event/<MÃ>/runner_list`, đọc `runner_list_datatable` (`length=-1`) bằng fetch bất đồng bộ (gán `window.__rows`, đọc lại sau vài giây — gọi đồng bộ hay quá thời gian).
- Ngày sinh: skill sky-lay-du-lieu-he-quan-tri trên máy anh Đức (tệp mật khẩu nằm ở thư mục `RJ App/RJ AI Skill/get-race-data/references/` trên Shared Drive), ghép theo tên bỏ dấu + cự ly; trùng tên thì chọn ngày sinh khớp tuổi bên Timing.
- Bỏ: số đeo SWEEP, PACER; người không xuất phát; số đeo mang tên giải thay vì tên người (báo anh Đức).
- Ngày sinh lệch tuổi hoặc thiếu: UTMB ghi 01/01 năm suy từ tuổi, ITRA chỉ ghi năm — báo anh Đức danh sách.
- Một người hai số đeo: giữ số về nhanh hơn (anh Đức chốt 30/11/2026).

### 3b. UTMB (một tệp .xlsx mỗi cự ly, một trang tính)
Cột: Ranking | Time | Last Name | First Name | Birthdate | Gender | Nationality | Bib Number | Team. Xếp hạng chung nam nữ theo thời gian súng, HH:MM:SS; người bỏ cuộc, bị loại ghi DNF ở cuối, không thời gian. Ngày sinh YYYY-MM-DD. Quốc tịch mã Olympic 3 chữ. Tên người Việt: Last = họ (chữ đầu), First = phần còn lại; người nước ngoài: Last = chữ cuối.
Tải: trang `/events/<id>/races/<năm>`, ô tệp ẩn "Upload results" mỗi cự ly (mã tham chiếu đổi sau mỗi lần tải — tìm lại). Thấy "Results sent / Waiting validation" là xong. UTMB không có cự ly dưới 20 km thì không tải.

### 3c. ITRA (mẫu `https://itra.run/Templates/ITRA-RaceResultsTemplate.xlsx`)
Cột giữ nguyên: Ranking | Time | Family Name | First Name | Gender | Birthdate | Nationality | ITRA ID | Bib number | City | Team. Ngày sinh cho phép chỉ ghi năm. Không đưa cự ly 5KM.
Tải: "Upload Result File" của cự ly → ô `#raceresultsfile` (gắn aria-label rồi tìm) → Upload → xem trước → "Validate Results" → "Results Published!". ITRA chặn khi một người có hai dòng.

## 4. Báo lại
Bảng từng cự ly: số về đích, số bỏ cuộc, trạng thái trên mỗi trang; danh sách ngày sinh tự xử lý; đường dẫn trang công khai ITRA `/Races/RaceDetails/<raceId>`; thư mục tệp (bản _v1, _v2…, không ghi đè).

## 5. Danh sách kiểm mỗi giải
- [ ] Tạo giải + từng cự ly trên UTMB
- [ ] Tạo giải + từng cự ly trên ITRA
- [ ] Gắn GPX vào TỪNG cự ly trên ITRA (mục 2b) và kiểm trang công khai
- [ ] Có GPX mới: tải lên và gắn lại
- [ ] Sau giải: tải kết quả UTMB (từ 20 km) và ITRA (trừ 5KM)
- [ ] 1–2 ngày sau: kiểm bản đồ đường chạy và điểm ITRA đã hiện chưa