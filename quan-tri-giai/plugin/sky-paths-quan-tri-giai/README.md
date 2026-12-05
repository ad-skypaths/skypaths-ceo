# sky-paths-quan-tri-giai (bản 0.4.3, 05/12/2026)

## Bản 0.4.3 (05/12/2026)
- Thông tin nhạy cảm không còn ghi thẳng trong skill. Số tài khoản, số điện thoại, email cá nhân, tên và ngày sinh người bị loại trừ, đường dẫn tệp khoá được thay bằng biến trỏ tới thư mục Sky's SEC: `{{SKY_SEC:<TÊN BIẾN>}}` và `{{SKY_SEC_DIR}}/<tệp>`. Luật ở `rj-luat-lam-viec` mục 12; tệp mẫu ở `rj-luat-lam-viec/references/sky_sec.example.json`.
- Hai tệp mã đọc giá trị từ `sky_sec.json`: `update-master-race-data/scripts/update_master.py` (danh sách loại trừ) và `rj-sponsor-proposal/assets/build_template.py` (số điện thoại liên hệ).
- Trước khi dùng bản này: đặt tệp `sky_sec.json` và các tệp khoá cũ (trước ở thư mục Duc's Sec) vào thư mục `~/Documents/Sky's SEC`.

Bản 0.4.2: phối hợp giữa các luồng. rj-luat-lam-viec thêm mục 11 (sổ tay là chuẩn; thư mục "00 Dieu phoi" gồm bảng trạng thái, hồ sơ luồng, yêu cầu liên khối, bảng số chung; đọc chéo được đọc không được sửa). rj-race-director thêm điểm 4.14 (Race Director giữ thư mục điều phối, đọc yêu cầu liên khối, đổi thành lệnh). Sổ tay thêm mục "Phối hợp giữa các luồng". rj-tao-du-an-giai: tạo thư mục điều phối khi mở giải; lời mở dạy o giữ hồ sơ và đọc chéo.

Bản 0.4.1: skill rj-tao-du-an-giai thêm mục 6 "Mở luồng theo mẫu CPJP2026": tên luồng chép đúng khuôn dự án CPJP2026; mỗi luồng đúng skill; 22 luồng khối được dạy vai orchestrator ("o"); mỗi giải gắn đúng thư mục anh đã tạo. Thêm tệp references/prompt-mo-luong-theo-mau-cpjp2026.md (câu lệnh dán vào ứng dụng Claude trên máy Mac). Script tao_lenh_trinh_duyet.py nhận thêm --thu-muc và tự thêm đoạn dạy vai "o".

Bản 0.4.0: đổi tên plugin từ "race-jungle-van-hanh-giai" thành "sky-paths-quan-tri-giai". Nội dung 58 skill giữ nguyên. Khi cài: GỠ plugin tên cũ trước, rồi mới cài plugin này, để không có hai bộ skill trùng nhau. Task nào gọi skill bằng tên ngắn (ví dụ rj-race-director) vẫn chạy như cũ.

58 skill: 56 skill anh Đức đã tải lên tài khoản (rj-*, create-*, send-*, get-race-data, manage-agencies, sky-xuat-vat, org-shared-drive, tao-tro-ly, set-metaad-carousel, update-master-race-data) + hai skill `rj-tao-du-an-giai` và `rj-kiem-ket-noi-may-moi`.

Bản 0.3.1: sửa mô tả skill rj-tao-du-an-giai để qua kiểm tra khi cài (bỏ dấu ngoặc nhọn).

Bản 0.3.0: thêm skill rj-kiem-ket-noi-may-moi (cài xong gõ "kiểm kết nối" để biết còn thiếu kết nối gì); cập nhật rj-business-director bản 2.0 (6 khối, có Marketing) và các skill đã sửa tới 04/12/2026.

Bản 0.2.0: thêm rj-sale-orches, rj-account-orches (không còn skill nào "chưa có"); thêm khối Marketing dưới Business Director; skill tạo project tạo 25 ô.

## Dùng thử việc tạo project
Ở task Race Director hoặc Business Director, gõ: "Tạo project cho giải <tên giải>, mã <MÃ>". Claude gọi `rj-tao-du-an-giai`, hỏi các thông tin còn thiếu, soạn tài liệu, tạo project và 25 task qua Claude in Chrome.

## Cần bật ở tài khoản mới
Claude in Chrome (đã đăng nhập claude.ai), máy tính qua ứng dụng Claude (thư mục Documents/Claude/Projects/Race Jungle), Gmail, Google Drive/Docs/Sheets, Claude Docs, bộ nhớ.

## Lưu ý
- Một số skill (sky-xuat-vat, rj-support-hop-thu, rj-doi-soat-dai-ly, rj-quan-ly-doi-soat-cong) có ghi số tài khoản nhận tiền của công ty, đúng như bản đang dùng.
- Các lịch quét tự động không đi theo gói; tạo lại ở tài khoản mới.
