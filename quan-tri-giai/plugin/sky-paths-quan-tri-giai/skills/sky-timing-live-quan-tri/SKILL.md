---
name: "sky-timing-live-quan-tri"
description: "Khối Tính giờ vận hành trang Live quản trị trong ngày đua: lấy dữ liệu Timing Connect bằng Chrome mỗi 60 phút, đăng lên artifact, cảnh báo an toàn, soát kết quả ghi tay, đối chiếu ảnh Zalo trạm, ghi DNF, báo SOS."
---

# Trang Live quản trị ngày đua (khối Tính giờ)

Dựng từ Ultra Trail Cao Bằng 2026 (UTCB2026), 27–29/11/2026. Dùng lại cho mọi giải Race Jungle / Sky Paths có đơn vị tính giờ Running Connect (hệ thống Timing Connect).

Chữ dùng: DNF = bỏ cuộc · DNS = không xuất phát · DSQ = bị loại · giờ COT = giờ đóng trạm đối với vận động viên, tính theo giờ RỜI trạm · SOS = đường dây an toàn, y tế của giải.

## 0. Luật
- Không viết tắt khi báo anh Đức; giải thích chữ tắt ở lần đầu.
- Mọi tin gửi ra ngoài (SMS, Zalo, Running Connect) chỉ gửi khi anh Đức bảo "gửi". Dòng đầu tin: `[Trợ lý khối Tính giờ của anh Đức]`.
- Trang Live chứa số điện thoại vận động viên: để riêng tư, chỉ chia theo tên người (Hùng, Huệ Chi, Sơn), không mở công khai.
- Tệp tài khoản Running Connect (`4 Timing/Running Connect Account_<ngày>_v<n>.md`) có mật khẩu: không chép vào dự án, bộ nhớ, tin nhắn. Không tự đăng nhập lại; Chrome đã đăng nhập sẵn.
- Hạn chế sửa dữ liệu trên Timing Connect (Running Connect yêu cầu). Chỉ sửa khi anh Đức bảo, và báo lại ngay việc đã sửa.
- Đóng tab Chrome sau mỗi việc.

## 1. Lấy dữ liệu từ Timing Connect (Chrome)
1. Chrome tab mới → `https://www.timingconnect.com/organizer/event/<MÃ GIẢI>/runner_list`, đợi 3 giây.
2. Chạy mã `xuat_running_connect_<ngày>_v<n>.js` (lưu trong `4 Timing/8 Live theo doi van dong vien/`) bằng công cụ chạy JavaScript trên trang. Mã:
   - lấy địa chỉ `runner_list_datatable` từ `performance.getEntriesByType('resource')`, đổi `length=-1` để lấy toàn bộ;
   - đọc `/organizer/event/<MÃ>/checkpoint/manage`, thay `&quot;` rồi dùng biểu thức `{"id":…,"code":…,"event_category_id":…,"accu_distance":…}` để có bảng mã trạm → tên trạm, cự ly, km;
   - xác định cự ly của từng nhóm trạm bằng km của trạm `F` (đích);
   - mỗi vận động viên: số đeo, tên, cự ly, giới, tuổi, nhóm tuổi, `status`, `status_text`, `reason`, điện thoại, điện thoại khẩn cấp, thư, quốc gia, đội, và `cp_time` tách thành [mã trạm, giờ] (dạng `idTrạm|giây|giây|YYYY-MM-DD HH:MM:SS|pace|CF`, nối bằng dấu phẩy);
   - KHÔNG lấy số căn cước, hộ chiếu, địa chỉ;
   - tải về `~/Downloads/<MÃ>_rc_export_<số>.json` bằng thẻ `<a download>`.
3. Đưa tệp mới nhất vào khu làm việc (`device_stage_files` đường dẫn `~/Downloads/…`), chép thành `live_rc.json`.
4. `get_artifact` lấy phiên bản đang chạy → `publish_files` CHỈ tệp `live_rc.json` (giữ `index.html`, `data.json`).
5. Soát kết quả ghi tay (mục 9).
6. Hẹn lượt sau bằng `send_later` 60 phút, nội dung tự đủ (đường dẫn quy trình, mã định danh artifact, ca cũ đã báo). Dừng sau giờ đóng đích cự ly dài nhất hoặc khi anh Đức bảo dừng.
7. Báo ngắn: giờ lấy, số vận động viên, số lượt đọc (so lượt trước), CHỈ ca khẩn MỚI và dòng ghi tay nghi nhầm.

Nếu Chrome mất kết nối: thử lại một lần; không được thì báo anh Đức kiểm máy, Chrome; vẫn đăng được bản đã lấy trước đó.

## 2. Trang Live (artifact)
Cấu trúc tệp: `index.html` (mã), `data.json` (cung đường từ bảng trạm + GPX, xem công cụ `tao_du_lieu_cung_duong.py`), `live_rc.json` (dữ liệu Running Connect, thay mỗi lượt). Trang tự tải lại `live_rc.json` mỗi 5 phút, báo đỏ khi dữ liệu cũ hơn 75 phút.

Đổi mã trạm Running Connect sang bảng trạm của giải:
- `S-…` = xuất phát (bỏ qua, giờ xuất phát lấy theo lịch).
- `F` = đích. `PRE-FINISH` = điểm trước đích (chèn vào bảng trạm trước đích, km = tổng km − (km F − km PRE-FINISH)).
- `CP1-1` = CP1 lượt 2 (đuôi `-n` = lượt n+1).
- Trạm có máy đo của từng cự ly lấy theo danh sách trạm thật của Running Connect, không theo giả định.
- Trạng thái: `dropped` + `DNS` → DNS; `dropped`/DNF/withdraw → DNF; DQ/DSQ → DSQ.
- Số đeo `SWEEP…`, `PACER…` là người quét cuối, người dẫn tốc độ: không xếp hạng, không cảnh báo, chấm màu đen.

Điện thoại: `84XXXXXXXXX` → `0XXXXXXXXX`; 9 chữ số → thêm `0`; `9.99E+…`, `#NAME?` là số hỏng do Excel ở tệp gốc → ghi "số lỗi".

## 3. Luật cảnh báo an toàn (bảng đầu trang, gộp mọi cự ly)
- KHẨN: đang ở sau người quét cuối (người quét cuối đã có lượt đọc ở trạm xa hơn trạm cuối của vận động viên).
- KHẨN: quá giờ đóng đích mà chưa về, chưa báo bỏ cuộc.
- KHẨN / CẢNH BÁO: quá lâu chưa tới trạm có máy đo kế tiếp — cảnh báo khi thời gian đã đi > km còn lại ÷ tốc độ × 1,7 + 0,5 giờ; khẩn khi > × 2,5 + 1 giờ. Tốc độ = tốc độ chặng vừa qua, giới hạn 2–18 km/giờ.
- CẢNH BÁO: qua trạm sau giờ COT.
- CẢNH BÁO: thiếu lượt đọc ở một trạm có máy đo trong khi đã có lượt đọc ở trạm sau (máy không đọc được hoặc đi tắt).
- THEO DÕI: bỏ cuộc, bị loại, kèm lý do.
- KHẨN: có trong bảng trả lời mẫu đăng ký DNF mà trên Running Connect vẫn "đang chạy" → nhờ Running Connect ghi DNF; "Cách về = xe Ban Tổ chức" mà chưa có xe → báo y tế.

Mỗi lượt cập nhật PHẢI đọc bảng trả lời mẫu DNF (bảng tính Google Sheet mã `11SWyeLRGk8vFYpu0Y8KMJIioSBTPPB_WFiad_COP6U0`, xem skill sky-bao-cao-an-toan-dnf mục 1.0), đối chiếu số đeo theo tên và cự ly vì người chạy hay ghi nhầm dải số (9154 thay 8154).
Mỗi dòng có số điện thoại, số khẩn cấp (bấm gọi được), ô "Đã xử lý" (chỉ lưu ở trình duyệt người bấm).

## 4. Ước tính giờ tới trạm không có máy đo (ví dụ M7)
Dùng ki-lô-mét nỗ lực (km + độ leo ÷ 100, trường `km_e_cong_don` trong bảng trạm). Tốc độ nỗ lực = (km nỗ lực chặng vừa qua) ÷ giờ; giảm 10% khi chạy đêm; báo khoảng giữa tốc độ chặng cuối và tốc độ trung bình. Kiểm phiên bản tuyến mới nhất (km trạm có thể lệch).

## 5. Nhóm Zalo các trạm
- Zalo cá nhân Đặng Đức trên Chrome (`https://chat.zalo.me`), lọc theo thẻ phân loại `CHECKPOINT.<GIẢI>` để có đủ nhóm trạm.
- Tìm nhóm bằng JavaScript: so tên đã bỏ dấu, bỏ ký tự đặc biệt (chữ trên trang và chữ gõ vào có thể khác chuẩn mã Unicode, so thẳng sẽ trượt). Sau khi bấm, kiểm tên ở đầu khung trò chuyện khớp rồi mới gõ — mã ném lỗi nếu không khớp để dừng chuỗi thao tác.
- Gửi: bấm ô soạn tin, gõ, Enter; xuống dòng dùng Shift+Enter.
- Đọc ảnh số đeo: mở bảng bên phải → "Xem tất cả" Ảnh/Video, phóng to từng 3–4 hàng ảnh để đọc số. Đối chiếu với lượt đọc chip: ảnh có mà chip không có = máy bỏ sót; chip có mà ảnh không có = trạm chưa chụp.
- Lời nhắn mẫu cho trạm: "Nhờ trạm: TẤT CẢ vận động viên đi qua trạm đều phải chụp ảnh thấy rõ số đeo và gửi ngay vào nhóm này, kể cả khi máy đã quét."
- Tin DNF thường do y tế (Sơn) báo trong nhóm trạm: đọc chữ trước, rồi xem ảnh để xác nhận số đeo. Luôn đối chiếu thêm bảng trả lời mẫu đăng ký DNF.

## 6. Báo SOS bằng SMS
Dùng công cụ gửi tin của ứng dụng Tin nhắn trên Mac (`Read_and_Send_iMessages__send_imessage`, số dạng +84…). Có thể gửi thành iMessage thay SMS — nhắc anh Đức xem đã tới chưa. Nội dung: số đeo, tên, cự ly, vấn đề, số điện thoại, số người thân; câu cuối nhờ báo lại kết quả gọi.

## 7. Ghi DNF trên Timing Connect (chỉ khi anh Đức bảo)
Trang Organizer → `<MÃ>` → Manual Check-in / DNF. Action = DNF, Checkpoint, BIB, Reason (không dấu), bấm "Add DNF" → thông báo "Add Success". Kiểm lại bằng `runner_list_datatable` (status `dropped`, status_text `DNF`).

BẪY ĐÃ GẶP (28/11/2026): hệ thống tự thêm một lượt ghi qua trạm ở trạm đã chọn, giờ = lúc bấm. Chọn trạm vận động viên đã qua sẽ sinh lượt "lượt 2" sai (8091 bị thêm CP1-1 lúc 00:10:51). Trước khi ghi DNF: hỏi Running Connect cách ghi không sinh lượt đọc, hoặc nhờ họ ghi; nếu đã sinh lượt sai thì báo ngay và nhờ họ xoá, không tự xoá.

## 8. Lỗi đã biết của trang Live (bản 25/11)
- Ô cột tên "Giới" có thể bị nhận nhầm là cột giờ khi nhập tay tệp tiếng Việt kiểu mỗi lượt đọc một dòng.
- Ô số kiểu Excel ≥ 1 luôn hiểu là ngày tuyệt đối.
Đường nhập từ `live_rc.json` không bị hai lỗi này.

## 9. Soát kết quả người khác điền tay trước khi Running Connect chốt (anh Đức giao 28/11/2026)
Người ở trạm, tổ tính giờ có thể ghi tay nhầm. Mỗi lượt cập nhật:
1. Mở trang Manual Check-in / DNF, lấy toàn bộ Checkpoint Log các dòng ghi TAY (Action DNF, DQ, DNS, và lượt ghi qua trạm bằng tay). Lưu vào tệp `Nhat ky ghi tay Running Connect_<ngày>.md` trong `4 Timing/8 Live theo doi van dong vien/` (thêm dòng mới, không ghi đè) — để nhớ toàn bộ kết quả người ta đã điền.
2. Đối chiếu từng dòng:
   - số đeo có đúng cự ly đi qua trạm đó không;
   - tên khớp số đeo (gõ nhầm chữ số như 8019 / 8091);
   - DNF mà sau đó vẫn có lượt đọc ở trạm sau;
   - lượt ghi qua trạm bằng tay ở trạm người đó chưa thể tới (tốc độ phi lý so với chặng trước);
   - giờ ghi lệch giờ báo trong nhóm Zalo trạm;
   - có tin báo hoặc ảnh số đeo trong nhóm Zalo trạm xác nhận không.
3. Báo anh Đức các dòng nghi điền nhầm. Không tự sửa trên Running Connect.
3b. Khi có người ghi nhầm (kể cả số đeo sai trong mẫu DNF): gửi cảnh báo NGAY vào cả nhóm tính giờ (`Utcb: Tính giờ Cổng Đích`) và nhóm Running Connect (`UTCB, UTHG x RunningConnect`) theo mẫu "CẢNH BÁO GHI NHẦM" ở skill sky-bao-cao-an-toan-dnf mục 5b (luật anh Đức 28/11/2026, đã cho phép gửi sẵn).
4. Trước khi Running Connect chốt kết quả từng cự ly: rà nhóm dẫn đầu mỗi cự ly (đủ lượt đọc trạm bắt buộc, thời gian chặng hợp lý, ảnh ở trạm), lập danh sách nghi vấn gửi anh Đức và Huệ Chi (trọng tài trưởng) khi anh Đức bảo gửi.