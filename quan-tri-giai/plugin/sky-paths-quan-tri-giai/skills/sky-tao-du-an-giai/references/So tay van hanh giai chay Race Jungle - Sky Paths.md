# Sổ tay vận hành giải chạy Race Jungle – Sky Paths: toàn bộ quy trình và các khối ORCHES

29/11/2026 · @Duc Dang

## Mục lục

1. Tài liệu này dùng để làm gì
2. Mô hình tổ chức
   1. Phối hợp giữa các luồng: hồ sơ luồng và đọc chéo
3. Vòng đời một giải
4. Các khối và thẻ công việc
   1. Đường đua (COURSE-ORCHES)
   2. Hậu cần (LOGISTIC-ORCHES)
   3. Mua sắm (PURCHASE-ORCHES)
   4. Nhân lực (STAFF-ORCHES)
   5. An toàn, y tế, cứu hộ (SAFE-ORCHES)
   6. Tính giờ (TIMING-ORCHES)
   7. Kết quả trực tiếp (LIVESCORE-ORCHES)
   8. Dữ liệu (DATA-ORCHES)
   9. Vận động viên (ATHLETE-ORCHES)
   10. Phát bộ số đeo (RACEKIT-ORCHES)
   11. Gửi và trả đồ (DROPBAG-ORCHES)
   12. Các buổi lễ (CEREMONY-ORCHES)
   13. Truyền thông (MEDIA-ORCHES)
   14. Vật phẩm hiện trường (POSM-ORCHES)
   15. Giấy phép (LICENSE-ORCHES)
   16. Thiết kế (DESIGN-ORCHES)
   17. Race Director và Vice Race Director
   18. Bán vé, đại lý (SALE-ORCHES)
   19. Marketing (MARKETING-ORCHES)
   20. Tài trợ (SPONSOR-ORCHES)
   21. Tài chính (FINANCE-ORCHES)
   22. Khách thuê tổ chức (ACCOUNT-ORCHES) và Hỗ trợ khách (SUPPORT)
5. Ngày đua
6. Sau giải
7. Luật chung cho mọi khối
8. Toàn bộ đấu nối của plugin
   1. A. Tài khoản và nền
   2. B. Google
   3. C. Trình duyệt và nhắn tin
   4. D. Dữ liệu giải và hệ thống
   5. E. Máy và phần mềm
9. Bài học từ Ultra Trail Cao Bằng 2026
10. Đóng gói plugin chuyển sang tài khoản Sky Paths
11. Prompt dựng skill còn thiếu
    1. SALE-ORCHES
    2. ACCOUNT-ORCHES
12. Bảng chữ

## Tài liệu này dùng để làm gì

Sổ tay này ghi lại toàn bộ cách Race Jungle tổ chức một giải chạy địa hình, rút từ Ultra Trail Cao Bằng 2026 (27–29/11/2026, 7 cự ly từ 5KM tới 160KM, khoảng 1.700 vận động viên). Người đọc chính là CEO Sky Paths và đội vận hành sẽ dùng plugin Race Director trên tài khoản của mình.

Cách đọc:

- Phần mô hình tổ chức và vòng đời giải cho biết ai làm gì, khi nào.
- Mỗi khối ORCHES (khối điều phối một mảng việc) có một chương: tác dụng, đầu vào, đầu ra, các bước, và **thẻ công việc** cho từng bước kèm skill phải gọi.
- Skill nào chưa có được đánh dấu **CHƯA CÓ — cần tạo**; một số đã được đề xuất tạo ngay.
- Mọi số điện thoại, số tài khoản, mật khẩu đã bỏ khỏi tài liệu. Đường dây nóng của giải là số công khai.

Cách dùng cùng plugin: mở một cuộc trò chuyện cho mỗi khối, gõ tên khối, gọi skill điều phối của khối (ví dụ `rj-timing-orches`); skill đó sẽ gọi các skill con theo thẻ công việc trong sổ này.

## Mô hình tổ chức

Chủ giải chỉ làm việc với hai Director; mỗi Director giao việc cho các khối ORCHES, mỗi khối tự quản các skill và agent con của mình.

&#91;nội dung nhúng: sơ đồ tổ chức · 2 Director, 21 khối\]

- **Chủ giải:** chốt số, chốt người, duyệt mọi thứ gửi ra ngoài. Chỉ làm việc tới cấp Director và ORCHES.
- **Race Director:** điều phối 16 khối vận hành; ra lệnh có giờ, hạn nộp; soát bài từng khối; giữ bảng tổng triển khai chuyên môn; ngày đua là trung tâm điều hành (không lập khối điều hành riêng).
- **Vice Race Director:** phó của Race Director trên hiện trường; với UTCB2026 phụ trách hậu cần, dữ liệu, tính giờ, thiết kế, thi công, hỗ trợ y tế, quản hàng mua về.
- **Business Director:** bán vé, tài trợ, tài chính, khách thuê tổ chức, hỗ trợ khách, marketing trước giải. Cần việc vận hành thì gửi lệnh vào task Race Director.
- **Khối ORCHES:** mỗi khối một cuộc trò chuyện riêng; có 3–7 đội con, mỗi đội con một skill; khối phải liệt kê được skill và agent mình quản.

**Đường đi của một việc:**

1. Chủ giải nói việc với Director.
2. Director viết lệnh: `[Lệnh Race Director <giờ> <ngày>]`, việc, hạn, tệp nguồn, đầu ra, điều cấm.
3. Khối làm, lưu bản mới (không ghi đè), cho một agent độc lập soát nếu có bảng số.
4. Khối nộp Director; Director kiểm, hỏi chủ giải chỗ cần chốt.
5. Chỉ gửi ra ngoài khi chủ giải bảo gửi (trừ các loại tin đã được cho phép sẵn, ghi trong từng khối).

**Vòng đời skill:** làm mẫu trên một giải thật → ổn thì tạo skill → đội nào viết skill đội đó → ORCHES sửa → Race Director duyệt → chủ giải bấm lưu → cập nhật sau mỗi giải.

### Phối hợp giữa các luồng: hồ sơ luồng và đọc chéo

Mỗi luồng do một orchestrator ("o") điều phối. Các o làm việc với nhau qua tệp trong thư mục `00 Dieu phoi/` của giải, không nhắn lệnh qua lại. Luật đầy đủ ở mục 11 của skill `sky-luat-lam-viec`.

| Tệp trong `00 Dieu phoi/` | Ai ghi | Ai đọc | Dùng để làm gì |
| --- | --- | --- | --- |
| `BANG TRANG THAI <MÃ>.md` | Mỗi o sửa dòng của mình; Director giữ bảng | Mọi luồng | Biết luồng nào đang làm gì, chậm ở đâu, chờ ai |
| `Ho so luong/<KHỐI>.md` | Chỉ o của luồng đó | Mọi luồng cùng giải | Vai, đội con và skill, đầu vào cần, **kết quả đã nộp kèm đường dẫn bản mới nhất**, việc đang chờ |
| `Yeu cau lien khoi/YC ….md` | Luồng cần việc | Director, luồng nhận | Xin luồng khác làm việc; Director đổi thành lệnh; luồng nhận ghi trả lời kèm đường dẫn |
| `Bang so chung/` | COURSE o | Mọi luồng | Nguồn số duy nhất: tuyến, trạm, giờ COT |

**Đọc chéo:** mọi luồng được ĐỌC hồ sơ, bảng trạng thái và kết quả của mọi luồng khác trong cùng giải để hiểu công việc; không sửa tệp của luồng khác; chỉ dùng bản mà hồ sơ luồng chủ trỏ tới; thấy sai thì ghi yêu cầu liên khối. Đọc tệp trước; chỉ mở cuộc trò chuyện của luồng khác (chỉ đọc, không gõ) khi hồ sơ thiếu.

**Vòng một việc giữa hai luồng** (ví dụ Hậu cần cần danh mục đồ trạm của Đường đua):
1. LOGISTIC o đọc hồ sơ COURSE: chưa có danh mục → ghi `YC … - LOGISTIC gui COURSE - danh muc do tram.md`.
2. Race Director đọc yêu cầu → ra lệnh cho COURSE o.
3. COURSE o làm xong → cập nhật hồ sơ COURSE (đường dẫn bản mới) → ghi trả lời vào tệp yêu cầu → sửa dòng của mình trong bảng trạng thái → báo Race Director.
4. LOGISTIC o đọc hồ sơ COURSE, lấy đúng bản mới nhất, làm tiếp.

## Vòng đời một giải

Một giải đi qua 8 mốc; tuyến đường và bảng trạm là đầu vào gốc của gần như mọi khối, nên phải chốt sớm nhất. Mốc tính theo số ngày trước ngày đua (N).

| Mốc | Việc chính | Khối dẫn |
| --- | --- | --- |
| N−120 đến N−90 | Mở bán vé, điều lệ, Key Visual, chào tài trợ, xin phép Sở, khảo sát tuyến | SALE, DESIGN, SPONSOR, LICENSE, COURSE |
| N−60 đến N−30 | Tuyến và bảng trạm bản chuẩn, giờ COT, hợp đồng tính giờ, danh mục mua sắm, ấn phẩm in, kế hoạch truyền thông | COURSE, TIMING, PURCHASE, DESIGN, MARKETING |
| N−30 đến N−14 | Chốt số bib, đồ trạm, nhân lực, xe, kho; công văn xã, biên giới, flycam; sổ tay vận động viên | STAFF, LOGISTIC, LICENSE, ATHLETE |
| N−14 đến N−7 | Bảng tổng triển khai chuyên môn, thẻ giao việc trưởng nhóm, tạm ứng, đóng gói bộ số đeo, tập huấn tính giờ | Race Director, STAFF, FINANCE, RACEKIT, TIMING |
| N−7 đến N−1 | Xe tải chở đồ về kho sự kiện, dựng trạm, đánh dấu đường, phát bộ số đeo, kiểm đồ bắt buộc, lễ từ thiện | LOGISTIC, COURSE, RACEKIT, CEREMONY |
| Ngày đua | Xuất phát, trạm, tính giờ trực tiếp, quét an toàn mỗi 60 phút, bỏ cuộc, người quét cuối, đích | Race Director, TIMING, SAFE, COURSE, LIVESCORE |
| N+1 | Chốt kết quả, trao giải, bế mạc, thu dọn trạm | TIMING, CEREMONY, LOGISTIC |
| N+1 đến N+30 | Thanh toán, quyết toán, đối soát, bán ảnh, báo cáo Sở, nghiệm thu tài trợ, bài học và cập nhật skill | FINANCE, MEDIA, LICENSE, SPONSOR, Race Director |

Mỗi lần tuyến đổi bản (UTCB2026 đi từ bản 1 tới 10.8), Race Director ra một lệnh cho mọi khối: nguồn số duy nhất là bảng số chung bản mới, khối nào bị ảnh hưởng thì ra bản mới.

## Các khối và thẻ công việc

Mỗi khối dưới đây có: tác dụng, đầu vào, đầu ra, và bảng thẻ công việc — mỗi dòng là một thẻ: bước, việc, đầu ra phải nộp, skill phải gọi. Skill có trong plugin ghi tên thẳng; skill chỉ có ở tài khoản ghi "(tài khoản)" và cần gộp vào plugin; skill chưa có ghi **CHƯA CÓ**.

### Đường đua (COURSE-ORCHES)

Tác dụng: biến tệp GPS thành tuyến, trạm, giờ COT, dịch vụ trạm, người trực, đánh dấu đường và quét cuối. Đây là nguồn số gốc (bảng trạm 7 cự ly) mà mọi khối khác đọc. Đầu vào: GPS khảo sát, giờ đóng đích từng cự ly, số vận động viên dự tính. Đầu ra: GPX phát vận động viên, biểu đồ cung đường, bảng trạm, thẻ trạm, bản đồ My Maps.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Đọc GPS theo mẫu UTMB, gắn mọi trạm (kể cả trạm riêng cự ly ngắn nằm trong tệp tuyến) | Tệp trạm, GPX ghép | sky-course-lam-duong-chay, sky-course-ban-do-gpx-studio |
| 2 | Vẽ biểu đồ cung đường theo Key Visual, độ cao leo lọc nhiễu kiểu UTMB | Biểu đồ A2 từng cự ly | sky-course-lam-duong-chay, sky-design-orches |
| 3 | Tính giờ COT: giờ đóng đích trừ km còn lại × 17 phút, làm tròn xuống mốc 30 phút; giờ mở trạm = giờ người nhanh nhất trừ 30 phút | Bảng trạm bản chuẩn | sky-course-lam-duong-chay |
| 4 | Dịch vụ từng trạm: món ăn, nước, đồ gửi, logo nhà tài trợ, xe đón bỏ cuộc | Thẻ thông tin trạm | sky-course-dich-vu-tram |
| 5 | Tính lượt qua trạm và đồ cung ứng ba mức (Dư dả, Đủ đầy, Tiết kiệm) | Danh mục đồ từng trạm | rj-course-supply, sky-course-logistic |
| 6 | Phân ca người trực, chủ nhà, đầu bếp, trưởng trạm | Bảng ca, thẻ trạm | rj-course-crew |
| 7 | Đánh dấu đường, biển chỉ dẫn dưới 30 tấm tại chỗ quan trọng, dấu đánh đường phản quang | Thẻ đội đánh dấu | rj-course-marker, rj-posm-signage |
| 8 | Dựng trạm, thu dọn sau giải | Danh mục dựng trạm | rj-course-setup, rj-logistic-clean |
| 9 | Quét cuối: người quét đi sau người cuối mỗi cự ly, báo qua trạm | Thẻ đội quét | rj-course-sweep |
| 10 | Nhập bản đồ nội bộ và công khai (Prepare, Public, Đánh dấu đường), BẮT BUỘC có lớp Checkpoint: tên trạm đủ vị trí (`CP4 - Giốc Rùng`), biểu tượng mỗi trạm là hình có chữ mã trạm (CP4), không dùng chấm giống nhau; cập nhật GPX đã chia sẻ bằng chức năng phiên bản, không đổi đường dẫn | My Maps có checkpoint tên đủ vị trí và biểu tượng có chữ, GPX | sky-course-ban-do-gpx-studio |

### Hậu cần (LOGISTIC-ORCHES)

Tác dụng: đưa đồ từ kho Hà Nội tới kho sự kiện tới từng trạm rồi thu về; lo ăn ở của đoàn. Đầu vào: danh mục đồ trạm, danh sách người. Đầu ra: tờ bốc đồ hai chặng, lịch xe tải, phiếu xuất kho, bảng nước, chỗ ở.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Tách đồ: bốc gì từ từng kho nguồn, hạ gì ở kho sự kiện, chở gì đi từng trạm | Tờ bốc đồ A, B, C, M, D | sky-logistic-tach-do-hai-chang (tài khoản) |
| 2 | Kho: tồn, mã thùng, phiếu xuất, nhập lại sau giải | Sổ kho | rj-logistic-storage, rj-storage |
| 3 | Xe: chỉ xe tải, mỗi trạm chở một lần; lịch chuyến | Lịch xe | rj-logistic-transport |
| 4 | Nước bình, đá, đồ bếp giao tận trạm | Bảng nước, phiếu bếp | sky-logistic-tach-do-hai-chang (tài khoản) |
| 5 | Chỗ ở, suất ăn của đoàn theo đêm, bữa | Bảng ăn ở | rj-logistic-stay |
| 6 | Thu dọn, chở đồ về kho | Phiếu nhập lại | rj-logistic-clean |

### Mua sắm (PURCHASE-ORCHES)

Tác dụng: gom nhu cầu mua của mọi khối, tìm nhà cung cấp, đặt hàng, nhận hàng. Luật: Mua sắm lập hồ sơ, Tài chính duyệt chi; danh mục phải đối chiếu hồ sơ mua thật năm trước.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Gom nhu cầu các khối, đối chiếu năm trước, ghi kho nhận và ngày về kho | Danh mục mua sắm | rj-purchase-demand |
| 2 | Tìm nhà cung cấp, xin báo giá | Bảng so giá | rj-purchase-vendor, rj-purchase-quote |
| 3 | Hợp đồng, đặt hàng | Đơn đặt | rj-purchase-order |
| 4 | Nhận hàng, nghiệm thu | Biên bản nhận | rj-purchase-receive |
| 5 | Hồ sơ thanh toán, hoá đơn nộp Tài chính | Hồ sơ gói | rj-purchase-docs |

### Nhân lực (STAFF-ORCHES)

Tác dụng: cung cấp người cho mọi khối (khối tự xếp người tại vị trí), đào tạo, chế độ, đi lại. Giữ bảng tổng triển khai chuyên môn.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Khung nhân sự: đoàn Hà Nội tối thiểu, còn lại người địa phương qua công văn | Khung nhân sự | rj-staff-orches |
| 2 | Tuyển, nguồn người | Danh sách đội | rj-staff-recruit |
| 3 | Đào tạo, phân ca | Lịch trực | rj-staff-training |
| 4 | Thẻ giao việc trưởng nhóm: mỗi người một tờ A4, kinh phí, lịch, đầu mối | Bộ thẻ giao việc | sky-the-giao-viec-truong-nhom (tài khoản) |
| 5 | Đi lại, xe máy, chế độ và chi trả | Bảng chi trả | rj-staff-travel, rj-staff-pay |

### An toàn, y tế, cứu hộ (SAFE-ORCHES)

Tác dụng: trước giải lo y tế, cứu hộ, bảo hiểm, kế hoạch ứng phó; ngày đua thành khối cảnh báo (SOS): phát hiện người mất tín hiệu, người sau quét cuối, bỏ cuộc chưa ghi. Khối cảnh báo; trưởng nhóm y tế nhận, gọi 3–4 lần, không được thì báo đội Đường đua đi tìm.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Y tế trạm, xe cứu thương, công văn Sở Y tế | Sơ đồ y tế, tờ dán trạm | rj-safe-medical |
| 2 | Cứu hộ, tìm người lạc, phạm vi tìm | Phương án cứu hộ | rj-safe-rescue |
| 3 | Bảo hiểm vận động viên, nhân sự | Hợp đồng bảo hiểm | rj-safe-insurance |
| 4 | Kế hoạch ứng phó khẩn cấp, đường dây nóng, mẫu đăng ký bỏ cuộc có mã QR dán mọi trạm | Kế hoạch, mã QR | rj-safe-emergency |
| 5 | Ngày đua: quét mỗi 60 phút — mẫu bỏ cuộc, dữ liệu chip, Zalo y tế, quét cuối, trạm; nhờ đơn vị tính giờ ghi bỏ cuộc; cảnh báo ghi nhầm | Báo cáo bảng mỗi giờ | sky-safe-quet-an-toan-ngay-dua (plugin rj-safe-orches), rj-safe-alert |
| 6 | Danh sách xác nhận cuối giờ: mọi người đã về đích, bỏ cuộc hoặc đã gọi được | Danh sách chốt an toàn | sky-bao-cao-an-toan-dnf (tài khoản) |

### Tính giờ (TIMING-ORCHES)

Tác dụng: bộ số đeo có chip, điểm đọc chip, làm việc với đơn vị tính giờ (UTCB2026: Running Connect), trọng tài, giải thưởng, khiếu nại. Ngày đua đọc liên tục dữ liệu chip và chuyển cho khối An toàn.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Dải số bib, số đẹp, bib tên, bib người dẫn tốc độ và quét cuối; thiết kế và tệp in | Bộ bib (số, thiết kế, tệp in) | sky-timing-bib-chip |
| 2 | Đề xuất gửi đơn vị tính giờ, hợp đồng | Gói đề xuất | rj-timing-proposal |
| 3 | Điểm đọc chip: trạm nào thảm, ăng-ten, máy quẹt tay, chống đi tắt | Bảng thiết bị trạm | rj-timing-points, sky-timing-thiet-bi-tram |
| 4 | Ngày đua: trang Live quản trị cập nhật mỗi 60 phút, soát ghi tay | Trang Live | rj-timing-live, sky-timing-live-quan-tri (tài khoản) |
| 5 | Trọng tài: kiểm đồ bắt buộc, phạt, loại; cơ cấu giải thưởng; thẻ thứ hạng tạm thời | Danh sách kết quả đã ký | rj-timing-referee |
| 6 | Khiếu nại kết quả | Biên bản xử lý | rj-timing-dispute |

### Kết quả trực tiếp (LIVESCORE-ORCHES)

Tác dụng: trang kết quả nội bộ và công khai, dữ liệu cho cảnh báo an toàn và tin nhắn về đích. Khối mới mở 23/11/2026, mới có khung.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Điều phối khối, nối dữ liệu chip | Khung khối | sky-livescore-orches **(tài khoản)** |
| 2 | Trang kết quả nội bộ (có cảnh báo) | Trang Live | sky-timing-live-quan-tri (tài khoản) |
| 3 | Trang kết quả công khai | Trang công khai | **sky-livescore-orches (tài khoản)** |
| 4 | Tin nhắn về đích: Zalo và thư, liên kết ảnh và chứng nhận | Tin gửi vận động viên | **sky-livescore-orches (tài khoản)**; dùng sky-gui-zns-oa, sky-gui-mail-hang-loat-resend (tài khoản) |

### Dữ liệu (DATA-ORCHES)

Tác dụng: dữ liệu ghi danh, danh sách chốt cho vận hành và tính giờ, đối soát, dữ liệu sau giải, báo cáo số ra ngoài.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Kéo dữ liệu ghi danh từ hệ quản trị | Bảng vận động viên | rj-data-registration, sky-lay-du-lieu-he-quan-tri (tài khoản) |
| 2 | Danh sách chốt gửi đơn vị tính giờ, phát bộ số đeo, bảo hiểm, công an (người nước ngoài) | Danh sách chốt | rj-data-lists |
| 3 | Đối soát số liệu giữa các nguồn | Báo cáo lệch | rj-data-recon |
| 4 | Dữ liệu sau giải, báo cáo tổng ra ngoài | Báo cáo số | rj-data-postrace, rj-data-report |

### Vận động viên (ATHLETE-ORCHES)

Tác dụng: thông tin và hướng dẫn cho vận động viên, chăm sóc, tương tác, sổ tay vận động viên. Cự ly siêu dài phải hỏi Race Director luật nhận bộ số đeo (UTCB2026: chính chủ, trình đủ đồ bắt buộc).

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Thông tin giải, đồ bắt buộc, lịch trình | Trang thông tin, poster | rj-athlete-info |
| 2 | Thư cập nhật quan trọng, lịch đăng | Thư, lịch đăng | rj-athlete-engage |
| 3 | Hành trình vận động viên từ đăng ký tới sau giải | Bản đồ hành trình | rj-athlete-journey |
| 4 | Sổ tay vận động viên | Sổ tay PDF | rj-athlete-booklet |
| 5 | Chăm sóc, giải đáp, hộ chiếu và phí biên giới người nước ngoài | Thư trả lời | rj-athlete-care, sky-hop-thu-ho-tro (tài khoản) |

### Phát bộ số đeo (RACEKIT-ORCHES)

Tác dụng: túi bộ số đeo, đóng gói, quầy phát, kiểm đồ bắt buộc, check-in trực tuyến và ký miễn trừ trách nhiệm, mã QR nhận bộ số đeo. Số bib và in bib thuộc khối Tính giờ.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Đồ trong túi, số lượng theo cự ly | Danh mục túi | rj-racekit-bag |
| 2 | Đóng gói theo dải số, thùng, kịch bản thử | Sổ đóng gói | rj-racekit-pack |
| 3 | Check-in trực tuyến, ký miễn trừ, mã QR | Luồng check-in | rj-racekit-checkin |
| 4 | Phần mềm phát: quét QR, gán số bib | Phần mềm quầy | rj-racekit-system |
| 5 | Quầy phát: làn, ca, bàn kiểm đồ bắt buộc | Sơ đồ quầy, ca | rj-racekit-pickup, rj-racekit-crew |

### Gửi và trả đồ (DROPBAG-ORCHES)

Tác dụng: vận động viên gửi đồ ở xuất phát, nhận lại ở trạm hoặc đích. Phần mềm một màn hình: quét QR số bib, ba nút Nhận – Đảo – Trả, chụp ảnh mỗi lần.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Điểm gửi đồ từng cự ly, thẻ gửi đồ, chuyến xe chở túi | Bảng điểm gửi | rj-dropbag-orches |
| 2 | Vận hành Nhận – Đảo – Trả, sổ giấy dự phòng chỗ mất sóng | Quy trình quầy | sky-dropbag-van-hanh **(tài khoản)** |

### Các buổi lễ (CEREMONY-ORCHES)

Tác dụng: lễ xuất phát, lễ trao quà từ thiện, trao giải và bế mạc, sân khấu, người dẫn chương trình, khách mời.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Kịch bản xuất phát từng cự ly | Kịch bản dẫn chương trình | rj-ceremony-opening |
| 2 | Trao giải: thẻ thứ hạng tạm thời tới hạng 10, bàn thủ tục, sổ ký nhận | Thẻ, kịch bản trao giải | rj-ceremony-awards |
| 3 | Sân khấu, âm thanh, ánh sáng, người dẫn chương trình | Danh mục sân khấu | rj-ceremony-stage |
| 4 | Khách mời, lễ tân, thư mời | Danh sách khách | rj-ceremony-protocol |
| 5 | Lễ trao quà từ thiện theo xã | Kế hoạch lễ | rj-ceremony-charity |

### Truyền thông (MEDIA-ORCHES)

Tác dụng: hình ảnh tại giải và sau giải — chụp, quay, flycam, phát trực tiếp, hậu trường, bán album ảnh. Phần truyền thông trước giải (bài đăng, quảng cáo, thư, cộng đồng, KOL, báo chí) chuyển sang khối Marketing (MARKETING-ORCHES) dưới Business Director từ 03/12/2026. Khối Truyền thông giao ảnh, video ngắn cho khối Marketing đăng.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Kịch bản chụp quay, xe máy đội hình ảnh | Kịch bản chụp | rj-media-shoot |
| 2 | Phát trực tiếp, trang tường thuật | Kịch bản trực tiếp | rj-media-live |
| 3 | Phim hậu trường | Kịch bản hậu trường | rj-media-backstage |
| 4 | Bán album ảnh, video ngắn | Tin mời mua | rj-media-album, sky-danh-muc-kho-anh (tài khoản) |

### Vật phẩm hiện trường (POSM-ORCHES)

Tác dụng: phía vận hành tại hiện trường của thi công, in ấn, màn hình, logo nhà tài trợ, biển chỉ dẫn, vật phẩm kỷ niệm (khối Thiết kế lo thiết kế).

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Thi công sân khấu, cổng, gian hàng; lịch thi công theo điểm | Lịch thi công | rj-posm-build |
| 2 | In ấn, màn hình | Danh mục in | rj-posm-print, rj-posm-screen |
| 3 | Logo nhà tài trợ tại hiện trường | Bảng vị trí logo | rj-posm-sponsor |
| 4 | Biển chỉ dẫn đường chạy | Danh sách biển | rj-posm-signage |
| 5 | Vật phẩm kỷ niệm, huy chương | Danh mục vật phẩm | rj-posm-souvenir |

### Giấy phép (LICENSE-ORCHES)

Tác dụng: giấy phép tổ chức, Ban Tổ chức và xã, vùng biên giới và người nước ngoài, flycam, bảo vệ nhãn hiệu. Công văn mở bằng phần căn cứ; gửi cơ quan nhà nước ghi đúng pháp nhân đứng tên giấy phép.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Hồ sơ xin phép Sở, điều lệ, kế hoạch | Bộ hồ sơ | rj-license-permit |
| 2 | Quyết định Ban Tổ chức, công văn xã, người địa phương, báo cáo Sở | Công văn, báo cáo | rj-license-local |
| 3 | Vùng biên giới: danh sách, hộ chiếu, phí biên giới người nước ngoài | Danh sách gửi công an | rj-license-border |
| 4 | Flycam: công hàm, biên phòng | Hồ sơ bay | rj-license-flycam |
| 5 | Nhãn hiệu, canh gác mạng xã hội | Sổ nhãn hiệu | rj-license-brand |

### Thiết kế (DESIGN-ORCHES)

Tác dụng: Key Visual và bộ nhận diện, mặt bằng, thi công, ấn phẩm in và trực tuyến, Sponsor Art; kiểm nhận diện trên tài liệu mọi khối. Mỗi giải một Leader Design.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Giao việc Leader Design, gom bài | Bảng giao việc | sky-design-orches, sky-leader-design-giai |
| 2 | Key Visual, bộ linh kiện nhận diện | Bộ KV | sky-design-1-kv |
| 3 | Mặt bằng khu sự kiện | Bản vẽ 2D | sky-design-2-layout |
| 4 | Thi công, in, trực tuyến, Sponsor Art | Danh mục, tệp in | sky-design-3-posm, sky-design-4-an-pham-in, sky-design-5-online, sky-design-6-sponsor-art |
| 5 | Kiểm nhận diện tài liệu mọi khối | Báo cáo kiểm | rj-design-8-kiem-soat-kv |
| 6 | Sản xuất, trọn gói bộ thiết kế giải | Bộ thiết kế | rj-design-production, sky-bo-thiet-ke-giai-chay |

### Race Director và Vice Race Director

Tác dụng: điều phối mọi khối vận hành, giữ chuẩn nghề, lịch tổng, bảng tổng triển khai chuyên môn; ngày đua là trung tâm điều hành.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Bộ đầu vào của giải (9 thư mục 01–09), kiểm đủ trước khi giao | Bộ đầu vào đã kiểm | sky-race-director |
| 2 | Ra lệnh cho khối (giờ, hạn, nguồn, đầu ra), soát bài, hỏi chủ giải chỗ cần chốt | Lệnh, biên bản soát | sky-race-director |
| 3 | Bảng tổng triển khai chuyên môn (nội bộ, không gửi ra ngoài) | Bảng tổng | sky-race-director, rj-lop-van-hanh |
| 4 | Phó trên hiện trường: báo cáo ngày, danh sách kiểm đầu việc | Danh sách kiểm ngày | rj-vice-race-director |
| 5 | Ngày đua: lệnh trực tiếp cho các khối, đẩy lệnh vào task khối | Nhật ký lệnh | sky-race-director |
| 6 | Sau giải: tổng kết, bài học, cập nhật skill các khối | Báo cáo tổng kết | sky-tong-ket-sau-giai **(tài khoản)** |


**Sổ tay triển khai <MÃ GIẢI>** (chủ giải tạm chốt 06/12/2026): khi điều kiện tổ chức đã gần đủ, Race Director lấy sổ tay này làm khung, cộng khung nhân sự triển khai, để dựng sổ tay riêng cho giải. Sổ tay riêng 35 đến 40 trang, hình hoá tương tác giữa các khối; bộ thẻ là tệp đi kèm, số thẻ bằng số leader thật của giải (theo số trạm, vùng, chặng, cự ly), thẻ giao việc đủ kinh phí; chỗ thiếu thông tin thì đề xuất chờ duyệt có hoàn cảnh và lý do, không gợi ý được thì chữ đỏ `……` cho Giám đốc điền (sky-race-director, tệp chuan-so-tay-trien-khai.md).
- Mỗi trạm 1 CP-leader cộng người địa phương. Zone-leader đi 3–4 trạm để báo, cuốn trạm và xử lý tình huống.
- Route-marker mỗi người 15–18 km, kiêm an toàn, cứu hộ và giữ dấu chặng (100 km cần 6 người).
- Đội quét cuối 2 người mỗi cự ly.
- Các leader hậu cần, kho bãi, logistic (kèm tổ bốc xếp), tính giờ và trọng tài, racekit và gửi đồ, dinh dưỡng đích, an ninh đích, y tế và cứu hộ, khu xuất phát (khi khác đích), lễ, media, trực tổng đài và bộ đàm.
- Mỗi leader một thẻ việc. Chi tiết: sky-race-director mục 6B và `references/khung-nhan-su-trien-khai.md`.
### Bán vé, đại lý (SALE-ORCHES)

Tác dụng: mở bán, mã giảm giá, đại lý, cổng bán vé bên thứ ba, đối soát, đẩy doanh thu.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Tạo trang giải, cự ly, mã giảm giá | Trang bán vé | sky-dung-landing-page-giai, sky-tao-dang-ky-van-dong-vien, sky-tao-ma-giam-gia (tài khoản) |
| 2 | Quản lý đại lý, trợ lý bán vé | Nhật ký đại lý | sky-quan-tri-dai-ly, sky-tro-ly-sale (tài khoản) |
| 3 | Đối soát đại lý và cổng bán vé | Biên bản đối soát | sky-doi-soat-dai-ly, sky-quan-ly-doi-soat-cong (tài khoản) |
| 4 | Cập nhật danh sách vận động viên tổng | Bảng gốc vận động viên | sky-cap-nhat-danh-sach-van-dong-vien (tài khoản) |
| 5 | Điều phối khối bán vé | — | sky-sale-orches — **CHƯA CÓ trong plugin**, cần gộp từ các skill trên |

### Marketing (MARKETING-ORCHES)

Tác dụng: truyền thông trước giải để bán vé — kế hoạch theo mốc ngày đua, bài đăng, quảng cáo, thư và tin Zalo hàng loạt, cộng đồng, KOL, báo chí, đóng chiến dịch. Thuộc Business Director, chạy cùng khối Bán vé. Hình ảnh tại giải do khối Truyền thông (MEDIA-ORCHES) làm rồi giao lại. Đầu vào: Key Visual, đợt giá và mã giảm giá, quyền lợi nhà tài trợ phải đăng. Đầu ra: kế hoạch, lịch đăng, chiến dịch quảng cáo, thư nháp, báo cáo chiến dịch.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Kế hoạch truyền thông và bán vé theo mốc ngày đua | Kế hoạch | rj-media-plan |
| 2 | Bài đăng mạng xã hội và thiết kế bài | Lịch đăng, bài | rj-media-post, sky-thiet-ke-poster-mang-xa-hoi (tài khoản) |
| 3 | Quảng cáo | Chiến dịch quảng cáo | rj-media-ads, sky-quang-cao-carousel-meta (tài khoản) |
| 4 | Thư, tin Zalo hàng loạt, quà sinh nhật (chỉ tạo nháp, gửi khi duyệt) | Chiến dịch nháp | rj-media-email, sky-gui-mail-hang-loat-resend, sky-gui-zns-oa, sky-gui-qua-sinh-nhat (tài khoản) |
| 5 | Cộng đồng, KOL, báo chí, thông cáo | Danh sách, thông cáo | rj-media-community, rj-media-kol, rj-media-press |
| 6 | Đóng chiến dịch, tổng kết số | Báo cáo chiến dịch | sky-ket-thuc-chien-dich (tài khoản) |

### Tài trợ (SPONSOR-ORCHES)

Tác dụng: trọn vòng đời tài trợ — chào nhãn, hợp đồng, ma trận quyền lợi, gian hàng, nghiệm thu, tái ký. Trong nhóm có nhà tài trợ, khối không tự nhắn mà qua người phụ trách tài trợ.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Hồ sơ mời tài trợ, báo giá, hợp đồng | Trang web, PDF, PowerPoint | sponsor-proposal, sky-ho-so-tai-tro (tài khoản) |
| 2 | Ma trận quyền lợi, bảng quyền lợi phải trả | Bảng trả dần | sponsor-rights |
| 3 | Gian hàng, tại giải | Bảng gian hàng | sponsor-onsite |
| 4 | Trả quyền lợi, nghiệm thu | Báo cáo nghiệm thu | sponsor-delivery |
| 5 | Chăm sóc, tái ký | Kế hoạch tái ký | sponsor-care |

### Tài chính (FINANCE-ORCHES)

Tác dụng: dự toán, thu và đối soát, tạm ứng và thanh toán, công nợ và thuế, quyết toán. Luật hai sổ: sổ chủ giải và sổ đơn vị khai thác ghi riêng.

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Dự toán từ thẻ giao việc, mua sắm, báo giá | Sổ dự toán | finance-budget |
| 2 | Thu, đối soát, hoá đơn giá trị gia tăng | Bảng đối soát | finance-revenue, sky-xuat-vat (tài khoản) |
| 3 | Tạm ứng 50% cho từng đội và từng trạm, đề xuất thanh toán theo mẫu chuẩn | Tờ đề xuất | finance-payment, sky-de-xuat-tam-ung (tài khoản) |
| 4 | Công nợ, thuế (thu mua nông sản cho hợp tác xã, trả thưởng có thuế) | Sổ công nợ | finance-debt-tax |
| 5 | Thanh toán sau giải từng trạm, nhà cung cấp; quyết toán, so sánh nhà thầu | Bảng quyết toán | finance-settlement |

### Khách thuê tổ chức (ACCOUNT-ORCHES) và Hỗ trợ khách (SUPPORT)

| Bước | Thẻ công việc | Đầu ra | Skill |
| --- | --- | --- | --- |
| 1 | Khách thuê tổ chức giải: báo giá, bộ in A4 trước buổi gặp, soát chéo với Tài trợ | Bộ báo giá | sky-account-orches — **CHƯA CÓ** |
| 2 | Trả lời hộp thư hỗ trợ, xử lý đổi cự ly, hoàn tiền | Thư trả lời | sky-hop-thu-ho-tro (tài khoản) |
| 3 | Gửi thư, tin Zalo hàng loạt (chỉ tạo nháp, gửi khi duyệt) | Chiến dịch nháp | sky-gui-mail-hang-loat-resend, sky-gui-zns-oa (tài khoản) |

## Ngày đua

Ngày đua chạy theo một vòng 60 phút do hai lịch tự động giữ: lịch cập nhật trang Live (khối Tính giờ) và lịch quét an toàn (khối An toàn). Race Director nhận báo cáo bảng và ra quyết định.

**Vòng mỗi 60 phút:**

1. Xuất dữ liệu chip từ hệ thống tính giờ, đăng lên trang Live nội bộ.
2. Đọc mẫu đăng ký bỏ cuộc (QR dán ở mọi trạm) — bắt buộc mỗi lượt.
3. Đối chiếu: đã điền bỏ cuộc mà hệ thống vẫn đang chạy; số đeo ghi nhầm; người sau người quét cuối; quá lâu chưa tới trạm kế; qua trạm sau giờ COT.
4. Đọc Zalo y tế, quét cuối, tính giờ, các trạm.
5. Gửi hai loại tin đã được phép sẵn vào hai nhóm tính giờ: nhờ ghi bỏ cuộc (không thêm lượt đọc) và cảnh báo ghi nhầm.
6. Báo Race Director bảng: ca khẩn, mẫu bỏ cuộc mới, ghi nhầm, xe đón, đếm theo cự ly, tin đã gửi. Ghi nhật ký để lượt sau không báo lại.

**Quyết định thuộc Race Director (không khối nào tự quyết):** cho ai đi tiếp hay giữ lại khi quá giờ COT; dừng hay loại vận động viên (cùng trọng tài trưởng); gia hạn giờ đóng đích; điều xe đón; cho người quay lại tìm.

**Luồng ca khẩn:** khối An toàn phát hiện → trưởng nhóm y tế gọi 3–4 lần vào số vận động viên và số người thân → không được thì báo đội Đường đua đi tìm, phạm vi tìm do khối An toàn chỉ → kết quả ghi vào nhật ký.

**Sau ngày đua, trước trao giải:** chốt danh sách an toàn (mọi người đã về đích, bỏ cuộc hoặc đã gọi được); đơn vị tính giờ trả kết quả; trọng tài trưởng ký danh sách giải; thẻ thứ hạng tạm thời phát ở đích.

## Sau giải

Sau giải có năm dòng việc chạy song song trong 30 ngày; việc cùng chung một đích là đóng sổ và cập nhật skill.

| Dòng việc | Việc | Khối | Skill |
| --- | --- | --- | --- |
| Thanh toán | Đọc lại nhóm trạm và nhà cung cấp, hỏi khoản chưa rõ, hỏi đồ mua thêm; bảng còn phải trả từng trạm | FINANCE | finance-settlement, sky-de-xuat-tam-ung (tài khoản) |
| Kết quả | Chốt kết quả, hợp đồng trả thưởng có thuế, khiếu nại | TIMING, FINANCE | rj-timing-referee, rj-timing-dispute, finance-debt-tax |
| Khách | Tin về đích, chứng nhận, bán ảnh, trả đồ quên | ATHLETE, MEDIA, LIVESCORE | rj-media-album, rj-athlete-care |
| Đối tác | Báo cáo Sở, thư cảm ơn xã, nghiệm thu nhà tài trợ, đối soát đại lý | LICENSE, SPONSOR, SALE | rj-license-local, sponsor-delivery, sky-doi-soat-dai-ly (tài khoản) |
| Kho và hồ sơ | Thu đồ về kho, kiểm tồn; lưu hồ sơ giải, chuyển bản cũ vào thư mục Old | LOGISTIC, DATA | rj-logistic-clean, rj-data-postrace |
| Tổng kết | Bài học từng khối, cập nhật skill và plugin | Race Director | sky-tong-ket-sau-giai **(tài khoản)** |

## Luật chung cho mọi khối

**Chữ và trình bày**

- Không viết tắt; chữ tắt nào cũng giải thích ở lần đầu, kể cả tên khối và tên cột.
- Nói và viết "giờ COT" thay "giờ cắt"; giờ COT là giờ muộn nhất phải RỜI trạm.
- Tài liệu gửi ra ngoài không có số phiên bản và không ghi "anh Đức chốt"; số phiên bản chỉ nằm ở cuối tên tệp.
- Tin Zalo: mỗi ý một dòng có gạch đầu dòng, xuống dòng bằng Shift+Enter.
- Mọi tài liệu phát hành (in, đăng, gửi người ngoài luồng, nộp chủ giải bằng PDF hay ảnh) theo đúng bộ Key Visual "CHUAN" của giải, nạp qua sky-design-1-kv, và qua cổng kiểm Key Visual trước khi phát hành (luật đầy đủ: sky-luat-lam-viec mục 13). Chưa có bộ chuẩn thì dừng, xin DESIGN bóc tách, không tự chế.

**Tệp và dữ liệu**

- Không ghi đè tệp cũ: bản mới thêm số phiên bản ở cuối tên, bản cũ chuyển vào thư mục "Old \<chủ đề>".
- Mọi tài liệu có bảng số phải qua một lượt soát lỗi độc lập trước khi giao.
- Đường dẫn GPX đã chia sẻ cho vận động viên không bao giờ đổi; cập nhật bằng chức năng tải phiên bản mới của Google Drive.
- Không chép số căn cước, hộ chiếu, số tài khoản ngân hàng, mật khẩu vào tài liệu, tin nhắn hay bộ nhớ.
- Số điện thoại cá nhân chỉ dùng nội bộ; đường dây nóng của giải được in công khai.

**Gửi ra ngoài**

- Chỉ gửi khi chủ giải bảo gửi; dòng đầu tin ghi rõ trợ lý khối nào.
- Đọc Zalo bằng tài khoản cá nhân trên Chrome, một tab, đóng ngay khi xong.
- Trong nhóm có nhà tài trợ: không tự trả lời, chuyển qua người phụ trách tài trợ.
- Tin cho chủ nhà trạm không ghi giờ xe tải.
- Không tự sửa dữ liệu trên hệ thống tính giờ; không tự quyết không xuất phát, dừng hay loại vận động viên.
- Luật tab Chrome: mở tab xong, dùng xong là đóng tab đó ngay; mỗi lúc chỉ giữ một tab do mình mở; gặp lỗi cũng đóng tab trước rồi mới báo; không đóng tab người dùng tự mở.
- Luật kiểm bản plugin: đầu mỗi phiên làm việc và trước khi dùng skill cho tài liệu phát hành, so số bản plugin đang cài với tệp "PHIEN BAN PLUGIN MOI NHAT.md" (trên máy ở thư mục Race Jungle, trên GitHub ở kho skypaths-ceo); hai tệp phải khớp nhau, mất mạng thì theo tệp trên máy; bản đang cài cũ hơn thì dừng, báo anh cài bản mới; kinh nghiệm mới thì gửi yêu cầu cho phiên giữ plugin, không sửa skill tại chỗ (sky-luat-lam-viec mục 14).

## Toàn bộ đấu nối của plugin

Mỗi tài khoản nhận plugin phải nối đủ các mục dưới đây trước khi chạy. Cột "Khối dùng" cho biết thiếu mục nào thì khối nào đứng.

### A. Tài khoản và nền

| Đấu nối | Dùng để | Khối dùng | Cách kiểm |
| --- | --- | --- | --- |
| Dự án Claude của giải | Tài liệu dự án, bộ nhớ dự án | Tất cả | Mở được danh sách tài liệu dự án |
| Plugin cài trên tài khoản | Skill và agent các khối | Tất cả | Thấy skill sky-race-director trong danh sách |
| Ứng dụng Claude trên máy tính, có thư mục kết nối | Đọc, ghi tệp hồ sơ giải trên máy | Tất cả | Liệt kê được thư mục hồ sơ giải |
| Bộ đầu vào của giải (9 thư mục 01–09) | Nguồn chuẩn cho mọi khối | Tất cả | Chạy công cụ kiểm bộ đầu vào, không báo thiếu |
| Bảng kênh liên lạc | Ai nhận tin qua Zalo, thư, Telegram | Tất cả | Có đủ đầu mối từng khối |

### B. Google

| Đấu nối | Dùng để | Khối dùng | Cách kiểm |
| --- | --- | --- | --- |
| Google Drive (Shared Drive của công ty, tài khoản 1@ultratrail.vn; mọi tệp lưu đúng chỗ theo `sky-luat-lam-viec/references/ban-do-shared-drive.md`) | Hồ sơ, GPX, ảnh, tệp in | Tất cả | Tìm được thư mục giải |
| Google Sheets | Mẫu đăng ký bỏ cuộc, bảng đầu mối, bảng gốc vận động viên | SAFE, TIMING, DATA, SALE | Đọc được tab câu trả lời mẫu bỏ cuộc |
| Gmail | Thư vận động viên, kế toán, Sở | ATHLETE, FINANCE, LICENSE, SUPPORT | Tìm được thư gần nhất |
| Google Calendar | Lịch họp, lịch tổng | Race Director | Đọc được lịch tuần |
| Google My Maps (đúng tài khoản) | Bản đồ nội bộ và công khai | COURSE, ATHLETE, MEDIA | Mở được bản đồ của giải |
| Google Drive cho máy tính | Công cụ thiết kế có đường dẫn cố định | DESIGN | Thư mục Drive hiện trong Finder |

### C. Trình duyệt và nhắn tin

| Đấu nối | Dùng để | Khối dùng | Cách kiểm |
| --- | --- | --- | --- |
| Claude in Chrome | Thao tác trang web có đăng nhập sẵn | Tất cả | Mở được tab mới |
| Zalo cá nhân trên Chrome | Đọc và gửi nhóm trạm, nhóm khối | Tất cả | Tiêu đề trang đúng tên tài khoản |
| Zalo thương hiệu (đường dây nóng) | Trả lời vận động viên, đại lý | ATHLETE, SALE, SUPPORT | Tiêu đề trang đúng tên thương hiệu |
| Telegram (script dùng chung) | Liên lạc Phó Race Director | Race Director | Gửi thử được một tin |
| Danh bạ, Tin nhắn trên Mac | Gửi tin SOS bằng SMS | SAFE, TIMING | Tìm được một liên hệ |

Tệp khoá và phiên đăng nhập Telegram KHÔNG nằm trong plugin; mỗi tài khoản tự tạo của mình.

### D. Dữ liệu giải và hệ thống

| Đấu nối | Dùng để | Khối dùng | Cách kiểm |
| --- | --- | --- | --- |
| Cơ sở dữ liệu đăng ký (chỉ đọc) | Danh sách vận động viên | DATA, SALE, ATHLETE | Tải được danh sách một giải |
| Trang quản trị Race Jungle (giao diện lập trình) | Trang giải, mã giảm giá, đại lý | SALE | Đọc được danh sách giải |
| Hệ thống phát bộ số đeo | Check-in, quét mã QR | RACEKIT | Chạy công cụ kiểm hệ thống phát |
| Trang quản trị đơn vị tính giờ (Timing Connect của Running Connect) | Dữ liệu chip, ghi bỏ cuộc | TIMING, LIVESCORE, SAFE | Mở được danh sách vận động viên của giải |
| Resend, Zalo ZBS | Thư và tin Zalo hàng loạt (chỉ nháp) | ATHLETE, MARKETING, SUPPORT | Tạo được một bản nháp |
| Trang web bán vé | Trang giải, giá | SALE | Mở được trang giải |
| Công cụ bản đồ (Mapbox, gpx.studio) | Tuyến, km, độ cao | COURSE | Tính được một quãng đường |
| Thư mục GPX đã chia sẻ | Tệp tuyến phát vận động viên | COURSE, ATHLETE | Đường dẫn không đổi |
| Artifact của Claude | Trang Live, tài liệu, bảng | TIMING, LIVESCORE, mọi khối | Đăng được một trang thử |
| Lịch tự động (tác vụ hẹn giờ) | Quét an toàn, cập nhật trang Live mỗi 60 phút | SAFE, TIMING | Thấy lịch trong danh sách |

### E. Máy và phần mềm

| Đấu nối | Dùng để | Khối dùng | Cách kiểm |
| --- | --- | --- | --- |
| Python 3 với openpyxl, python-docx, markdown, playwright | Dựng bảng, tờ Word, PDF | Tất cả | Chạy được công cụ dựng tờ đề xuất |
| LibreOffice | Chuyển Word sang PDF | FINANCE, LICENSE, STAFF | Xuất được một PDF |
| pdftotext, pdftoppm | Đọc, soát PDF | Tất cả | Đọc được một trang PDF |
| Phông chữ tiếng Việt của bộ nhận diện | Tệp in, thẻ | DESIGN, POSM, STAFF | Tệp in không lỗi dấu |

## Bài học từ Ultra Trail Cao Bằng 2026

| Việc đã xảy ra | Bài học | Đã đưa vào skill |
| --- | --- | --- |
| Giờ mở trạm các bản bảng trạm trước tính sai, phải chốt lại bản mới sát ngày | Một bảng trạm duy nhất là nguồn; mọi khối đọc từ đó, đổi bản thì báo hết các khối | sky-course-dich-vu-tram, sky-race-director |
| Ghi bỏ cuộc trên hệ thống tính giờ tự sinh thêm một lượt đọc sai | Không tự ghi; nhờ đơn vị tính giờ ghi và dặn không thêm lượt đọc | sky-timing-live-quan-tri, sky-safe-quet-an-toan-ngay-dua |
| Người ở trạm ghi tay nhầm số đeo (đảo chữ số) | Soát mọi dòng ghi tay mỗi lượt, cảnh báo ngay trong nhóm tính giờ | sky-timing-live-quan-tri |
| Danh sách lượt qua trạm không xếp theo giờ | Luôn sắp theo giờ trước khi suy trạng thái | sky-safe-quet-an-toan-ngay-dua |
| Nhiều người qua trạm sau giờ COT mà không ai giữ | Trạm phải có người cầm giờ COT; cảnh báo gửi Race Director quyết | sky-safe-quet-an-toan-ngay-dua |
| Tin báo lạc đường trong đêm không có người trả lời | Ngày đua cần ca trực đêm đọc nhóm y tế, nhóm quét cuối | sky-safe-quet-an-toan-ngay-dua |
| Hộ chiếu vận động viên nước ngoài nộp trễ sát hạn vùng biên giới | Nhắc theo đợt từ N−45; sau hạn thì báo rõ không được chạy | rj-license-border |
| Chở đồ bằng bán tải nhiều chuyến tốn công | Chỉ xe tải, mỗi trạm chở một lần, tách hai chặng kho nguồn → kho tổng → trạm | sky-logistic-tach-do-hai-chang (tài khoản) |
| Tờ tạm ứng dựng khung riêng bị trả về | Một mẫu chuẩn duy nhất, một trang A4, đúng kính gửi và ô ký | sky-de-xuat-tam-ung (tài khoản) |
| Trang Live có số điện thoại vận động viên | Trang nội bộ chỉ chia theo tên người; trang công khai tách riêng | sky-timing-live-quan-tri, sky-livescore-orches (đề xuất) |

## Đóng gói plugin chuyển sang tài khoản Sky Paths

Chọn: **một plugin gộp tất cả** (vận hành, kinh doanh, các skill riêng của tài khoản). Dữ liệu từng giải KHÔNG nằm trong plugin mà nằm trong một tệp hồ sơ giải riêng, để plugin dùng lại cho mọi giải.

**Tám bước**

1. **Kiểm kê.** Liệt kê mọi skill, agent đang có: plugin Race Director, plugin Business Director, các skill chỉ có trên tài khoản (đánh dấu "tài khoản" trong các bảng trên), plugin An toàn vừa đóng. Ghi bản mới nhất của từng skill.
2. **Gộp.** Một thư mục plugin, chia skill theo khối; bỏ bản trùng, giữ bản mới nhất.
3. **Tạo skill còn thiếu.** Các dòng "CHƯA CÓ" trong tài liệu này (còn Khách thuê tổ chức và điều phối Bán vé; prompt ở mục "Prompt dựng skill còn thiếu").
4. **Tách dữ liệu giải.** Đưa tên người, số điện thoại, tên nhóm Zalo, đường dẫn thư mục, mã giải ra khỏi skill, vào tệp hồ sơ giải. Skill đọc tệp này khi chạy.
5. **Gỡ bí mật.** Quét toàn bộ plugin: không còn mật khẩu, khoá truy cập, tệp phiên Telegram, số tài khoản ngân hàng, số căn cước, hộ chiếu, đường dẫn cá nhân.
6. **Bảng đấu nối.** Kèm mục "Toàn bộ đấu nối của plugin" ở trên thành tệp hướng dẫn cài; tài khoản nhận tự nối bằng đăng nhập của mình.
7. **Kiểm và chạy thử.** Kiểm cấu trúc plugin; cài trên một tài khoản thử; chạy mỗi khối một việc mẫu với hồ sơ giải giả.
8. **Bàn giao.** Gửi tệp plugin, tài liệu này, mẫu hồ sơ giải trống. Buổi hướng dẫn mở một giải mới từ đầu. Ghi số phiên bản plugin để cập nhật sau.

**Không chuyển sang:** bộ nhớ của tài khoản hiện tại, nhật ký nhóm Zalo, dữ liệu vận động viên, các lịch tự động đang chạy.

## Prompt dựng skill còn thiếu

Còn 2 skill chưa có: sky-sale-orches và sky-account-orches. Ba skill sky-livescore-orches, sky-dropbag-van-hanh, sky-tong-ket-sau-giai đã lưu ở tài khoản ngày 01/12/2026, còn phải gộp vào plugin. Dán nguyên prompt dưới đây vào đúng task của khối.

### Dán vào task "\[skill\] RJ B - Layer: SALE-ORCHES"

```
Dựng skill sky-sale-orches: điều phối khối Bán vé (SALE-ORCHES) dưới Business Director, dùng cho mọi giải Race Jungle / Sky Paths và đóng gói được để bán cho ban tổ chức khác.

Đọc trước:
- Bộ nhớ task này, khung bản 1 trong "Documents/Claude/Projects/Race Jungle/RJ B - Layer SALE-ORCHES/" (PDF, checklist 64 việc, 8 đội Sale 0-Brand đến Sale 7-Support), bảng kiểm kê "Chuan bi chuyen skill Dai ly sang plugin BD_20261119_v1.pdf".
- Sổ tay vận hành Race Jungle – Sky Paths, mục "Bán vé, đại lý (SALE-ORCHES)" và "Bài học từ Ultra Trail Cao Bằng 2026".
- Báo cáo tổng kết Ultra Trail Cao Bằng 2026, khối Bán vé.

Skill phải gộp, không viết lại, các skill đang có ở tài khoản: sky-dung-landing-page-giai, sky-tao-dang-ky-van-dong-vien, sky-tao-ma-giam-gia, sky-quan-tri-dai-ly, sky-tro-ly-sale, sky-doi-soat-dai-ly, sky-quan-ly-doi-soat-cong, sky-cap-nhat-danh-sach-van-dong-vien, sky-gui-mail-hang-loat-resend, sky-gui-zns-oa, sky-hop-thu-ho-tro. Mỗi thẻ việc ghi rõ gọi skill nào.

Nội dung skill:
1. Luật: không viết tắt; không gửi gì ra ngoài khi anh Đức chưa bảo gửi; không ghi số tài khoản ngân hàng; không đổi dữ liệu hệ thống bán vé khi chưa được duyệt; tên miền, nhãn hiệu, pháp nhân là biến để ban tổ chức khác thay.
2. Bảy đội con anh Đức đã chọn: Giá vé và mã khuyến mại; Đại lý; Cổng riêng của một ban tổ chức; Báo cáo doanh thu hằng ngày; Đẩy bán qua thư và tin nhắn; Trợ lý sale nhóm đại lý; Hộp thư hỗ trợ khách. Không làm cổng bên thứ ba iRace, ActiUp.
3. Lịch theo mốc ngày đua N: mở bán, các đợt giá, chốt đại lý, chốt danh sách, đối soát sau giải. Mỗi mốc ghi việc, đầu ra, người duyệt.
4. Bài học Cao Bằng 2026: đơn đại lý treo lâu vì chưa rõ người duyệt, nên phải có lịch duyệt đơn hằng tuần và tên người chịu trách nhiệm.
5. Đầu ra nộp Business Director, nơi lưu, cách đặt tên tệp có số phiên bản cuối tên.
6. Lỗi đã mắc, không lặp lại.

Cách làm:
- Trước khi viết, liệt kê các câu còn chờ anh Đức trong khung bản 1 (7 câu) và bảng kiểm kê 19/11 (4 câu), hỏi một lần bằng câu hỏi lựa chọn. Câu nào anh Đức đã trả lời trong bộ nhớ thì không hỏi lại.
- Viết SKILL.md tiếng Việt, ngắn, theo đúng khuôn các skill sky-tong-ket-sau-giai, sky-dropbag-van-hanh.
- Cho một agent độc lập soát: đủ đội con, đủ skill gộp, không lộ thông tin bảo mật, không có số phiên bản trong nội dung gửi ra ngoài.
- Đề xuất bằng thẻ lưu skill (propose_skills) để anh Đức duyệt. Không tự sửa skill khác.
```

### Dán vào task "\[skill\] RJ B - Layer: ACCOUNT-ORCHES"

```
Dựng skill sky-account-orches: khối Khách hàng thuê Sky Paths tổ chức giải (ACCOUNT-ORCHES) dưới Business Director. Khách ở đây là đơn vị muốn tổ chức giải và thuê Sky Paths làm, không phải nhà tài trợ, không phải đại lý.

Đọc trước:
- Bộ nhớ task này, khung khối bản 2 và sổ khách bản 2 trong "Documents/Claude/Projects/Race Jungle/RJ BD - Business Director/Account-Orches/".
- Hồ sơ mẫu ba khách: Côn Sơn - Kiếp Bạc 2027 (Gieo Mầm Xanh), Sa Pa mùa nước đổ 2027, Kizuna Ekiden 2027 (bộ in A4 báo giá 22/11, ghi chú buổi gặp 23/11).
- Sổ tay vận hành Race Jungle – Sky Paths, mục "Khách thuê tổ chức (ACCOUNT-ORCHES) và Hỗ trợ khách (SUPPORT)".

Nội dung skill:
1. Luật: báo giá và hợp đồng đứng tên Công ty Cổ phần Sky Paths; không viết tắt; không ghi số phiên bản trong tài liệu gửi khách; không gửi gì khi anh Đức chưa bảo gửi; trong nhóm Zalo có khách thì không tự nhắn, nhắn riêng Lê Tiến Đức để Tiến Đức trả lời khách; Telegram dùng script chung rj-telegram, dòng đầu "[Trợ lý khối Khách hàng tổ chức giải (ACCOUNT-ORCHES) của anh Đức]".
2. Bốn đội con anh Đức đã chọn: Tiếp nhận và tư vấn; Báo giá và dự toán; Hợp đồng và pháp lý; Điều phối dự án với khách. Không làm nghiệm thu, quyết toán, tái ký.
3. Quy trình từ lúc khách hỏi đến lúc ký: thông tin phải hỏi khách, khuôn báo giá và dự toán, khuôn hợp đồng, bàn giao cho Race Director và các khối khi đã ký.
4. Luật bộ in A4: trước mỗi buổi gặp khách phải có bộ in A4 đã soát chéo số liệu với SPONSOR-ORCHES (bài học lỗi ô Fanpage 35 triệu, đúng là 65 triệu ở bộ Kizuna).
5. Sổ khách: mỗi khách một mục, trạng thái, bước tiếp theo, hạn.
6. Lỗi đã mắc, không lặp lại.

Cách làm:
- Trước khi viết, liệt kê 6 câu còn chờ anh Đức trong khung, hỏi một lần bằng câu hỏi lựa chọn. Câu nào đã có trả lời trong bộ nhớ thì không hỏi lại.
- Viết SKILL.md tiếng Việt, ngắn, theo khuôn các skill sky-tong-ket-sau-giai, sky-dropbag-van-hanh.
- Cho một agent độc lập soát số liệu mẫu báo giá và luật gửi ra ngoài.
- Đề xuất bằng thẻ lưu skill (propose_skills) để anh Đức duyệt. Không tự sửa skill khác.
```

## Bảng chữ

| Chữ | Nghĩa |
| --- | --- |
| ORCHES (Orchestrator) | Khối điều phối một mảng việc, chạy bằng skill và agent riêng |
| Race Director | Giám đốc đường đua, điều phối mọi khối vận hành |
| Vice Race Director | Phó Giám đốc đường đua, chạy việc tại hiện trường |
| Business Director | Giám đốc kinh doanh, điều phối bán vé, marketing, tài trợ, tài chính |
| CP (checkpoint) | Trạm trên đường chạy |
| Giờ COT | Giờ muộn nhất vận động viên phải rời trạm |
| DNF | Bỏ cuộc giữa chừng |
| DNS | Đăng ký nhưng không xuất phát |
| DSQ | Bị loại |
| SOS | Đường dây an toàn, y tế của giải |
| Racekit | Bộ số đeo và đồ phát cho vận động viên |
| Bib | Số đeo có gắn chip tính giờ |
| Dropbag | Túi đồ vận động viên gửi để nhận lại ở trạm hoặc đích |
| Sweeper | Người quét cuối, đi sau vận động viên cuối cùng |
| GPX | Tệp tuyến đường chạy cho đồng hồ, điện thoại |
| KV (Key Visual) | Hình nhận diện chính của giải |
| POSM | Vật phẩm trưng bày tại hiện trường |
| KOL | Người có ảnh hưởng trên mạng xã hội |
| ZBS | Mẫu tin Zalo gửi hàng loạt của Zalo Business |
| Flycam | Máy bay không người lái quay chụp |
| N−120 | 120 ngày trước ngày đua |
| (tài khoản) | Skill hiện chỉ có trên tài khoản Race Jungle, sẽ gộp vào plugin |
| CHƯA CÓ | Skill cần tạo trước khi đóng gói |
