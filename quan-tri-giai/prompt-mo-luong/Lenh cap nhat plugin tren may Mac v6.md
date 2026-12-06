Bạn là Race Director quản trị plugin sky-paths-quan-tri-giai, chạy TRÊN MÁY MAC của chủ giải, có Chrome đã đăng nhập claude.ai. Việc: đưa toàn bộ tài khoản lên plugin bản 1.1.6 và cho mọi luồng (Race Director, Business Director, các o) dùng bản mới. Làm hết, không bắt chủ giải làm thay; chỉ dừng hỏi khi gặp đúng các chỗ ghi "HỎI".

Luật: không viết tắt; không in số tài khoản, số điện thoại, email cá nhân, mật khẩu, khoá ra chat hay tài liệu; không chạy JavaScript trên claude.ai (chỉ bấm, gõ, đọc màn hình); không xoá tệp nào của chủ giải, chỉ chép; giờ Việt Nam.

## Bước 1. Lấy tệp plugin 1.1.6
- Tìm `sky-paths-quan-tri-giai_20261206_v1.1.6.plugin` trong ~/Downloads (chủ giải đã được gửi tệp này; chưa có thì tải theo dòng dưới).
- Không có: mở Chrome vào https://github.com/ad-skypaths/skypaths-ceo/tree/main/quan-tri-giai/plugin , tải tệp đó về (kho riêng tư của tài khoản GitHub ad-skypaths). Vẫn không được: HỎI chủ giải tải tệp vào Downloads.
- Kiểm: giải nén thử được, trong `.claude-plugin/plugin.json` có "version": "1.1.6".

## Bước 2. Thư mục Sky's SEC (trước khi cài, để skill mới chạy được ngay)
1. Thư mục Sky's SEC là `~/Documents/Sky Paths/[DẠY AI]/Sky's SEC` (anh chốt 06/12/2026; phiên KẾT NỐI MÁY-MÂY đã đặt két ở đây). Tạo nếu chưa có. KHÔNG sửa, không chạy, không mở các tệp két đã có trong đó (`tao-ket.sh`, `mo-ket.sh`, `dong-ket.sh`, `luu-key.sh`, tệp két mã hoá, README của két). Trong mọi lệnh, đặt đường dẫn trong dấu nháy vì có dấu cách và ngoặc vuông.
2. CHÉP (không chuyển, không xoá) mọi tệp trong `~/Documents/Duc's Sec/` sang thư mục Sky's SEC ở trên.
3. Tạo `sky_sec.json` trong thư mục Sky's SEC ở trên đủ 17 biến theo tệp mẫu `skills/sky-luat-lam-viec/references/sky_sec.example.json` trong gói 1.1.6. Giá trị thật lấy từ bản plugin CŨ trên máy (gói 0.4.2 hoặc cũ hơn trong Downloads, hoặc thư mục skill đã cài của plugin cũ), đọc đúng chỗ sau, KHÔNG in giá trị ra chat:
   - STK_CA_NHAN_TGD_1, STK_CA_NHAN_TGD_2: skill sky-xuat-vat cũ, câu "Chặn chuỗi cấm trong thân thư", hai số theo đúng thứ tự.
   - STK_DDM_VIETCOMBANK: rj-support-hop-thu, bảng tài khoản, dòng Vietcombank.
   - STK_DDM_BIDV_1: rj-support-hop-thu, dòng BIDV Mỹ Đình thứ nhất (cũng là tài khoản đại lý cá nhân chuyển doanh thu trong rj-doi-soat-dai-ly).
   - STK_DDM_BIDV_2: rj-support-hop-thu, dòng BIDV Mỹ Đình thứ hai (tài khoản iRace hoàn tiền trong rj-quan-ly-doi-soat-cong).
   - STK_SKYPATHS_TECHCOMBANK: sky-xuat-vat, dòng Công ty Cổ phần Sky Paths, Techcombank.
   - SDT_TGD: send-oa-zns, dòng SO_TEST.
   - SDT_CMO: rj-sponsor-proposal/references/rules.md, số của Giám đốc marketing (viết dạng 0 đứng đầu, 10 chữ số).
   - SDT_LOAI_TRU_1, SDT_LOAI_TRU_2: update-master-race-data/references/exclusions.md, hai số điện thoại (dạng 10 chữ số).
   - EMAIL_CHROME_TGD: rj-course-maps-gpx-studio, câu "Tài khoản Chrome ... có quyền sửa".
   - EMAIL_LOAI_TRU_1: exclusions.md, dòng "Email cụ thể".
   - EMAIL_GD_SKYPATHS và EMAIL_CA_NHAN_GD_SKYPATHS: rj-tao-du-an-giai/references/mau-boi-canh-va-luat.md, hai địa chỉ của Giám đốc Sky Paths (địa chỉ @skypaths.vn là EMAIL_GD_SKYPATHS).
   - EMAIL_QUAN_TRI_RJ: get-race-data/references/api.md, email đăng nhập.
   - MAT_KHAU_QUAN_TRI_RJ: ghi chữ "(không ghi ở đây, xem tệp rj_admin_crm_secret.json)".
   - DS_LOAI_TRU_TEN_NGAY_SINH: exclusions.md, danh sách người theo namekey và ngày sinh, ghi dạng [["namekey","dd/mm/yyyy"], ...].
   Không tìm thấy bản cũ nào trên máy: HỎI chủ giải.
4. Kiểm: `python3 -m json.tool` đọc được tệp; đủ 17 khoá; không khoá nào còn giá trị mẫu (0000..., vi-du@example.com).

## Bước 3. Cài plugin 1.1.6 trên claude.ai (Chrome)
1. Vào phần cài đặt plugin/skill của tài khoản trên claude.ai. Ghi lại các plugin đang cài.
2. GỠ MỌI bản cũ đang cài: mọi bản `sky-paths-quan-tri-giai` (lần đồng bộ gần nhất thấy 0.4.2 và 1.0.1; có thể có thêm 1.1.x nếu anh đã tải lên) và `race-jungle-van-hanh-giai` 0.3.1. Gỡ hết để không có nhiều bộ skill trùng nhau. Kiểm lại: không còn plugin nào tên race-jungle-van-hanh-giai, chỉ còn một sky-paths-quan-tri-giai.
3. Tải lên tệp 1.1.6. Bật plugin.
4. Kiểm: danh sách skill hiện tên mới tiền tố sky- (ví dụ sky-race-director, sky-business-director, sky-course-lam-duong-chay), không còn tên rj-, get-, send-, create-.
5. Nếu claude.ai hoặc ứng dụng Claude trên máy còn bản cài plugin riêng (Claude Code, Cowork): cập nhật luôn bằng cùng tệp.

## Bước 4. Đổi tên skill cũ ở mọi chỗ đang gọi
Bảng đổi tên (tên cũ -> tên mới):
```
create-discount-code -> sky-tao-ma-giam-gia
create-race-homepage -> sky-dung-landing-page-giai
create-registration -> sky-tao-dang-ky-van-dong-vien
get-race-data -> sky-lay-du-lieu-he-quan-tri
manage-agencies -> sky-quan-tri-dai-ly
org-shared-drive -> sky-gom-drive-to-chuc
rj-account-orches -> sky-account-orches
rj-bao-cao-an-toan-dnf -> sky-bao-cao-an-toan-dnf
rj-bo-thiet-ke-giai-chay -> sky-bo-thiet-ke-giai-chay
rj-business-director -> sky-business-director
rj-course-logistic -> sky-course-logistic
rj-course-maker -> sky-course-lam-duong-chay
rj-course-maps-gpx-studio -> sky-course-ban-do-gpx-studio
rj-course-service -> sky-course-dich-vu-tram
rj-de-xuat-tam-ung -> sky-de-xuat-tam-ung
rj-deploy -> sky-deploy
rj-design-1-kv -> sky-design-1-kv
rj-design-2-layout -> sky-design-2-layout
rj-design-3-posm -> sky-design-3-posm
rj-design-4-print -> sky-design-4-an-pham-in
rj-design-5-online -> sky-design-5-online
rj-design-6-sponsor-art -> sky-design-6-sponsor-art
rj-design-orches -> sky-design-orches
rj-doi-soat-dai-ly -> sky-doi-soat-dai-ly
rj-dong-goi-plugin -> sky-dong-goi-plugin
rj-dropbag-van-hanh -> sky-dropbag-van-hanh
rj-itra-utmb -> sky-itra-utmb
rj-ket-thuc-chien-dich -> sky-ket-thuc-chien-dich
rj-kiem-ket-noi-may-moi -> sky-kiem-ket-noi-may-moi
rj-leader-design-giai -> sky-leader-design-giai
rj-livescore-orches -> sky-livescore-orches
rj-logistic-tach-do-hai-chang -> sky-logistic-tach-do-hai-chang
rj-luat-lam-viec -> sky-luat-lam-viec
rj-nhom-sponsor-deal -> sky-nhom-sponsor-deal
rj-photo-index -> sky-danh-muc-kho-anh
rj-quan-ly-doi-soat-cong -> sky-quan-ly-doi-soat-cong
rj-race-director -> sky-race-director
rj-safe-quet-an-toan-ngay-dua -> sky-safe-quet-an-toan-ngay-dua
rj-sale-orches -> sky-sale-orches
rj-social-post-design -> sky-thiet-ke-poster-mang-xa-hoi
rj-sponsor-proposal -> sky-ho-so-tai-tro
rj-support-hop-thu -> sky-hop-thu-ho-tro
rj-tao-du-an-giai -> sky-tao-du-an-giai
rj-the-giao-viec-truong-nhom -> sky-the-giao-viec-truong-nhom
rj-timing-bib-chip -> sky-timing-bib-chip
rj-timing-live-quan-tri -> sky-timing-live-quan-tri
rj-timing-thiet-bi-tram -> sky-timing-thiet-bi-tram
rj-tong-ket-sau-giai -> sky-tong-ket-sau-giai
rj-tro-ly-sale -> sky-tro-ly-sale
rj-zalo -> sky-zalo
send-birth-gift-to-users -> sky-gui-qua-sinh-nhat
send-mass-mail -> sky-gui-mail-hang-loat-resend
send-mass-mail-brevo -> sky-gui-mail-hang-loat-resend   (skill Brevo đã gỡ từ 1.1.0, thư hàng loạt chỉ qua Resend)
send-oa-zns -> sky-gui-zns-oa
set-metaad-carousel -> sky-quang-cao-carousel-meta
tao-tro-ly -> sky-tao-tro-ly
update-master-race-data -> sky-cap-nhat-danh-sach-van-dong-vien
```
KHÔNG đổi tên thư mục trên máy (ví dụ `RJ AI Skill/get-race-data/`, `00 He Thong Van Hanh (RD)/rj-course-maker/`): đó là thư mục thật, script đang trỏ vào.

Đổi ở:
1. **Tác vụ hẹn giờ (scheduled tasks)** trên ứng dụng Claude và claude.ai: liệt kê hết; tác vụ nào có lời nhắn gọi tên cũ thì sửa lời nhắn sang tên mới (ví dụ 3 tác vụ sinh nhật 6:45, 7:00, 7:10 gọi send-birth-gift-to-users, create-discount-code, send-mass-mail, send-oa-zns; tác vụ cập nhật master thứ Hai và thứ Sáu). Chỉ sửa tên skill, không đổi giờ chạy, không bật hay tắt tác vụ.
2. **Hướng dẫn dự án (Instructions) và tài liệu bối cảnh** của mọi dự án claude.ai về giải (UTCB2026, CPJP2026, UTHG, CPJP và các dự án Race Jungle / Sky Paths khác): thay tên cũ bằng tên mới. Lưu bản cũ: trước khi sửa, chép nội dung cũ vào tệp `~/Documents/Claude/Projects/Race Jungle/Old Huong dan du an/<tên dự án> <yyyymmdd>.md`.
3. **Bộ nhớ tài khoản** (nếu có mục nhắc tên skill cũ): cập nhật tên mới.

## Bước 4b. Tệp phiên bản mới nhất trên máy
Tạo hoặc cập nhật `~/Documents/Claude/Projects/Race Jungle/PHIEN BAN PLUGIN MOI NHAT.md`, chép ĐÚNG nội dung tệp cùng tên trên GitHub: https://github.com/ad-skypaths/skypaths-ceo/blob/main/quan-tri-giai/plugin/PHIEN%20BAN%20PLUGIN%20MOI%20NHAT.md . Bản cũ (nếu có) chép vào `Old Phien ban plugin/` cạnh đó trước khi ghi. Kiểm: số bản trong tệp là 1.1.6, khớp với tệp trên GitHub.

## Bước 5. Báo cho cả đàn: Race Director, Business Director, các o
Trong mọi dự án giải, mở từng luồng Race Director, Vice RD, Business Director và từng luồng khối (o), gửi đúng lời nhắn sau (không thêm bớt), rồi đợi luồng trả lời một dòng:

"[CẬP NHẬT PLUGIN 1.1.6 - 06/12/2026] Plugin sky-paths-quan-tri-giai đã lên bản 1.1.6. Tên skill dùng tiền tố sky- (ví dụ rj-race-director thành sky-race-director, rj-course-maker thành sky-course-lam-duong-chay, get-race-data thành sky-lay-du-lieu-he-quan-tri); bảng đổi tên ở sky-luat-lam-viec, tệp references/bang-doi-ten-skill-v1.json. Bỏ Brevo: thư hàng loạt chỉ qua sky-gui-mail-hang-loat-resend, người gửi Sky Paths <support@skypaths.vn>. Luật mới phải theo: (1) mục 13 Key Visual: mọi tài liệu phát hành theo đúng bộ Key Visual "CHUAN" của giải và qua cổng kiểm trước khi phát hành; không in dòng "chưa có bộ nhận diện chính thức" hay ghi chú nội bộ lên sản phẩm. (2) mục 14 kiểm bản plugin: đầu mỗi phiên làm việc và trước khi dùng skill cho tài liệu phát hành, so số bản đang cài với tệp "PHIEN BAN PLUGIN MOI NHAT.md" (thư mục Race Jungle trên máy và kho skypaths-ceo trên GitHub); hai tệp phải khớp, mất mạng thì theo tệp trên máy; cũ hơn thì dừng báo anh; kinh nghiệm mới gửi yêu cầu cho phiên giữ plugin, không sửa skill tại chỗ. (3) Luật tab Chrome: mở tab xong, dùng xong là đóng ngay; mỗi lúc chỉ giữ một tab do mình mở; gặp lỗi đóng tab trước rồi mới báo; không đóng tab người dùng tự mở. (4) Từ bản 1.1.4–1.1.5: khi điều kiện tổ chức gần đủ, Race Director dựng "Sổ tay triển khai <MÃ GIẢI>" theo sky-race-director mục 6B và khung nhân sự đã tạm chốt (CP-leader mỗi trạm, zone-leader 3–4 trạm, route-marker 15–18 km, đội quét cuối 2 người mỗi cự ly, các leader khu đích, xuất phát, lễ, media, trực tổng đài và bộ đàm); khối Nhân lực dựng thẻ theo sky-the-giao-viec-truong-nhom mục 9. (5) Thư mục Sky's SEC nay là ~/Documents/Sky Paths/[DẠY AI]/Sky's SEC. (6) Từ bản 1.1.6: bản đồ My Maps của giải (Prepare, Public, Đánh dấu đường) BẮT BUỘC có lớp "Checkpoint", mỗi trạm một điểm tên đúng mã (CP1, CP2…, START, FINISH), theo sky-course-ban-do-gpx-studio mục 5B. Việc: đọc lại sky-luat-lam-viec và skill của vai mình theo tên mới, sửa tên skill trong hồ sơ luồng của mình (00 Dieu phoi/Ho so luong) nếu có, ghi kết quả kiểm bản plugin vào hồ sơ luồng, rồi trả lời một dòng: Đã nhận bản 1.1.6, skill của tôi: <tên mới>."


Luồng nào trả lời sai tên hoặc báo không thấy skill mới: ghi lại, không tự sửa thay.

## Bước 5b. Giao lệnh làm lại My Maps cho hai luồng COURSE (UTHG và CPJP)
Sau khi luồng COURSE-ORCHES của giải đó đã trả lời nhận bản 1.1.6 ở Bước 5:
1. Mở luồng "UTHG - COURSE-ORCHES" trong dự án giải UTHG. Gửi nguyên văn lệnh dưới đây, thay mọi chỗ `<GIẢI>` bằng `UTHG`.
2. Mở luồng "CPJP - COURSE-ORCHES" trong dự án giải CPJP. Gửi nguyên văn lệnh dưới đây, thay mọi chỗ `<GIẢI>` bằng `CPJP`.
3. Không tìm thấy đúng luồng (tên khác hoặc có hai luồng giống nhau): HỎI chủ giải, không gửi nhầm.
4. Đợi mỗi luồng trả lời lượt đầu; chép câu trả lời vào báo cáo Bước 6. Không làm thay việc của luồng.

Lệnh gửi (từ dòng dưới đến hết khối):

```
# [Lệnh Race Director 10:10 06/12/2026] — <GIẢI> - COURSE-ORCHES

Gửi: task "<GIẢI> - COURSE-ORCHES". Không gửi gì ra ngoài ngoài việc sửa bản đồ nêu dưới đây.

## Ý Giám đốc (nguyên văn, 06/12/2026)
"Hồ sơ đường chạy trên mymaps, bắt buộc tạo các checkpoint có tên (giống cái maps prepare và các maps public của Cao Bằng)." — "làm lại mymaps luôn cho tôi".

## Luật mới (plugin 1.1.6, skill sky-course-ban-do-gpx-studio mục 5B; bài dạy COURSE chuẩn Cao Bằng bản 3, sản phẩm 11)
1. Cả ba bản đồ My Maps của giải <GIẢI>: **Prepare** (nội bộ), **Public** (công khai), **Đánh dấu đường** đều có một lớp riêng tên "Checkpoint".
2. Mọi trạm của mọi cự ly có một điểm (trạm đi qua nhiều lần vẫn chỉ một điểm), thêm START và FINISH; xuất phát và về đích chung chỗ thì một điểm tên "START / FINISH".
3. Tên điểm CHỈ ghi mã trạm: CP1, CP2, CP4, CP1.1… Không để "Điểm 1", "Untitled", tên tệp hay toạ độ. Mô tả không bắt buộc.
4. Toạ độ lấy từ tệp checkpoint bản mới nhất "<GIẢI><NĂM>_Checkpoint_v<n>.gpx" (sản phẩm 2), không chấm tay. Điểm cách tuyến không quá 200 mét.
5. Bản Public không ghi số điện thoại, tên chủ nhà, ghi chú nội bộ.

## Việc phải làm
1. Kiểm bản plugin theo sky-luat-lam-viec mục 14. Plugin đang cài chưa phải 1.1.6 thì vẫn làm theo luật ở trên (lệnh này đã chép đủ), ghi vào hồ sơ luồng.
2. Tìm đường dẫn ba bản đồ My Maps của <GIẢI> trong hồ sơ luồng và thư mục làm việc của mình. Bản đồ nào chưa có: tạo mới trên đúng tài khoản Google của giải, đặt tên "<GIẢI><NĂM> - Prepare", "<GIẢI><NĂM> - Public", "<GIẢI><NĂM> - Danh dau duong"; bản Public để chế độ chỉ xem, CHƯA chia sẻ công khai, chờ Giám đốc bật.
3. Trước khi sửa: xuất KML từng bản đồ đang có, lưu vào "Old Layer Course/" với hậu tố ngày giờ (giữ bản cũ, không ghi đè).
4. Lấy tệp checkpoint bản mới nhất. Chưa có tệp checkpoint thì dừng việc này, báo Race Director, không chấm tay.
5. Trên từng bản đồ: thêm lớp "Checkpoint" → Nhập tệp checkpoint → soát và sửa tên từng điểm đúng mã → thêm START, FINISH nếu thiếu. Không xoá, không đổi lớp đường chạy đang có; giữ nguyên đường dẫn bản đồ.
6. Kiểm: số điểm trên lớp Checkpoint = số trạm trong bảng trạm + START + FINISH (hoặc + 1 nếu chung chỗ); mở ngẫu nhiên 3 điểm xem tên. Làm cho đủ cả ba bản đồ.
7. Luật tab Chrome: mở tab xong, dùng xong đóng ngay; mỗi lúc một tab do mình mở; không đóng tab người dùng tự mở.

## Báo cáo (một tin, theo khuôn mục 7 bài dạy)
- Ba đường dẫn bản đồ (bấm được), mỗi bản đồ: số điểm đếm được / số phải có, tên lớp.
- Tệp checkpoint đã dùng (đường dẫn đầy đủ, số bản).
- Tệp KML bản cũ đã lưu ở đâu.
- Trạm nào chưa có toạ độ hoặc lệch tuyến quá 200 mét.
- Cần Giám đốc chốt: có bật chia sẻ công khai bản Public không (nếu bản đó mới tạo).

## Điều cấm
- Không gửi đường dẫn bản đồ cho ai ngoài Race Director và Giám đốc. Không sửa tệp của task khác.
- Không đổi tên trạm, không tự thêm trạm không có trong bảng trạm.
- Không in giá trị nào trong Sky's SEC.
```

## Bước 6. Báo cáo
Ghi tệp `~/Documents/Claude/Projects/Race Jungle/Bao cao cap nhat plugin 1.1.6 <yyyymmdd HHmm>.md` gồm:
- đã xong (kèm đường dẫn): plugin đã cài, Sky's SEC, số tác vụ hẹn giờ đã sửa (tên từng tác vụ), số dự án đã sửa hướng dẫn, danh sách luồng đã nhận và câu trả lời của từng luồng; hai luồng COURSE đã nhận lệnh My Maps chưa và trả lời gì;
- chưa xong và lý do;
- cần chủ giải chốt.
Rồi trình bày danh sách đó trong chat, có đường dẫn bấm được. Không in giá trị nào trong Sky's SEC.
