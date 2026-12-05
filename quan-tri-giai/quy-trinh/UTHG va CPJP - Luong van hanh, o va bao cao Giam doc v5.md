# UTHG và CPJP: luồng vận hành, các "o" và báo cáo Giám đốc (bản 3)

Ngày soạn: 05/12/2026, giờ Việt Nam. Bản nháp nội bộ, không gửi ra ngoài.
Nguồn: plugin "sky-paths-quan-tri-giai" bản 0.4.0 (tên cũ "race-jungle-van-hanh-giai" bản 0.3.1, đổi tên 05/12/2026) (skill `sky-tao-du-an-giai`, danh sách khối `khoi.json`, "Sổ tay vận hành giải chạy Race Jungle - Sky Paths", skill `sky-race-director` bản V1.7RJ, skill `sky-business-director`).

Từ dùng trong tài liệu:
- **Luồng**: một task riêng trong project của giải, đặt tên "<MÃ GIẢI> - <KHỐI>". Mỗi luồng là một khối việc.
- **o**: orchestrator, tức người điều phối của một luồng (trong skill gọi là ORCHES, tức khối điều phối). Mỗi o quản 3 đến 7 đội con, mỗi đội con dùng một skill.
- **Giám đốc**: người chốt cuối. Trong skill, đây là chủ giải (anh Đức) hoặc giám đốc công ty (xem điểm chưa rõ số 3 ở cuối tài liệu).
- **Giờ COT** (cut-off time): giờ muộn nhất vận động viên phải RỜI trạm.

---

## 1. Sơ đồ: ai quản ai

```
                          GIÁM ĐỐC (chủ giải)
                     chốt số, chốt người, duyệt mọi thứ gửi ra ngoài
                                   │
          ┌────────────────────────┼─────────────────────────┐
   RACE DIRECTOR ◄──── VICE RD     │              BUSINESS DIRECTOR
   (vận hành, 16 o)   (phó hiện trường)           (kinh doanh, 6 o)
          │                                                 │
  COURSE o · LOGISTIC o · PURCHASE o · STAFF o       SALE o · MARKETING o
  SAFE o · TIMING o · LIVESCORE o · DATA o           SPONSOR o · FINANCE o
  ATHLETE o · RACEKIT o · DROPBAG o · CEREMONY o     ACCOUNT o · SUPPORT o
  MEDIA o · POSM o · LICENSE o · DESIGN o
```

Mỗi giải có 25 luồng: 3 luồng Director (Race Director, Vice Race Director, Business Director) và 22 luồng o.
- Giải UTHG: 25 luồng "UTHG - …".
- Giải CPJP: 25 luồng "CPJP - …".

Hai giải chạy ở hai project riêng. Luồng của giải này không đọc được bộ nhớ của giải kia, nên mọi bối cảnh chung phải nằm trong tài liệu của từng project.

---

## 2. Prompt tạo luồng

### 2.1. Prompt tổng: dán vào một phiên Claude có Claude in Chrome trên máy Mac

Phiên đám mây hiện tại không điều khiển được Chrome, nên prompt này phải chạy trên máy Mac. Dán nguyên văn, chạy lần lượt từng giải.

```
Dùng skill sky-tao-du-an-giai. Đọc sky-luat-lam-viec trước.

Việc: tạo đủ 25 luồng (task) cho HAI project đã có sẵn trên claude.ai là UTHG và CPJP.
Hai project mới có tên, chưa có task. Làm xong UTHG, kiểm xong, rồi mới làm CPJP.

Với mỗi project:
1. Mở https://claude.ai/projects trong một tab mới. Tìm đúng project theo tên, kiểm tên từng ký tự, rồi ghi lại địa chỉ project.
2. Kiểm phần Instructions và ba tài liệu bối cảnh: "<MÃ> - Boi canh va luat tu project Race Jungle", "<MÃ> - Thong tin giai", "So tay van hanh giai chay Race Jungle - Sky Paths". Thiếu cái nào thì soạn theo mẫu trong skill, tải lên, và bật "Use account memory".
3. Sinh lời mở bằng scripts/tao_lenh_trinh_duyet.py theo references/khoi.json, rồi tạo 25 task theo từng lô 3 task.
4. Tên task đúng dạng "<MÃ> - <KHỐI>", giữ từng ký tự. Mỗi luồng khối do một orchestrator chạy, tôi gọi là "o".
5. Kiểm cuối: chờ 10 giây, mở lại trang project, bấm "Show more", đếm đủ 25 task và soát tên từng task. Xong thì đóng tab.

Luật: không gửi gì ra ngoài; không chạy mã JavaScript trên claude.ai; mỗi bước chờ tối đa 10 giây.
Báo tôi bằng tiếng Việt, không viết tắt: đường dẫn bấm được của hai project, danh sách 25 task mỗi giải, và những skill có ghi trong lời mở nhưng chưa có trong tài khoản.

Thông tin giải (thiếu mục nào thì hỏi tôi một lần, gộp các câu):
- UTHG: tên đầy đủ …, ngày đua …, địa điểm …, các cự ly …, đơn vị tổ chức …
- CPJP: tên đầy đủ …, ngày đua …, địa điểm …, các cự ly …, đơn vị tổ chức …
```

### 2.2. Hướng dẫn project (Instructions): mỗi giải một bản

Thay `<MÃ>` bằng UTHG hoặc CPJP, rồi điền các chỗ trong ngoặc nhọn.

```
<TÊN GIẢI> (<MÃ>) — dự án làm thật. Giải <NGÀY> tại <ĐỊA ĐIỂM>; cự ly <CỰ LY>. Đơn vị tổ chức: <ĐƠN VỊ>. Chủ giải: anh Đặng Quang Đức.

Cách làm lấy từ dự án đào tạo skill mẫu Ultra Trail Cao Bằng 2026 (project Race Jungle). Project này không đọc được bộ nhớ của project Race Jungle: đọc tài liệu "<MÃ> - Boi canh va luat tu project Race Jungle", "<MÃ> - Thong tin giai" và "So tay van hanh giai chay Race Jungle - Sky Paths" trước khi làm.

Task trong project đặt tên "<MÃ> - <TÊN KHỐI>", giữ nguyên từng ký tự. Mỗi task là một luồng do một orchestrator ("o") điều phối: gọi đúng skill của khối ghi trong sổ tay; skill chưa có thì báo, không tự chế.

Luật ngắn: trả lời tiếng Việt, gọi "anh"; không viết tắt; hỏi trước khi giả định; không gửi gì ra ngoài khi anh Đức chưa bảo; không ghi đè tệp (số phiên bản cuối tên, bản cũ vào "Old ..."); không đưa số phiên bản vào tài liệu gửi ra ngoài; không ghi số tài khoản, căn cước, hộ chiếu; bảng số phải soát độc lập trước khi giao; đóng tab trình duyệt sau khi xong. Giờ Việt Nam.
```

### 2.3. Lời mở của từng luồng: khuôn chung

Script trong skill sinh lời mở theo khuôn dưới đây. Vai, danh sách skill và người ra lệnh của từng luồng lấy từ bảng ở mục 3.

```
Task này là "<MÃ> - <KHỐI>". Vai: <VAI>, cho giải <TÊN GIẢI> (<MÃ>). Đây là dự án làm thật.
Cách làm lấy lại từ dự án đào tạo skill mẫu Ultra Trail Cao Bằng 2026 trong project Race Jungle.
Skill của khối (gọi đúng skill khi làm việc tương ứng): <DANH SÁCH SKILL>.
Việc bây giờ:
(1) Đọc tài liệu của project: "<MÃ> - Boi canh va luat tu project Race Jungle", "<MÃ> - Thong tin giai", và mục "<MỤC SỔ TAY>" trong "So tay van hanh giai chay Race Jungle - Sky Paths".
(2) Trả lời ngắn: vai của task, danh sách skill sẽ dùng (skill nào chưa thấy trong tài khoản thì ghi rõ), và các câu cần hỏi anh Đức để bắt đầu.
(3) Chưa làm việc nào khác, chưa sửa tệp, chưa gửi gì ra ngoài. Chờ lệnh của <NGƯỜI RA LỆNH>.
```

Ví dụ: lời mở luồng "UTHG - COURSE-ORCHES"

```
Task này là "UTHG - COURSE-ORCHES". Vai: Đường đua — GPX thành tuyến, trạm, giờ COT, dịch vụ trạm, người trực, đánh dấu đường, quét cuối; nguồn số gốc là bảng trạm các cự ly, cho giải <TÊN GIẢI UTHG> (UTHG). Đây là dự án làm thật. ... Skill của khối: sky-course-lam-duong-chay, sky-course-ban-do-gpx-studio, sky-course-dich-vu-tram, rj-course-supply, sky-course-logistic, rj-course-crew, rj-course-marker, rj-course-setup, rj-course-sweep, rj-posm-signage, rj-logistic-clean, sky-design-orches. ... Chờ lệnh của anh Đức hoặc Race Director.
```

---

## 3. Từng luồng: kết quả phải nộp và skill dùng

Cột "Skill chưa có" là kết quả tôi đối chiếu ngày 05/12/2026 với plugin bản 0.3.1 (nay là sky-paths-quan-tri-giai bản 0.4.0, nội dung skill không đổi) trong phiên này. Một số skill có thể nằm trong tài khoản claude.ai mà chưa gộp vào plugin, nên luồng nào mở ra cũng phải tự kiểm lại.

### 3.1. Ba luồng Director

| Luồng | Nhận lệnh từ | Kết quả phải nộp | Skill đã có | Skill chưa có |
|---|---|---|---|---|
| RACE DIRECTOR | Giám đốc | Bộ đầu vào đã kiểm (9 thư mục); lệnh cho từng o; biên bản soát; lịch tổng; bảng tổng "TRIỂN KHAI CHUYÊN MÔN" (nội bộ, tối đa 4 trang); nhật ký ngày đua; báo cáo tổng kết | sky-race-director, sky-tong-ket-sau-giai, sky-luat-lam-viec, sky-itra-utmb, sky-dong-goi-plugin | rj-lop-van-hanh |
| VICE RD | Giám đốc hoặc Race Director | Báo cáo ngày trên hiện trường; checklist đầu việc ở các mảng được giao | sky-race-director, sky-luat-lam-viec | rj-vice-race-director |
| BUSINESS DIRECTOR | Giám đốc | Báo cáo ngày và báo cáo tuần về doanh thu, tài trợ, thu chi; danh sách chờ; lệnh cho 6 o kinh doanh | sky-business-director, sky-luat-lam-viec | (đủ) |

### 3.2. Mười sáu o vận hành (Race Director quản)

| Luồng o | Kết quả phải nộp | Skill đã có | Skill chưa có |
|---|---|---|---|
| COURSE o (Đường đua) | **Bảng số chung**, là nguồn số gốc cho mọi o: GPX phát vận động viên, biểu đồ độ cao, bảng trạm và giờ COT, thẻ trạm, danh mục đồ trạm, bảng ca người trực, thẻ đội đánh dấu và đội quét cuối, bản đồ My Maps | sky-course-lam-duong-chay, sky-course-ban-do-gpx-studio, sky-course-dich-vu-tram, sky-course-logistic, sky-design-orches | rj-course-supply, rj-course-crew, rj-course-marker, rj-course-setup, rj-course-sweep, rj-posm-signage, rj-logistic-clean |
| LOGISTIC o (Hậu cần) | Tờ bốc đồ hai chặng, lịch xe tải, phiếu xuất kho, thẻ đồ từng trạm, bảng nước, chỗ ở của đoàn | sky-logistic-tach-do-hai-chang | rj-logistic-storage, rj-storage, rj-logistic-transport, rj-logistic-stay, rj-logistic-clean |
| PURCHASE o (Mua sắm) | Danh mục nhu cầu mua của mọi o, báo giá, đơn hàng, biên bản nhận hàng, hồ sơ mua (Tài chính duyệt chi) | — | rj-purchase-demand, -vendor, -quote, -order, -receive, -docs |
| STAFF o (Nhân lực) | Bảng phân công, tuyển và đào tạo, chế độ, đi lại, bộ thẻ giao việc trưởng nhóm | sky-the-giao-viec-truong-nhom | rj-staff-orches, -recruit, -training, -travel, -pay |
| SAFE o (An toàn) | Kế hoạch y tế, cứu hộ, bảo hiểm, kịch bản khẩn cấp; ngày đua: bảng quét an toàn mỗi 60 phút, báo cáo người không hoàn thành (DNF) | sky-safe-quet-an-toan-ngay-dua, sky-bao-cao-an-toan-dnf | rj-safe-medical, -rescue, -insurance, -emergency, -alert |
| TIMING o (Tính giờ) | Đề xuất bộ số đeo có chip (tệp đề xuất và tệp thiết kế .ai), bảng thiết bị theo trạm, trang Live quản trị, trọng tài, khiếu nại | sky-timing-bib-chip, sky-timing-thiet-bi-tram, sky-timing-live-quan-tri | rj-timing-proposal, -points, -live, -referee, -dispute |
| LIVESCORE o (Kết quả trực tiếp) | Trang kết quả nội bộ và công khai, dữ liệu cho cảnh báo an toàn, tin về đích (chỉ nháp, gửi khi được duyệt) | sky-livescore-orches, sky-timing-live-quan-tri, sky-gui-zns-oa, sky-gui-mail-hang-loat-resend | (đủ) |
| DATA o (Dữ liệu) | Danh sách chốt cho vận hành và tính giờ, đối soát ghi danh, biểu mẫu đăng ký DNF, báo cáo số | sky-lay-du-lieu-he-quan-tri | rj-data-registration, -lists, -recon, -postrace, -report |
| ATHLETE o (Vận động viên) | Điều lệ, đồ bắt buộc, thông tin và sổ tay vận động viên, thông báo luật cự ly siêu dài (nếu có) | sky-hop-thu-ho-tro | rj-athlete-info, -engage, -journey, -booklet, -care |
| RACEKIT o (Phát bộ số đeo) | Kế hoạch túi và đóng gói, quầy phát, bàn kiểm đồ bắt buộc, check-in trực tuyến, mã QR nhận kit | — | rj-racekit-bag, -pack, -checkin, -system, -pickup, -crew |
| DROPBAG o (Gửi và trả đồ) | Bảng điểm gửi và nhận đồ theo cự ly, chuỗi túi đi và về, phần mềm một màn hình Nhận – Đảo – Trả | sky-dropbag-van-hanh | rj-dropbag-orches |
| CEREMONY o (Các buổi lễ) | Kịch bản lễ xuất phát, trao giải, bế mạc; sân khấu; người dẫn chương trình; khách mời; thẻ thứ hạng tạm thời | — | rj-ceremony-opening, -awards, -stage, -protocol, -charity |
| MEDIA o (Truyền thông tại giải) | Kế hoạch chụp, quay, flycam, phát trực tiếp; album ảnh; giao ảnh và clip cho MARKETING o | sky-danh-muc-kho-anh | rj-media-shoot, -live, -backstage, -album |
| POSM o (Vật phẩm hiện trường) | Danh mục thi công, in ấn, màn hình, logo nhà tài trợ, biển chỉ dẫn, vật phẩm kỷ niệm | — | rj-posm-build, -print, -screen, -sponsor, -signage, -souvenir |
| LICENSE o (Giấy phép) | Hồ sơ xin phép, công văn xã, biên phòng, flycam, bảo vệ nhãn hiệu (công văn mở bằng phần căn cứ) | — | rj-license-permit, -local, -border, -flycam, -brand |
| DESIGN o (Thiết kế) | Bộ nhận diện chính (KV, Key Visual), mặt bằng, ấn phẩm in và trực tuyến, Sponsor Art; kiểm nhận diện trên tài liệu của mọi o | sky-design-orches, sky-leader-design-giai, sky-design-1-kv … sky-design-6-sponsor-art, sky-bo-thiet-ke-giai-chay | rj-design-8-kiem-soat-kv, rj-design-production |

### 3.3. Sáu o kinh doanh (Business Director quản)

| Luồng o | Kết quả phải nộp | Skill đã có | Skill chưa có |
|---|---|---|---|
| SALE o (Bán vé, đại lý) | Trang giải, cổng đăng ký, mã giảm giá, đại lý, đối soát cổng và đại lý, số doanh thu | sky-sale-orches, sky-dung-landing-page-giai, sky-tao-dang-ky-van-dong-vien, sky-tao-ma-giam-gia, sky-quan-tri-dai-ly, sky-tro-ly-sale, sky-doi-soat-dai-ly, sky-quan-ly-doi-soat-cong, sky-cap-nhat-danh-sach-van-dong-vien | (đủ) |
| MARKETING o | Kế hoạch theo mốc ngày đua, lịch đăng, quảng cáo, thư và tin Zalo nháp, báo cáo chiến dịch, đóng chiến dịch | sky-thiet-ke-poster-mang-xa-hoi, sky-quang-cao-carousel-meta, sky-gui-mail-hang-loat-resend, sky-gui-zns-oa, sky-gui-qua-sinh-nhat, sky-ket-thuc-chien-dich | rj-media-plan, -post, -ads, -email, -community, -kol, -press |
| SPONSOR o (Tài trợ) | Hồ sơ chào tài trợ, hợp đồng, ma trận quyền lợi, gian hàng, nghiệm thu, tái ký | sky-ho-so-tai-tro | sponsor-proposal, sponsor-rights, sponsor-onsite, sponsor-delivery, sponsor-care |
| FINANCE o (Tài chính) | Dự toán, thu và đối soát, tạm ứng, thanh toán, công nợ và thuế, xuất hoá đơn, quyết toán (hai sổ riêng) | sky-xuat-vat, sky-de-xuat-tam-ung | finance-budget, -revenue, -payment, -debt-tax, -settlement |
| ACCOUNT o (Khách thuê tổ chức) | Tư vấn, báo giá, hợp đồng, điều phối dự án cho khách thuê | sky-account-orches | (đủ) |
| SUPPORT (Hỗ trợ khách) | Trả lời hộp thư, đổi cự ly, hoàn tiền; thư và tin hàng loạt (chỉ nháp) | sky-hop-thu-ho-tro, sky-gui-mail-hang-loat-resend, sky-gui-zns-oa | (đủ) |

**Tóm tắt skill:** 9 luồng có đủ skill, gồm 3 Director, LIVESCORE, SALE, ACCOUNT, SUPPORT, DESIGN (thiếu 2 skill phụ) và DROPBAG (thiếu 1). Bảy luồng chưa có skill riêng nào: PURCHASE, RACEKIT, CEREMONY, POSM, LICENSE, và gần như toàn bộ STAFF, DATA. Các luồng thiếu skill vẫn chạy được theo thẻ công việc trong sổ tay. Khi làm xong một việc thật thì o đề xuất dựng skill, theo vòng: đội làm → o sửa → Race Director duyệt → Giám đốc bấm lưu.

---

## 4. Các o quản trị luồng và tương tác với nhau ra sao

### 4.1. Một o quản luồng của mình

1. Mỗi lần mở việc: đọc bộ nhớ luồng, đọc tài liệu project, kiểm tệp sắp sửa có bị ai sửa sau lần cuối không.
2. Chia việc cho đội con, mỗi đội con gọi đúng một skill. Mỗi o phải liệt kê được skill và đội con mình quản, kèm việc làm, đầu vào, đầu ra, mục kiểm và giới hạn của từng đội.
3. Lưu bản mới, không ghi đè: số phiên bản ở cuối tên tệp, bản cũ vào thư mục "Old <chủ đề>".
4. Tài liệu có bảng số phải cho một agent độc lập soát trước khi nộp.
5. Ghi hồ sơ luồng vào kho tài liệu chung của dự án, để Director đọc nhanh mà không phải mở luồng.

### 4.2. Đường đi của một lệnh

```
Giám đốc ──► Director ──► o ──► đội con (skill) ──► o soát ──► Director soát ──► Giám đốc chốt
```

- Lệnh của Director có khuôn: `[Lệnh Race Director <giờ> <ngày>] · ý Giám đốc nguyên văn · việc đánh số · tệp nguồn (đường dẫn đầy đủ, bản mới nhất) · đầu ra và nơi lưu · hạn · "không gửi gì ra ngoài" · ghi luật mới vào skill nào`.
- Lệnh được lưu thành tệp "LENH RD <ngày> <giờ> - <KHỐI> - <việc>.md". Không dán lệnh qua bộ nhớ tạm của máy.
- Director đặt giờ tự kiểm lại. Đến giờ thì mở tệp ra soát, không tin báo cáo.

### 4.3. Các o tương tác với nhau theo năm luật

1. **Một nguồn số.** COURSE o giữ bảng số chung (tuyến, trạm, giờ COT, lượt qua trạm). Mọi o khác đọc bảng này, không tự đặt số. Thứ tự là: Bộ đầu vào → COURSE o → mọi o khác.
2. **Không ra lệnh ngang.** o không giao việc trực tiếp cho o khác. o cần gì ở o khác thì nêu trong báo cáo, Director viết lệnh cho o kia. Business Director cần việc vận hành thì gửi lệnh vào luồng Race Director.
3. **Chuyển nhu cầu đúng chỗ.** Nhu cầu xe, ăn, ở chuyển sang LOGISTIC o. Nhu cầu mua chuyển sang PURCHASE o, và FINANCE o duyệt chi. Người địa phương chuyển sang LICENSE o làm công văn. Người cho mọi o lấy từ STAFF o. Mọi ấn phẩm qua DESIGN o kiểm nhận diện.
4. **Hai o cùng làm một sản phẩm.** Lệnh phải ghi rõ ai làm tệp nào, ai lấy dữ liệu của ai, bản dữ liệu số mấy. Ví dụ: TIMING o làm bộ số đeo từ tệp .ai của DESIGN o.
5. **Khi tuyến đổi bản.** COURSE o sửa bảng số chung và lập danh sách ảnh hưởng theo từng o. Race Director gửi mỗi o một lệnh ghi số bản cũ và mới. Soát đủ mọi o rồi mới báo Giám đốc.

Các cặp o phụ thuộc nhau nhiều nhất:

| o nộp đầu vào | o nhận | Đầu vào |
|---|---|---|
| COURSE | mọi o | Bảng số chung, lượt qua trạm, giờ COT |
| COURSE | LOGISTIC, PURCHASE | Danh mục đồ từng trạm |
| STAFF | COURSE, RACEKIT, DROPBAG, TIMING | Người và ca |
| DESIGN | TIMING, POSM, ATHLETE, MARKETING | Tệp nhận diện, tệp .ai |
| DATA | TIMING, RACEKIT, LIVESCORE | Danh sách vận động viên đã chốt |
| TIMING | LIVESCORE, SAFE | Dữ liệu chip |
| MEDIA | MARKETING | Ảnh, clip |
| SALE | DATA, FINANCE | Số ghi danh, doanh thu |
| mọi o | PURCHASE → FINANCE | Nhu cầu mua → duyệt chi |

### 4.4. Thư mục điều phối và đọc chéo (thêm 05/12/2026, plugin bản 1.0.0)

Các o phối hợp qua thư mục "00 Dieu phoi/" trong thư mục giải: bảng trạng thái (mỗi o sửa dòng của mình), hồ sơ luồng (mỗi o một tệp, ghi kết quả đã nộp kèm đường dẫn bản mới nhất), yêu cầu liên khối (luồng cần việc ghi tệp, Director đổi thành lệnh), bảng số chung (COURSE o giữ). Mọi luồng được ĐỌC CHÉO hồ sơ và kết quả của luồng khác cùng giải, không được sửa. Luật đầy đủ: mục 11 skill sky-luat-lam-viec; sổ tay mục "Phối hợp giữa các luồng".

### 4.5. Ngày đua: một vòng 60 phút

TIMING o đăng dữ liệu chip lên trang Live → SAFE o quét an toàn (người không hoàn thành, ghi nhầm, người sau đội quét cuối, người qua trạm sau giờ COT) → Race Director nhận bảng và quyết định. Các quyết định chỉ Race Director được làm: cho đi tiếp hay giữ lại khi quá giờ COT, loại vận động viên, gia hạn giờ đóng đích, điều xe đón.

---

## 5. Kết quả mỗi luồng báo cáo lên Giám đốc ra sao

### 5.1. Đường báo cáo

```
o ──(báo cáo vài dòng + đường dẫn tệp)──► Director ──(soát, gộp)──► Giám đốc
```

- o không báo thẳng Giám đốc, trừ khi Giám đốc mở luồng o và hỏi trực tiếp.
- Race Director gộp báo cáo của 16 o vận hành. Business Director gộp báo cáo của 6 o kinh doanh.
- Mọi bảng số trong báo cáo phải qua một agent soát độc lập trước khi gửi.

### 5.2. Báo cáo của một o gửi Director (mỗi lần xong việc)

```
[<MÃ> - <KHỐI> · báo cáo <giờ> <ngày>]
Lệnh: <số lệnh>
Đã xong: <việc> → <đường dẫn tệp bản mới>
Chưa xong: <việc> · lý do · hạn mới
Cần o khác: <o> · <cần gì>
Cần Giám đốc chốt: <câu hỏi>
Đề xuất skill: <tên skill> · <thêm hay sửa gì>
```

### 5.3. Báo cáo Director gửi Giám đốc

| Loại | Ai gửi | Khi nào | Nội dung |
|---|---|---|---|
| Báo cáo ngày, vận hành | Race Director | Mỗi tối (giờ do Giám đốc chọn) | Bảng trạng thái 16 o (xanh: đúng hạn · vàng: chậm · đỏ: tắc); việc xong trong ngày kèm đường dẫn; việc treo quá hạn; điểm cần chốt, đánh số; thẻ skill chờ lưu |
| Báo cáo ngày, kinh doanh | Business Director | Mặc định 18:00 | Doanh thu ngày và luỹ kế theo cự ly; tài trợ mới; thu chi trong ngày theo hai sổ; việc treo quá hạn |
| Báo cáo tuần | Cả hai Director | Mặc định thứ Hai 08:00 | Tiến độ theo lịch tổng N−120 … N+30; doanh thu so mục tiêu; tài trợ đã ký và đã thu; công nợ; danh sách việc cần chốt |
| Bảng tổng "TRIỂN KHAI CHUYÊN MÔN" | Race Director | Từ N−14 | Một bảng 4 trang A4 gom mọi trạm, đội, đầu mối, dự trù; không gửi ra ngoài |
| Ngày đua | Race Director | Mỗi 60 phút | Ca khẩn, người không hoàn thành mới, ghi nhầm, xe đón, số người theo cự ly; quyết định đã ra |
| Sau giải | Race Director | Trong 30 ngày | Báo cáo tổng kết, bài học từng o, skill cần sửa |

Kênh gửi: theo skill Business Director, báo cáo gửi bằng thư điện tử từ hộp thư của chủ tài khoản tới chính hộp thư đó. Kênh của Race Director chưa được chốt (xem điểm chưa rõ số 4).

Mỗi báo cáo gửi Giám đốc có một dòng cuối liệt kê **thẻ skill còn chờ lưu** (tên skill, số bản, ngày hiện thẻ), nhắc lại cho tới khi thẻ được lưu hoặc bị bỏ.

---

## 6. Điểm chưa rõ, cần anh/chị trả lời

1. **Mã giải**: là "UTHG" và "CPJP", hay "UTHG2026" và "CPJP2026"? Tên task phụ thuộc vào mã này.
2. **Chữ "o" trong tên task**: giữ dạng "UTHG - COURSE-ORCHES" như skill hiện tại, hay đổi thành "UTHG - COURSE o"? Đổi thì phải sửa `khoi.json` và skill `sky-tao-du-an-giai`.
3. **"Giám đốc" là ai**: chủ giải anh Đức, hay giám đốc công ty? Skill ghi rằng người chốt cuối là giám đốc công ty, còn chủ giải chỉ làm việc tới tầng o.
4. **Kênh và giờ báo cáo của Race Director**: thư điện tử, Zalo hay ngay trong luồng? Gửi lúc mấy giờ?
5. **Thông tin từng giải**: tên đầy đủ, ngày đua, địa điểm, cự ly, đơn vị tổ chức. Nếu có cự ly từ 100 km trở lên thì cần thêm luật nhận kit cho cự ly siêu dài.
6. **Có đủ 25 luồng cho cả hai giải không**: ví dụ một giải không có dịch vụ gửi đồ hay không có khách thuê tổ chức thì có thể bỏ bớt luồng.
