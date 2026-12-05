# Toàn bộ luồng làm việc trong plugin sky-paths-quan-tri-giai

Tài liệu chuẩn bị cho việc DẠY AI KINH DOANH · bản 3 · 05/12/2026 (giờ Việt Nam)

**Bản 2 đổi so với bản 1 (quyết định ngày 05/12/2026):** BỎ HẲN Brevo; mọi thư hàng loạt (bản tin, nhắc hạn, chăm sóc, tin về đích) chuyển sang Resend (skill `send-mass-mail`). Tên miền skypaths.vn ĐÃ xác minh trên Resend từ trước; hộp hỗ trợ và địa chỉ gửi thư chuyển sang support@skypaths.vn. Plugin chưa sửa; bảng việc cần sửa ở tệp "De xuat bo Brevo chuyen Resend".

Nguồn đọc: plugin **sky-paths-quan-tri-giai bản 0.4.2** (58 skill, tác giả Đặng Quang Đức). Trên máy còn plugin tên cũ **race-jungle-van-hanh-giai bản 0.3.1** — là bản cũ hơn, README bản 0.4.0 yêu cầu gỡ bản cũ để không trùng skill. Tài liệu này chỉ lấy theo bản 0.4.2.

Tệp gốc đã đọc: README, `rj-luat-lam-viec`, `rj-business-director`, `rj-race-director`, `rj-sale-orches`, `rj-account-orches`, `rj-tao-du-an-giai` (kèm `khoi.json` và "Sổ tay vận hành giải chạy Race Jungle - Sky Paths"), mô tả của cả 58 skill.

---

## 1. Bộ máy (ai ra lệnh cho ai)

```
                    CHỦ GIẢI (anh Đức) — chốt số, chốt người, duyệt mọi thứ gửi ra ngoài
                           │
           ┌───────────────┴────────────────┐
   BUSINESS DIRECTOR                    RACE DIRECTOR  (+ Phó Race Director)
   (kinh doanh, 6 khối)                 (vận hành, 16 khối)
           │                                   │
 SALE · MARKETING · SPONSOR ·         COURSE · LOGISTIC · PURCHASE · STAFF · SAFE ·
 FINANCE · ACCOUNT · SUPPORT-AGENT    TIMING · LIVESCORE · DATA · ATHLETE · RACEKIT ·
                                      DROPBAG · CEREMONY · MEDIA · POSM · LICENSE · DESIGN
```

- **Ô / luồng**: mỗi khối là một cuộc trò chuyện (task) riêng trong project của giải, tên `<MÃ GIẢI> - <KHỐI>`, ví dụ `CPJP2026 - SALE-ORCHES`.
- **ORCHES / "o"** (orchestrator — người điều phối): mỗi khối có 3–7 đội con, mỗi đội con một skill.
- **Ranh giới**: Business Director giữ tiền, vé, tài trợ, khách thuê tổ chức, marketing trước giải, hỗ trợ khách. Business Director **không ra lệnh thẳng** cho khối vận hành; cần gì thì gửi vào ô Race Director với dòng đầu `[Business Director gửi Race Director <giờ> <ngày>]`.
- **Hai pháp nhân, hai sổ**: Công ty Cổ phần Sky Paths (đơn vị khai thác — báo giá, hợp đồng khách, gian hàng) và Công ty Cổ phần Đường Đua Mới (chủ giải — giấy tờ gửi cơ quan nhà nước). Sổ sách ghi riêng, không gộp.

---

## 2. Luồng mở một giải mới (skill `rj-tao-du-an-giai`)

1. Hỏi đầu vào một lần: mã giải, tên đầy đủ, ngày đua, địa điểm, cự ly, đơn vị tổ chức, lấy đủ 25 ô hay một phần, điểm riêng của giải.
2. Kiểm project trùng tên trên claude.ai.
3. Soạn 3 tài liệu bối cảnh: hướng dẫn project, "Bối cảnh và luật", "Thông tin giải" + bản Sổ tay mới nhất.
4. Tạo project bằng Claude in Chrome: tên, mô tả, dán hướng dẫn, tải 3 tệp, bật bộ nhớ tài khoản.
5. Tạo thư mục điều phối `00 Dieu phoi/` trong thư mục giải (bảng trạng thái, hồ sơ luồng, yêu cầu liên khối, bảng số chung).
6. Tạo 25 ô theo đúng khuôn tên của dự án mẫu CPJP2026; mỗi ô có lời mở dạy vai "o", danh sách skill, đường dẫn thư mục.
7. Kiểm cuối: đủ 25 ô, tên đúng từng ký tự, mở ngẫu nhiên 3 ô kiểm vai; báo các skill còn thiếu.

**25 ô**: RACE DIRECTOR, VICE RD, BUSINESS DIRECTOR + 22 khối (16 vận hành + SALE, MARKETING, SPONSOR, FINANCE, ACCOUNT, SUPPORT-AGENT).

---

## 3. Đường đi của một việc

1. Chủ giải nói việc với Director.
2. Director tách việc, mỗi việc gán đúng một khối, viết lệnh theo khuôn:
   `[Lệnh Business Director <giờ> <ngày>] Gửi <tên ô>. Việc: … Đầu ra: … Hạn: … Chưa được gửi gì ra ngoài. Trả lời ngắn, đánh số.`
3. Director mở ô khối bằng Chrome (tab mới → "Show more" → kiểm tên ô từng ký tự → gõ lệnh trên một dòng → chụp màn hình kiểm → Enter → đóng tab).
4. Khối làm, lưu bản mới (không ghi đè), bảng số cho một agent độc lập soát.
5. Khối nộp vào `_Nop/` + cập nhật hồ sơ luồng + dòng của mình trong bảng trạng thái; báo Director theo khuôn 5 mục: đã xong (đường dẫn) · chưa xong · cần luồng khác · cần chốt · đề xuất skill.
6. Director mở tệp ra soát (không tin báo cáo), hỏi chủ giải điểm cần chốt.
7. Chỉ gửi ra ngoài khi chủ giải bảo gửi.

Tự hẹn kiểm lại 30 phút, tối đa 4 lần; không có trả lời thì ghi "việc treo" và báo trong báo cáo ngày.

**Phối hợp giữa các khối (từ 05/12/2026)**: các "o" không nhắn lệnh qua lại mà làm qua tệp trong `00 Dieu phoi/`:

| Tệp | Ai ghi | Dùng làm gì |
|---|---|---|
| `BANG TRANG THAI <MÃ>.md` | Mỗi o sửa dòng của mình | Ai đang làm gì, chậm đâu, chờ ai |
| `Ho so luong/<KHỐI>.md` | Chỉ o của khối đó | Vai, đội con, đầu vào cần, kết quả đã nộp kèm đường dẫn bản mới nhất |
| `Yeu cau lien khoi/YC <ngày> <giờ> - <TỪ> gui <TỚI> - <việc>.md` | Khối cần việc | Director đọc, đổi thành lệnh; khối nhận ghi trả lời cuối tệp |
| `Bang so chung/` | COURSE | Nguồn số duy nhất (tuyến, trạm, giờ COT) |

Được ĐỌC chéo mọi khối cùng giải, không được SỬA tệp khối khác.

---

## 4. KHỐI KINH DOANH — chi tiết (phần trọng tâm để dạy)

### 4.1 Bảng 6 khối dưới Business Director

| Khối | Việc chính | Skill đã có | Skill chưa có | Người duyệt |
|---|---|---|---|---|
| **Bán vé** (SALE-ORCHES) | Đợt giá, mã khuyến mại, đại lý, cổng bán, doanh thu hằng ngày, đẩy bán, đối soát | rj-sale-orches, create-race-homepage, create-registration, create-discount-code, manage-agencies, rj-tro-ly-sale, rj-doi-soat-dai-ly, rj-quan-ly-doi-soat-cong, update-master-race-data | — | Lê Tiến Đức (đơn đại lý, thứ Hai); giá và mã: chủ giải |
| **Marketing trước giải** (MARKETING-ORCHES) | Kế hoạch theo mốc ngày đua, bài đăng, quảng cáo, thư và tin Zalo hàng loạt (chỉ nháp), cộng đồng, người có ảnh hưởng, báo chí, đóng chiến dịch | rj-social-post-design, set-metaad-carousel, send-mass-mail (Resend), send-oa-zns, send-birth-gift-to-users, rj-ket-thuc-chien-dich | kế hoạch, bài đăng, quảng cáo, thư, cộng đồng, người có ảnh hưởng, báo chí (7 skill) | Chủ giải (mọi bài, mọi thư) |
| **Tài trợ** (SPONSOR-ORCHES) | Chào nhãn, báo giá, hợp đồng (sửa từ khuôn), ma trận quyền lợi, gian hàng, nghiệm thu, tái ký | rj-sponsor-proposal, rj-nhom-sponsor-deal, rj-design-6-sponsor-art | quyền lợi, tại giải, nghiệm thu, chăm sóc và tái ký (4–5 skill) | Chủ giải |
| **Tài chính** (FINANCE-ORCHES) | Dự toán, thu và đối soát, hoá đơn giá trị gia tăng, tạm ứng 50%, thanh toán, công nợ và thuế, quyết toán; hai sổ | rj-de-xuat-tam-ung, sky-xuat-vat | dự toán, thu, thanh toán, công nợ thuế, quyết toán (5 skill) | Chủ giải (mọi khoản chi, mọi chuyển tiền) |
| **Khách thuê tổ chức** (ACCOUNT-ORCHES) | Khách thuê Sky Paths tổ chức giải: tư vấn, báo giá, hợp đồng, bộ in A4 trước buổi gặp, sổ khách | rj-account-orches | — | Chủ giải |
| **Hỗ trợ khách** (SUPPORT-AGENT) | Hộp thư support, kiểm đơn, đổi cự ly, hoàn tiền, vận động viên nước ngoài | rj-support-hop-thu, get-race-data, create-registration | — | Chủ giải (hoàn tiền, đổi tiền) |

### 4.2 Lịch kinh doanh theo ngày đua (N = ngày đua)

| Mốc | Việc | Khối dẫn |
|---|---|---|
| N−120 → N−90 | Mở bán (trang giải, bảng giá các đợt, mã đợt đầu, mở đại lý), chào tài trợ, dự toán khung | SALE, SPONSOR, FINANCE |
| N−90 → N−60 | Đổi đợt giá 1→2, kế hoạch truyền thông theo mốc, ký nhãn chính | SALE, MARKETING, SPONSOR |
| N−60 → N−30 | Đợt giá cuối, quảng cáo, ma trận quyền lợi gửi Thiết kế, dự toán bản chuẩn | SALE, MARKETING, SPONSOR, FINANCE |
| N−30 → N−14 | Đóng bán, chốt đại lý, chốt danh sách vận động viên, thư thông báo, tạm ứng 50% | SALE, SUPPORT, MARKETING, FINANCE |
| N−14 → N−1 | Chốt danh sách cuối gửi Race Director, gian hàng, hoá đơn tài trợ | SUPPORT, SPONSOR, FINANCE |
| N+1 → N+30 | Nghiệm thu tài trợ, đóng chiến dịch, đối soát đại lý và cổng, thanh toán, quyết toán hai sổ | SPONSOR, MARKETING, SALE, FINANCE |

Mỗi mốc đổi đợt giá: 3 ngày trước nhắc hết đợt qua thư và Zalo; đúng mốc tạo mã đợt mới.

### 4.3 Nhịp lặp cố định

| Nhịp | Việc | Kênh |
|---|---|---|
| Mỗi 60 phút, 07:00–23:00 | Quét tin nhân viên hỏi (Zalo cá nhân trên Chrome, Telegram, Messenger) | Hỗ trợ trong phạm vi 6 khối; việc vận hành chuyển Race Director |
| Hằng ngày 18:00 | Báo cáo chủ giải: doanh thu ngày và lũy kế theo cự ly, tài trợ mới, thu chi hai sổ, việc treo | Thư Gmail gửi chính chủ tài khoản; doanh thu bán vé qua Telegram |
| Thứ Hai 08:00 | Báo cáo tuần: doanh thu so mục tiêu, tài trợ đã ký / đã thu, công nợ hai sổ, danh sách chờ, việc cần chốt | Thư Gmail |
| Thứ Hai | Lê Tiến Đức duyệt đơn đại lý còn chờ; đơn treo quá một tuần báo Business Director | Hệ quản trị Race Jungle |
| Sáng hằng ngày 06:45 / 07:00 / 07:10 | Quà sinh nhật: tạo mã theo cấp thành viên → gửi thư → gửi Zalo ZNS | send-birth-gift-to-users |
| Hằng tuần | Cập nhật bảng chủ vận động viên RJ_CRM_Data_MASTER | update-master-race-data |

### 4.4 Các quy trình con quan trọng

**Bán vé — đại lý (4 bước mỗi đại lý):** kiểm đối soát đại lý gửi → sai thì hỏi lại → đúng thì xác nhận và đề nghị thanh toán → nhập nốt suất thiếu. Bảng tiền gửi chủ giải xác nhận trước khi nhập; thư xác nhận gửi sau khi đại lý chuyển tiền.

**Bán vé — nhập danh sách:** mỗi vận động viên một đơn; loại trùng trong đúng giải bằng 4 khoá (căn cước, thư, 9 số cuối điện thoại, họ tên bỏ dấu). Suất tặng phải đưa giá về 0 đồng rồi mới duyệt.

**Bán vé — báo cáo doanh thu:** tính theo ngày khách mua (không theo ngày nhập hay ngày tiền về); doanh thu trang web lấy từ đơn thật trên nền bán hàng, không lấy số nhập tay.

**Khách thuê tổ chức — từ lúc hỏi tới lúc ký:**
1. Tiếp nhận: ai đứng tên chủ giải, nhà đầu tư, địa điểm, ngày, cự ly, số người, ngân sách, mục đích riêng, cấp chính quyền xin phép, doanh thu vé và tài trợ thuộc ai → ghi sổ khách.
2. Báo giá từ khuôn Excel 4 trang (gói cơ bản theo đầu người, tuỳ chọn, dự toán thu – chi, chính sách chuỗi); giá vốn lấy từ Tài chính; soát công thức từng dòng; chủ giải duyệt biên lợi nhuận.
3. Bộ in A4 trước buổi gặp (báo giá, hồ sơ tài trợ, ghi chú cho chủ giải) — soát chéo số với khối Tài trợ.
4. Hợp đồng sửa từ khuôn đã ký, chỗ chưa biết tô vàng.
5. Ký xong bàn giao: Race Director, khối Giấy phép, Leader Design, Bán vé, Tài trợ, Tài chính. Một đầu mối với khách suốt dự án (đầu mối trên giấy tờ: ông Nguyễn Minh Hải; pháp nhân Sky Paths).

**Hỗ trợ khách:** Business Director không tự xác nhận đơn hay gửi thư thay; giao ô Hỗ trợ khách kèm bối cảnh, số liệu đã kéo, điều cấm (không tạo trùng, không xác nhận lại, không đụng suất huỷ).

**Gửi hàng loạt (Resend, Zalo ZNS — đã bỏ Brevo):** làm sạch danh sách → tạo nháp → gửi thử vào hộp người duyệt → chờ câu duyệt rõ ràng → gửi thật; đứt giữa chừng thì gửi lại phần lỗi với khoá chống trùng mới.

**Đóng chiến dịch (rj-ket-thuc-chien-dich):** rà 8 vùng tồn dư (mã giảm giá, quảng cáo, lịch tự động, tài sản công khai, khoá, giá web, chatbot, task tạm tắt) + báo cáo bốn nhóm số.

---

## 5. Khối vận hành (dưới Race Director) — tóm tắt

| Khối | Lo việc gì | Skill đã có |
|---|---|---|
| COURSE (Đường đua) | Tuyến, trạm, biểu đồ độ cao, giờ COT, dịch vụ trạm, đánh dấu, quét cuối; giữ bảng số chung | rj-course-maker, rj-course-maps-gpx-studio, rj-course-service, rj-course-logistic |
| LOGISTIC (Hậu cần) | Kho, xe, ăn ở, thu dọn | rj-logistic-tach-do-hai-chang |
| PURCHASE (Mua sắm) | Nhu cầu, báo giá, đơn hàng, nghiệm thu (Tài chính duyệt chi) | chưa có skill nào |
| STAFF (Nhân lực) | Tuyển, đào tạo, chế độ; thẻ giao việc trưởng nhóm | rj-the-giao-viec-truong-nhom |
| SAFE (An toàn) | Y tế, cứu hộ, bảo hiểm, quét an toàn ngày đua | rj-safe-quet-an-toan-ngay-dua, rj-bao-cao-an-toan-dnf |
| TIMING (Tính giờ) | Bib, chip, thiết bị trạm, trang Live | rj-timing-bib-chip, rj-timing-thiet-bi-tram, rj-timing-live-quan-tri |
| LIVESCORE | Trang kết quả nội bộ và công khai, tin về đích | rj-livescore-orches |
| DATA (Dữ liệu) | Ghi danh, danh sách chốt, đối soát, báo cáo | get-race-data |
| ATHLETE (Vận động viên) | Thông tin, sổ tay, chăm sóc | rj-support-hop-thu |
| RACEKIT | Đóng bộ kit, quầy phát, kiểm đồ bắt buộc | chưa có skill nào |
| DROPBAG | Gửi và trả đồ | rj-dropbag-van-hanh |
| CEREMONY | Các buổi lễ | chưa có skill nào |
| MEDIA | Chụp, quay, phát trực tiếp, album; giao ảnh cho Marketing | rj-photo-index |
| POSM | Vật phẩm hiện trường | chưa có skill nào |
| LICENSE (Giấy phép) | Giấy phép, công văn, biên phòng, flycam | chưa có skill nào |
| DESIGN (Thiết kế) | Key Visual, mặt bằng, thi công, ấn phẩm in và online, Sponsor Art | rj-design-orches, rj-leader-design-giai, rj-design-1 đến 6, rj-bo-thiet-ke-giai-chay |

Lịch tổng vận hành: 12 tháng (địa điểm, ngày, chủ trương) → 6–12 tháng (khảo sát, xin phép, mở bán, Key Visual) → 3–6 tháng (bảng số chung, tính giờ, y tế) → 1–3 tháng (nhân sự, đồ trạm, truyền thông) → 2–4 tuần (chốt số, in bib) → tuần đua → ngày đua (vòng 60 phút) → sau giải 30 ngày.

---

## 6. Luật chung áp cho mọi khối (`rj-luat-lam-viec`)

1. **Quyền**: chỉ lệnh chủ giải (hoặc Director chuyển nguyên văn) mới tính. Tiền, giá, hợp đồng, hoá đơn, con dấu, mật khẩu: hỏi chủ giải trước. Cơ sở dữ liệu chỉ đọc trừ đường ghi đã duyệt từng lần.
2. **Gửi ra ngoài**: không gửi khi chưa được bảo; thư hàng loạt gửi thử trước; 23:00–07:00 chỉ đọc. Dòng đầu tin: "[Trợ lý <khối> của anh <chủ giải>]".
3. **Zalo**: chỉ trên Chrome, một tab, đóng ngay; không bấm "Kích hoạt"; gõ và gửi là hai lượt. Nhóm có khách hoặc nhà tài trợ: không tự nhắn, nhắn riêng Lê Tiến Đức.
4. **Tệp**: không ghi đè, tên có `_YYYYMMDD_vN`, bản cũ vào "Old <chủ đề>"; kiểm tệp có bị người khác sửa chưa.
5. **Số liệu**: mọi bảng số qua một agent soát độc lập.
6. **Từ dùng**: không viết tắt; "giờ COT" thay "giờ cắt"; "DNF" thay "bỏ cuộc".
7. **Trình bày**: chân trang chỉ tên tài liệu, phiên bản, ngày, số trang; đúng Key Visual của giải. Tài liệu gửi khách: tên tệp sạch, không đuôi phiên bản.
8. **Hợp đồng**: luôn sửa từ khuôn đã ký (Lecka, Coolmate).
9. **Bảo mật**: không ghi số tài khoản, căn cước, hộ chiếu, mật khẩu vào tệp, chat, bộ nhớ.

---

## 7. Lỗi kinh doanh đã mắc — không lặp lại

- Hợp đồng tự viết mới bị chê "lạ" → luôn sửa từ khuôn.
- Báo giá Kizuna Ekiden 2027: ô Fanpage ghi 35 triệu, đúng 65 triệu, tổng vẫn đúng nên không bắt được → soát công thức từng dòng nhóm và soát chéo Tài trợ – Khách thuê.
- Lấy doanh thu web từ hệ quản trị (có đơn nhập tay) → sai đối soát.
- Gửi thư xác nhận nhầm đơn → chỉ gửi vào đơn gắn tài khoản người chạy.
- Đếm suất bằng một mã hồ sơ → sót người; dùng 4 khoá.
- Duyệt suất tặng còn ghi giá → tiền ảo; đưa về 0 đồng trước.
- Khách nhận tệp có đuôi phiên bản → gửi bản tên sạch.
- Giấy tờ khách ghi lẫn Đường Đua Mới và Sky Paths → khách thuê luôn đứng tên Sky Paths.
- Gõ và gửi cùng lượt trên Zalo → tin không đi; tách hai lượt.

---

## 8. Điểm KHÔNG KHỚP trong plugin (cần anh chốt trước khi dạy)

1. **Tên skill khối Marketing lệch nhau**: `rj-business-director` gọi `rj-marketing-plan / post / ads / email / community / kol / press`; còn `khoi.json` (dùng khi tạo ô) và Sổ tay gọi `rj-media-plan / post / ads / email / community / kol / press`. Cả hai bộ đều **chưa có**. Cần chốt một bộ tên.
2. **Sổ tay ghi lỗi thời**: Sổ tay trong plugin vẫn ghi `rj-sale-orches` và `rj-account-orches` là "CHƯA CÓ", nhưng plugin 0.4.2 đã có cả hai.
3. **Khối Tài trợ**: `khoi.json` liệt kê cả `sponsor-proposal` và `rj-sponsor-proposal`; plugin chỉ có `rj-sponsor-proposal`.
4. **Người ra lệnh cho SPONSOR / FINANCE / ACCOUNT / SUPPORT**: `khoi.json` ghi "anh Đức hoặc Race Director", trong khi `rj-business-director` coi đây là khối của Business Director.
5. **Số khối vận hành**: `rj-race-director` ghi "Mười lăm khối", Sổ tay và `khoi.json` ghi 16 khối (thêm LIVESCORE).
6. **Thiếu skill trong cả hệ**: 89 skill con được nhắc tên trong danh sách tạo ô (khoi.json) nhưng chưa có trong plugin (PURCHASE, RACEKIT, CEREMONY, POSM, LICENSE chưa có skill nào). Riêng khối kinh doanh thiếu 16–17 skill (Marketing 7, Tài trợ 4–5, Tài chính 5).

---

## 9. Bảng đủ 58 skill trong plugin (nhóm theo khối)

| Nhóm | Skill |
|---|---|
| Điều phối chung | rj-luat-lam-viec, rj-race-director, rj-business-director, rj-tao-du-an-giai, rj-tong-ket-sau-giai, rj-kiem-ket-noi-may-moi, rj-dong-goi-plugin, tao-tro-ly, org-shared-drive |
| Bán vé | rj-sale-orches, create-race-homepage, create-registration, create-discount-code, manage-agencies, get-race-data, rj-tro-ly-sale, rj-doi-soat-dai-ly, rj-quan-ly-doi-soat-cong, update-master-race-data, rj-zalo |
| Marketing | rj-social-post-design, set-metaad-carousel, send-mass-mail, send-mass-mail-brevo (sẽ bỏ), send-oa-zns, send-birth-gift-to-users, rj-ket-thuc-chien-dich, rj-photo-index |
| Tài trợ | rj-sponsor-proposal, rj-nhom-sponsor-deal, rj-design-6-sponsor-art |
| Tài chính | rj-de-xuat-tam-ung, sky-xuat-vat |
| Khách thuê / Hỗ trợ | rj-account-orches, rj-support-hop-thu |
| Đường đua | rj-course-maker, rj-course-maps-gpx-studio, rj-course-service, rj-course-logistic, rj-itra-utmb |
| Hậu cần / Nhân lực | rj-logistic-tach-do-hai-chang, rj-the-giao-viec-truong-nhom, rj-dropbag-van-hanh |
| An toàn / Tính giờ / Kết quả | rj-safe-quet-an-toan-ngay-dua, rj-bao-cao-an-toan-dnf, rj-timing-bib-chip, rj-timing-thiet-bi-tram, rj-timing-live-quan-tri, rj-livescore-orches |
| Thiết kế | rj-design-orches, rj-leader-design-giai, rj-bo-thiet-ke-giai-chay, rj-design-1-kv, rj-design-2-layout, rj-design-3-posm, rj-design-4-print, rj-design-5-online |
| Hạ tầng web | rj-deploy |
