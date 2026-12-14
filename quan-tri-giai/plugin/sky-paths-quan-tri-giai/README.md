# sky-paths-quan-tri-giai (bản 1.2.3, 14/12/2026)

Từ bản 1.1.0, plugin do phiên **[DẠY AI] HỆ THỐNG** giữ và sửa (chủ kho giao ngày 05/12/2026).

## Bản 1.2.3 (14/12/2026) — mọi tệp lưu đúng chỗ trên Shared Drive
- Chủ giải chốt: tất cả tệp và tài liệu phải đưa vào đúng chỗ trên Shared Drive của 1@ultratrail.vn; giữ tên thư mục như hiện có.
- Mới: `sky-luat-lam-viec/references/ban-do-shared-drive.md` (bảng chỗ để theo loại việc). Luật chung mục 4 thêm dòng; `sky-race-director` mục 6 điểm 0; `sky-business-director` mục 8; Sổ tay vận hành dòng Google Drive.

## Bản 1.2.2 (10/12/2026) — cấm luồng giải tự sửa plugin
- Chủ giải chốt: "từ nay CẤM các giải tự ý đụng vào Plugin trừ luồng DẠY AI". Chỉ các phiên [DẠY AI] (QUẢN TRỊ GIẢI, HỆ THỐNG) được sửa, đóng gói, phát hành.
- `sky-luat-lam-viec` mục 14: thêm điểm 0 (cấm), điểm 1 chỉ phiên [DẠY AI] ra bản, điểm 4 thêm cách luồng giải ghi đề xuất.
- `sky-dong-goi-plugin`: thêm mục chặn luồng giải đóng gói plugin này.

## Bản 1.2.1 (10/12/2026) — gộp mọi nhánh về một bản
- Lý do: có ba bản vênh nhau cùng số: 1.1.9 ở nhánh chính; 1.1.10 do luồng UTHG2027 (Đường đua, Giám đốc kinh doanh) dựng trên 1.1.8 và đã cài trên claude.ai; 1.1.10 do phiên HỆ THỐNG dựng trên 1.1.9. Chủ giải yêu cầu gộp tất cả skill các luồng đã làm thành một bản mới nhất, số 1.2.1.
- Bản 1.2.1 có đủ: phần sổ tay 35–40 trang và số thẻ theo giải (1.1.9 nhánh chính); Haravan và CRM qua API, `sky_khoa.py`, `sky-haravan-api`, `sky-crm-skypaths` (HỆ THỐNG); `sky-dang-ban-bib-haravan`, `sky-sua-trang-ban-ve-haravan`, `sky-zalo` 1.2, gpx.studio mục 4B và 4C, đường dẫn mua vé skypaths.vn (luồng UTHG2027).
- Không đổi nội dung skill nào ngoài việc gộp. Số skill: 61.
- Hai skill Haravan cùng tồn tại: `sky-haravan-api` (qua API, khi đã có khoá) và `sky-sua-trang-ban-ve-haravan` / `sky-dang-ban-bib-haravan` (qua trang quản trị). Khi đã có khoá API, ưu tiên API; chưa có khoá thì làm qua trang quản trị.

## Bản 1.1.10 nhánh HỆ THỐNG (07/12/2026) — Haravan và CRM qua API, một chỗ lấy khoá
Chủ giải hỏi: "Tại sao các ô không sử dụng API để nối và làm Haravan, kiểm tra xem bọn nó đang tắc chỗ nào? Ngoài ra, tôi cần kết nối cả CRM." Chỗ tắc tìm được: token Haravan chưa lưu; script hệ quản trị đọc mật khẩu ở tệp nằm trong plugin (bị gỡ khi đóng gói) thay vì Sky's SEC; hai script ghi cứng đường dẫn máy Mac cũ; luật "chỉ chạy trên máy Mac" đã cũ.
- Mới: `sky-luat-lam-viec/scripts/sky_khoa.py`, một chỗ lấy khoá cho mọi script: biến môi trường → Keychain máy Mac (`luu-key.sh`) → tệp Sky's SEC. Lệnh `kiem` chỉ báo CÓ hay CHƯA CÓ. Luật mục 12 thêm bảng tên khoá.
- Skill mới `sky-haravan-api`: đọc sản phẩm, mã, đơn, khách; tạo, bật, tắt, xoá mã; sửa sản phẩm. Việc ghi mặc định chỉ xem trước.
- Skill mới `sky-crm-skypaths`: CRM Sky Paths admin.skypaths.vn (cùng nền với admin.racejungle.com).
- `get_race_data.py`, `agency_admin.py`: lấy khoá qua `sky_khoa.py`; tự chọn tài khoản theo máy chủ đang trỏ (Race Jungle hay Sky Paths).
- `make_discount.py`, `create_registration.py`: bỏ đường dẫn máy Mac cũ ghi cứng; sửa lỗi `make_discount.py --help` bị dừng.
- Bỏ luật "không chạy trên máy ảo đám mây" ở các skill gọi admin.racejungle.com (07/12/2026 đã gọi được từ đám mây).
- Thư sinh nhật: Chrome trên Haravan chỉ còn là đường dự phòng cuối. Kiểm kết nối máy mới: thêm dòng kiểm khoá. Đóng gói: thêm tên các tệp khoá phải gỡ.
- Chưa thử với khoá thật: lần đầu có khoá phải chạy `kiem` của hai skill mới và báo kết quả.

## Bản 1.1.9 (07/12/2026) — số thẻ theo giải, sổ tay 35–40 trang
Chủ giải sửa (lời gửi Race Director của CPJP): "Các thẻ giao việc thì tuỳ từng race, số lượng CP nên sẽ có số lượng leader khác đi, số khác đi. Đừng cố định… Số trang của sổ tay từ 35-40… infographic hoá thật dễ hiểu cách các khối tương tác."
- Phần sổ tay 35 đến 40 trang (bỏ "tối đa 40, thường 30–35"). Bộ thẻ là tệp đi kèm riêng.
- Số thẻ không cố định: bằng số leader thật, tính từ số trạm, vùng, chặng, cự ly; bỏ dòng "10–15 trang thẻ"; bộ thẻ mở đầu bằng bảng "Danh sách thẻ".
- Thêm trang bắt buộc "Bản đồ tương tác giữa các khối".
- Sửa ở `chuan-so-tay-trien-khai.md`, `sky-race-director` mục 6B, `sky-the-giao-viec-truong-nhom` mục 10, khung nhân sự mục 5, Sổ tay vận hành.
## Bản 1.1.10 luồng UTHG2027 (07/12/2026) — đăng bán BIB kèm album ảnh trên Haravan
- Ra bản: luồng "UTHG2027 - Giám đốc kinh doanh", theo yêu cầu chủ giải, dựng trên bản 1.1.9 (chưa cài) để giữ phần đã làm.
- Skill MỚI `sky-dang-ban-bib-haravan`: mở bán BIB lần đầu trên Haravan; thuộc tính NO ALBUM / ALBUM <cự ly> viết hoa, cự ly viết "6KM"; giá album theo bảng ảnh công ty; khuyến mại tự động áp cả album; màu nút album khớp màu cự ly (CSS trong product.liquid, sao lưu tệp gốc trước khi lưu); tab mô tả "Album ảnh/Photo album"; bỏ logo đầu mô tả; lỗi Haravan sinh biến thể rác khi đổi tên giá trị trong khung thuộc tính.
- `sky-business-director`: bảng khối Bán vé gọi skill mới; thêm luật "luôn dùng `sky-dang-ban-bib-haravan` khi đăng bán BIB lần đầu".

## Bản 1.1.9 luồng UTHG2027 (07/12/2026) — đúc rút từ luồng UTHG2027 - Đường đua
- Ra bản: phiên luồng "UTHG2027 - Đường đua", theo yêu cầu của chủ giải UTHG2027, dựng trên bản 1.1.8 đang cài. Chưa đối chiếu được hai tệp "PHIEN BAN PLUGIN MOI NHAT.md" (xem ghi chú bàn giao).
- `sky-zalo` lên 1.2: mục 3B dùng tài khoản Zalo cá nhân của chủ giải; mục 10B gửi tệp PDF khi phiên không có công cụ nạp tệp (trang tính riêng tư, `postMessage`, sự kiện dán); mục 10C thu hồi tin cũ ("Thu hồi", không phải "Xóa chỉ ở phía tôi").
- `sky-course-ban-do-gpx-studio`: mục 4B lấy lại độ cao bằng gpx.studio khi không mở được hộp chọn tệp; mục 4C bảng PDF một trang gồm cự ly, độ cao leo, giờ COT, tốc độ tối thiểu, giờ xuất phát (= giờ đóng đường chạy − thời gian giới hạn) và điều kiện tham gia.
- Skill MỚI `sky-sua-trang-ban-ve-haravan`: sửa mô tả sản phẩm bán vé trên Haravan (lưu bản gốc, sửa bằng script, đưa lên qua trang quản trị khi chưa có mã khoá API, kiểm lại trang công khai, không đổi giá).
- `sky-dung-landing-page-giai`: đường dẫn mua vé có thể ở `skypaths.vn` (giải Sky Paths như UTHG2027), không chỉ racejungle.com.

## Bản 1.1.8 (06/12/2026) — sổ tay triển khai gọn, thẻ giao việc đủ kinh phí
- Lý do: Race Director từng lập sổ tay hơn 300 trang, không đọc và áp dụng được.
- `sky-race-director`: thêm tệp `references/chuan-so-tay-trien-khai.md`, mục 6B có thêm điểm 7 (sửa) và điểm 9 (mới):
  - sổ tay triển khai tối đa 40 trang kể cả bìa và bộ thẻ, thường 30 đến 35; danh sách dài để tệp Excel rời;
  - hình hoá tương tác giữa các ô: ô "làm việc với" (Nhận từ, Giao cho), cột "Tương tác với ô" có mũi tên, sơ đồ và dòng thời gian;
  - thiếu thông tin ba mức: điền; "Đề xuất chờ duyệt" nói đủ hoàn cảnh và lý do; không gợi ý được thì chữ đỏ `……` cho Giám đốc điền; trang "Câu hỏi chờ Giám đốc chốt".
- Tệp mẫu `references/Mau so tay va the giao viec - Sky Paths v10 (than va phu luc A).pdf`: 43 trang đầu của sổ tay chủ giải gửi (thân và bộ thẻ khuôn). Phụ lục B (thẻ thật có tên và số điện thoại) và Phụ lục C không đưa vào plugin.
- `sky-the-giao-viec-truong-nhom`: mục 10 mới (thẻ một trang đủ 8 phần, kinh phí bắt buộc, khoản chưa có số thì chữ đỏ `……`); sửa điểm 6 mục 3 và điểm 9 mục 5 theo luật mới.
- Khung nhân sự mục 5 và Sổ tay vận hành trỏ về chuẩn mới.

## Bản 1.1.7 (06/12/2026) — sửa luật My Maps của 1.1.6 theo đúng ý chủ giải
- Bản 1.1.6 hiểu sai: ghi tên điểm chỉ mã trạm và vẫn để chấm giống nhau. Chủ giải chốt lại:
  1. Tên trạm trên MỌI bảng biểu, sản phẩm và My Maps phải có cả vị trí, như UTCB: `CP4 - Giốc Rùng`.
  2. Trên My Maps, biểu tượng mỗi trạm là hình có chữ mã trạm (CP3, CP4…), không dùng chấm giống nhau cho mọi trạm.
- `sky-course-ban-do-gpx-studio`: viết lại mục 5B; thêm `scripts/tao_icon_checkpoint.py` tạo hình có chữ theo màu và phông bộ nhận diện của giải.
- `sky-course-lam-duong-chay`: luật tên trạm ghi rõ áp cho mọi bảng biểu và sản phẩm.
- Sổ tay vận hành, bước 10 phần Đường đua: sửa theo luật mới.

## Bản 1.1.6 (06/12/2026, đã thay bằng 1.1.7) — My Maps bắt buộc có checkpoint có tên
- `sky-course-ban-do-gpx-studio` thêm mục 5B (chủ giải chốt 06/12/2026, mẫu là bản đồ Prepare và Public của Cao Bằng):
  - cả ba bản đồ Prepare, Public, Đánh dấu đường phải có lớp Checkpoint riêng;
  - mọi trạm của mọi cự ly một điểm, thêm START và FINISH;
  - tên điểm chỉ ghi mã trạm (`CP1`, `CP4`, `CP1.1`), mô tả không bắt buộc;
  - toạ độ lấy từ tệp checkpoint bản mới nhất; bản Public không ghi thông tin nội bộ;
  - đếm điểm khớp bảng trạm trước khi báo xong.
- Sổ tay vận hành, bước 10 của Đường đua: ghi rõ yêu cầu trên.

## Bản 1.1.5 (06/12/2026) — chốt tạm khung nhân sự, đổi chỗ Sky's SEC
- **Thư mục Sky's SEC mặc định đổi thành `~/Documents/Sky Paths/[DẠY AI]/Sky's SEC`** (anh chốt 06/12/2026). Đã sửa ở:
  - `sky-luat-lam-viec` mục 12 và tệp mẫu;
  - mã đọc khoá của `sky-cap-nhat-danh-sach-van-dong-vien`, `sky-ho-so-tai-tro`, `sky-gui-zns-oa`, `sky-ket-thuc-chien-dich`.

  Biến môi trường `SKY_SEC_DIR` vẫn đổi chỗ được. Các ghi chú bản cũ bên dưới còn ghi đường dẫn cũ, chỉ để tra lịch sử.
- **Khung nhân sự triển khai chuyển từ tạm duyệt sang tạm chốt:**
  - định mức trạm 3, 5, 8;
  - giữ đội quét cuối riêng, 2 người mỗi cự ly;
  - route-marker là người của Ban Tổ chức, kèm 1 người dẫn đường;
  - thêm 4 leader: khu xuất phát (khi khác đích), lễ, media, trực tổng đài và bộ đàm.

  Ví dụ giải 100 km thành 31 leader + 131 người = 162 người. Thẻ việc thêm phần cho đội quét cuối và trực tổng đài.

## Bản 1.1.4 (06/12/2026) — sổ tay triển khai và khung nhân sự (tạm duyệt)
Do phiên [DẠY AI] QUẢN TRỊ GIẢI làm theo lệnh chủ kho. Chủ kho tạm duyệt, còn cập nhật.
- `sky-race-director` thêm mục 6B: khi điều kiện tổ chức gần đủ, dựng "Sổ tay triển khai <MÃ GIẢI>" lấy sổ tay vận hành làm khung, không tự chế khuôn khác.
- Tệp mới `sky-race-director/references/khung-nhan-su-trien-khai.md`:
  - sơ đồ chỉ huy;
  - mỗi trạm 1 CP-leader cộng người địa phương theo loại trạm (3, 5, 8);
  - zone-leader đi 3–4 trạm để báo, cuốn trạm và xử lý tình huống;
  - route-marker mỗi người 15–18 km, kiêm an toàn, cứu hộ và giữ dấu chặng;
  - các leader khu đích và hậu phương kèm định mức người tuyển;
  - 6 điều kiện để dựng sổ tay, ví dụ tính 137 người cho giải 100 km, các điểm chưa chốt.
- `sky-the-giao-viec-truong-nhom` thêm mục 9: phần thẻ riêng cho CP-leader, zone-leader, route-marker và các leader khu đích.
- Sổ tay vận hành thêm đoạn "Sổ tay triển khai" ở mục Race Director.

## Bản 1.1.3 (06/12/2026) — ghép nhánh, luật kiểm bản plugin
Do phiên [DẠY AI] QUẢN TRỊ GIẢI làm theo lệnh chủ kho, trên nền 1.1.2 của phiên HỆ THỐNG.
- **Ghép bản 1.0.1 vào:** luật Key Visual bắt buộc cho mọi tài liệu phát hành (`sky-luat-lam-viec` mục 13, `sky-race-director` 5.11, `sky-business-director` mục 8, sổ tay). Bản 1.1.0–1.1.2 dựng từ 1.0.0 nên chưa có luật này.
- **Luật mới mục 14 của `sky-luat-lam-viec`** (anh chốt 05/12/2026): plugin nhiều dự án cùng xây; luôn ghi bản mới nhất ở hai tệp "PHIEN BAN PLUGIN MOI NHAT.md" (trên máy Mac và trên GitHub), hai tệp phải khớp nhau, mất mạng thì theo tệp trên máy; Race Director, Business Director, mọi o kiểm số bản đang cài trước khi dùng; không sửa trên bản cũ; kinh nghiệm mới gửi yêu cầu cho phiên giữ plugin. Thêm vào `sky-race-director` 5.12, `sky-business-director` mục 8, `sky-dong-goi-plugin`, sổ tay và mọi khuôn mở luồng của `sky-tao-du-an-giai` (kể cả script `tao_lenh_trinh_duyet.py`).
- **Không in dòng "chưa có bộ nhận diện chính thức" hay ghi chú nội bộ lên sản phẩm** (anh chốt 06/12/2026, ở phiên dạy vẽ course): sửa `sky-luat-lam-viec` mục 13 điểm 2, `sky-course-lam-duong-chay`, `sky-course-dich-vu-tram`.

## Bản 1.1.2 (05/12/2026) — chữ ký hộp hỗ trợ là Sky Paths
- `sky-hop-thu-ho-tro`: chữ ký thư trả lời khách đổi từ "Bộ phận hỗ trợ Race Jungle" thành **"Bộ phận hỗ trợ Sky Paths"** (bản tiếng Anh: "Sky Paths Support Team"). Khuôn thư và mã gửi thư nằm trên máy Mac còn ghi tên cũ thì sửa theo khi dùng tới.

## Bản 1.1.1 (05/12/2026) — tên người gửi thư là Sky Paths
- Mọi thư gửi qua Resend dùng tên người gửi `Sky Paths <support@skypaths.vn>` (anh chốt 05/12/2026): `sky-gui-mail-hang-loat-resend` lên bản 2.1, thư xác nhận đăng ký của `sky-tao-dang-ky-van-dong-vien`.

## Bản 1.1.0 (05/12/2026) — bỏ Brevo, thư hàng loạt đi qua Resend từ skypaths.vn
- **Gỡ skill `sky-gui-mail-hang-loat-brevo`** khỏi plugin (còn 57 skill). Bản cũ lưu ở kho: `quan-tri-giai/plugin/Old Skill/`. Trong bảng đổi tên `bang-doi-ten-skill-v1.json`, tên này vẫn còn để tra lịch sử; skill thay thế là `sky-gui-mail-hang-loat-resend`.
- **`sky-gui-mail-hang-loat-resend` lên bản 2.0**: kênh thư hàng loạt duy nhất. Chép quy trình 7 bước có cổng kiểm, cấp tinh xảo, nghiệm thu, làm sạch danh sách, mốc thực đo từ skill Brevo. Thêm: chọn chế độ theo hạn mức gói Resend (lưu tối đa 1.000 người nhận, 50.000 thư mỗi tháng), lọc sổ huỷ nhận thư và danh sách chặn trước mỗi lượt, dòng huỷ nhận thư bắt buộc, gửi làm quen tên miền mới theo lô tăng dần.
- Mọi chỗ gọi skill Brevo đổi sang skill Resend: `sky-business-director`, `sky-sale-orches`, `sky-livescore-orches`, `sky-tao-du-an-giai` (khoi.json, câu lệnh mở luồng mẫu CPJP2026, sổ tay).
- `sky-ket-thuc-chien-dich`: khoá và số liệu thư lấy từ Resend thay Brevo. `sky-kiem-ket-noi-may-moi`: bỏ dòng Brevo, thêm dòng kiểm khoá Resend. `sky-dong-goi-plugin`: bỏ Brevo khỏi danh sách đấu nối và danh sách bí mật.
- **Địa chỉ hỗ trợ đổi từ `support@racejungle.com` sang `support@skypaths.vn`**: `sky-gui-mail-hang-loat-resend`, `sky-hop-thu-ho-tro` (mô tả, hộp đọc thư, chữ ký), `sky-xuat-vat`, script gửi thư xác nhận của `sky-tao-dang-ky-van-dong-vien`, chân trang khuôn landing page của `sky-dung-landing-page-giai`.
- **Luật tab Chrome cho mọi tác vụ và mọi luồng** (anh chốt 05/12/2026): mở tab xong, dùng xong là đóng tab đó ngay; mỗi lúc chỉ giữ một tab do mình mở; gặp lỗi cũng đóng tab trước rồi mới báo; không đóng tab người dùng tự mở. Ghi ở `sky-luat-lam-viec` mục 3 (mọi skill đọc trước), và ở mọi khuôn tạo dự án và luồng của `sky-tao-du-an-giai`: hướng dẫn dự án, bối cảnh và luật, sổ tay, câu lệnh mở luồng, lời mở luồng do script `tao_lenh_trinh_duyet.py` sinh ra.
- `sky-hop-thu-ho-tro` thêm việc ghi sổ huỷ nhận thư khi khách gửi thư tiêu đề `HUY NHAN THU`.
- **Trước khi dùng bản này:** đặt khoá Resend vào `~/Documents/Sky's SEC/.resend_key`; kiểm hộp `support@skypaths.vn` có thật và tệp khoá Gmail của skill hộp thư hỗ trợ được cấp quyền trên hộp này; xuất danh sách, danh sách chặn và huỷ đăng ký từ Brevo về Google Drive trước khi đóng tài khoản Brevo; lịch quét nào còn gọi skill Brevo thì đổi sang skill Resend.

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
