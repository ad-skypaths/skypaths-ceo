# sky-paths-quan-tri-giai (bản 1.0.1, 05/12/2026)

## Bản 1.0.1 (05/12/2026)
- Thêm luật Key Visual bắt buộc cho mọi tài liệu phát hành: sky-luat-lam-viec mục 13 (một nguồn duy nhất là bộ Key Visual "CHUAN" nạp qua sky-design-1-kv, chưa có bộ thì dừng xin DESIGN, cổng kiểm năm mục trước khi phát hành). Race Director thêm điểm soát 5.11; Business Director thêm vào mục 8 Luật chung; sổ tay thêm vào Luật chung cho mọi khối.

## Bản 1.0.0 (05/12/2026)
- Toàn bộ câu chữ tiếng Anh trong 58 skill đã đổi sang tiếng Việt, sát nghĩa và gọn. Giữ nguyên: mã chạy (lệnh, đường dẫn, tên trường, khoá), từ nghề quen dùng (checkpoint, DNF, KV, GPX, landing page, deploy, booth, bib, dropbag, token...), tên riêng, và nội dung tiếng Anh viết cho khách nước ngoài hoặc nhà tài trợ.
- Đổi tên cả 58 skill sang tiền tố `sky-`. Skill có tên tiếng Anh được đặt tên tiếng Việt, ví dụ `get-race-data` thành `sky-lay-du-lieu-he-quan-tri`, `rj-sponsor-proposal` thành `sky-ho-so-tai-tro`. Bảng đổi tên đầy đủ: `sky-luat-lam-viec/references/bang-doi-ten-skill-v1.json`. Các ghi chú phiên bản cũ bên dưới cũng đã ghi theo tên mới.
- Giữ nguyên tên thư mục trên máy Mac (ví dụ `RJ AI Skill/get-race-data/`, `00 He Thong Van Hanh (RD)/rj-course-maker/`), vì đó là thư mục thật, không phải tên skill.
- Khi cài: GỠ plugin bản cũ trước. Các task, lịch quét, bộ nhớ đang gọi tên skill cũ (ví dụ lịch gửi quà sinh nhật gọi `send-birth-gift-to-users`) phải sửa sang tên mới theo bảng đổi tên.


## Bản 0.4.3 (05/12/2026)
- Thông tin nhạy cảm không còn ghi thẳng trong skill. Số tài khoản, số điện thoại, email cá nhân, tên và ngày sinh người bị loại trừ, đường dẫn tệp khoá được thay bằng biến trỏ tới thư mục Sky's SEC: `{{SKY_SEC:<TÊN BIẾN>}}` và `{{SKY_SEC_DIR}}/<tệp>`. Luật ở `sky-luat-lam-viec` mục 12; tệp mẫu ở `sky-luat-lam-viec/references/sky_sec.example.json`.
- Hai tệp mã đọc giá trị từ `sky_sec.json`: `sky-cap-nhat-danh-sach-van-dong-vien/scripts/update_master.py` (danh sách loại trừ) và `sky-ho-so-tai-tro/assets/build_template.py` (số điện thoại liên hệ).
- Trước khi dùng bản này: đặt tệp `sky_sec.json` và các tệp khoá cũ (trước ở thư mục Duc's Sec) vào thư mục `~/Documents/Sky's SEC`.

Bản 0.4.2: phối hợp giữa các luồng. sky-luat-lam-viec thêm mục 11 (sổ tay là chuẩn; thư mục "00 Dieu phoi" gồm bảng trạng thái, hồ sơ luồng, yêu cầu liên khối, bảng số chung; đọc chéo được đọc không được sửa). sky-race-director thêm điểm 4.14 (Race Director giữ thư mục điều phối, đọc yêu cầu liên khối, đổi thành lệnh). Sổ tay thêm mục "Phối hợp giữa các luồng". sky-tao-du-an-giai: tạo thư mục điều phối khi mở giải; lời mở dạy o giữ hồ sơ và đọc chéo.

Bản 0.4.1: skill sky-tao-du-an-giai thêm mục 6 "Mở luồng theo mẫu CPJP2026": tên luồng chép đúng khuôn dự án CPJP2026; mỗi luồng đúng skill; 22 luồng khối được dạy vai orchestrator ("o"); mỗi giải gắn đúng thư mục anh đã tạo. Thêm tệp references/prompt-mo-luong-theo-mau-cpjp2026.md (câu lệnh dán vào ứng dụng Claude trên máy Mac). Script tao_lenh_trinh_duyet.py nhận thêm --thu-muc và tự thêm đoạn dạy vai "o".

Bản 0.4.0: đổi tên plugin từ "race-jungle-van-hanh-giai" thành "sky-paths-quan-tri-giai". Nội dung 58 skill giữ nguyên. Khi cài: GỠ plugin tên cũ trước, rồi mới cài plugin này, để không có hai bộ skill trùng nhau. Task nào gọi skill bằng tên ngắn (ví dụ sky-race-director) vẫn chạy như cũ.

58 skill: 56 skill anh Đức đã tải lên tài khoản (rj-*, create-*, send-*, sky-lay-du-lieu-he-quan-tri, sky-quan-tri-dai-ly, sky-xuat-vat, sky-gom-drive-to-chuc, sky-tao-tro-ly, sky-quang-cao-carousel-meta, sky-cap-nhat-danh-sach-van-dong-vien) + hai skill `sky-tao-du-an-giai` và `sky-kiem-ket-noi-may-moi`.

Bản 0.3.1: sửa mô tả skill sky-tao-du-an-giai để qua kiểm tra khi cài (bỏ dấu ngoặc nhọn).

Bản 0.3.0: thêm skill sky-kiem-ket-noi-may-moi (cài xong gõ "kiểm kết nối" để biết còn thiếu kết nối gì); cập nhật sky-business-director bản 2.0 (6 khối, có Marketing) và các skill đã sửa tới 04/12/2026.

Bản 0.2.0: thêm sky-sale-orches, sky-account-orches (không còn skill nào "chưa có"); thêm khối Marketing dưới Business Director; skill tạo project tạo 25 ô.

## Dùng thử việc tạo project
Ở task Race Director hoặc Business Director, gõ: "Tạo project cho giải <tên giải>, mã <MÃ>". Claude gọi `sky-tao-du-an-giai`, hỏi các thông tin còn thiếu, soạn tài liệu, tạo project và 25 task qua Claude in Chrome.

## Cần bật ở tài khoản mới
Claude in Chrome (đã đăng nhập claude.ai), máy tính qua ứng dụng Claude (thư mục Documents/Claude/Projects/Race Jungle), Gmail, Google Drive/Docs/Sheets, Claude Docs, bộ nhớ.

## Lưu ý
- Từ bản 0.4.3, số tài khoản và thông tin nhạy cảm không ghi trong skill mà đọc từ thư mục Sky's SEC (xem `sky-luat-lam-viec` mục 12).
- Các lịch quét tự động không đi theo gói; tạo lại ở tài khoản mới.
