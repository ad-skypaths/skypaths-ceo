---
name: "sky-doi-soat-dai-ly"
description: "Tính tiền và dựng biên bản đối soát cho đại lý/nhóm bán vé Race Jungle (Happy Feet, Hùng Anh, Thanh Phương, …) và xử lý vòng xác nhận đối soát với cổng bên thứ ba (iRace, ActiUp, Pace8). Gọi khi cần đối soát, tính hoa hồng, dựng biên bản ký, hoặc xác nhận đối soát kênh bán."
---

# Đối soát đại lý Race Jungle

Viết tiếng Việt có dấu, KHÔNG VIẾT TẮT. Mọi tài liệu có bảng số PHẢI qua một lượt agent soi lỗi độc lập trước khi giao. Không ghi đè tệp cũ: đặt số phiên bản ở cuối tên, bản cũ chuyển vào thư mục "Old <chủ đề>".

## 0. Chọn đúng loại đối soát

- **Đại lý/nhóm bán qua đường dẫn hoặc bàn giao danh sách** (Happy Feet, Hùng Anh, Thanh Phương, các nhóm bán qua trang nhúng) → mục 1–6.
- **Cổng bán vé bên thứ ba** (iRace, ActiUp, Pace8, RaceOffice, 5BIB) → mục 7. Các cổng này thu tiền trên nền tảng riêng, hệ quản trị Race Jungle KHÔNG có dữ liệu; chỉ đối soát bằng bảng họ gửi qua email.

## 1. Hai khuôn biên bản (quyết định bởi pháp nhân Bên B)

- **Khuôn A — đại lý CÓ PHÁP NHÂN** (ví dụ Hộ kinh doanh Happy Feet): Bên B trả Bên A = doanh thu − hoa hồng − thưởng; **Bên B xuất hóa đơn phí dịch vụ** (= hoa hồng + thưởng) cho Bên A; KHÔNG khấu trừ thuế.
- **Khuôn B — đại lý CÁ NHÂN** (Hùng Anh, Thanh Phương): HAI chiều tiền — Bên B chuyển **TOÀN BỘ** doanh thu cho Bên A (BIDV Mỹ Đình {{SKY_SEC:STK_DDM_BIDV_1}}); rồi Bên A trả lại (hoa hồng + thưởng) − **thuế thu nhập cá nhân 10%**; chỉ khấu trừ thuế khi khoản hưởng **≥ 2.000.000 đồng**; KHÔNG có hóa đơn.
- Bên A luôn là: CÔNG TY CỔ PHẦN ĐƯỜNG ĐUA MỚI, mã số thuế 0108087302, địa chỉ Tầng 2, V11-B09 Khu đô thị mới An Hưng, Phường Dương Nội, Thành Phố Hà Nội (🔴 trụ sở mới chính thức từ 12/10/2026; địa chỉ cũ "C02-L14 Khu An Vượng Villa – Khu đô thị Dương Nội" ĐÃ BỎ, không dùng nữa).

## 2. Mô hình giá đã khóa (kiểm bằng phép thử)

- Giá niêm yết: 10KM 1.400.000 · 25KM 2.400.000 · 42KM 3.200.000 · 70KM và 75KM 3.900.000 · 100KM 4.500.000 · 160KM 6.800.000.
- Giá nhóm đợt **Noon** = 0,748 × niêm yết; **Flash Sale KM29** = 0,5984 × niêm yết (= 80% giá Noon); **Flash Sale 10/10** = 0,67 × niêm yết (giảm 33%).
- Hoa hồng: **Noon 15%, Flash Sale KM29 7%, Flash Sale 10/10 7%** (giữ 7% dù hệ quản trị ghi commissionPct khác).
- **Hoa hồng làm tròn tới đồng THEO TỪNG DÒNG CỰ LY**: hoa hồng_cự ly = round(doanh thu_cự ly × tỷ lệ); tổng = Σ các dòng đã làm tròn (KHÔNG phải tổng theo từng người).
- Thưởng theo số bib TỪNG CHIẾN DỊCH (không gộp đợt, không gộp giải): <50 bib 0 · 50–99 bib 2% · 100–299 bib 5% · 300–499 bib 8% · ≥500 bib 10%. Tính trên doanh thu của chính chiến dịch đạt bậc.
- Phép thử: chạy cấu hình Happy Feet mẫu phải ra đúng số đã khóa của giải đó.

## 3. Rút dữ liệu từ hệ quản trị (admin.racejungle.com)

- **KHÔNG quét từng giải** (bị HTTP 429). Gọi `GET /orders?page=&limit=100` phân trang (~1.438 đơn, ~15 trang, nghỉ ~1,2 giây/trang). Mỗi đơn có `agency.name, note, source, phase.code, registrationDetails[]` (gồm `registrationId, raceName, distance, price, commissionAmount, commissionPct`).
- **Khử trùng lặp BẮT BUỘC theo `registrationId`**: mỗi ghi danh xuất hiện trên cả đơn mẹ `agency-manual` và đơn con `agency-buyer` → giữ bản có `raceName` không rỗng.
- **Phân đợt: ưu tiên GHI CHÚ đơn**, gom ghi chú từ MỌI đơn của ghi danh (đơn con ghi chú rỗng); chỉ khi không có ghi chú mới suy từ hệ số (0,5984=Flash KM29, 0,67=Flash 10/10, 0,748=Noon). `price==0` = suất tặng.
- **Cự ly ĐÃ BÁN suy từ GIÁ**, không lấy cự ly hiện tại: niêm = round(price ÷ hệ số đợt) → tra ngược ra cự ly. Suất có giá-lệch-cự-ly gần như luôn là ĐỔI CỰ LY (phần chênh đi thẳng khách ↔ Race Jungle, không qua đại lý) — ĐỌC NHẬT KÝ task Support Manager trước khi kết luận, ghi chú "Đã đổi cự ly sau khi mua".
- Nguồn **bàn giao** = source ∈ {agency, agency-manual, agency-buyer}; chỉ `embed` = khách tự mua qua đường dẫn (tách biên bản riêng, chờ quyết định có trả hoa hồng không).
- Loại khỏi đối soát hoa hồng: Platform (Web), GIẢI THƯỞNG - CHÍNH QUYỀN & TÀI TRỢ, TEST, Hải Nguyễn Outdoor Sport (suất 0đ cấn nợ cổ phần), Đức Đặng.

## 4. Dựng biên bản — Excel 2 trang tính (định dạng hiện hành)

Mỗi tệp Excel 2 trang tính: **"BIÊN BẢN ĐỐI SOÁT"** + **"DS VĐV"**. Tách riêng từng đợt (mỗi giải, mỗi đợt một biên bản). Kiểu chữ và màu: Times New Roman; dòng tiêu đề bảng nền xanh 1F4E78 chữ trắng; dòng CỘNG nền DDEBF7; thưởng nền FFF2CC; tổng cuối nền FCE4D6.

- Trang tính biên bản: Quốc hiệu → tiêu đề "BIÊN BẢN ĐỐI SOÁT THÔNG TIN ĐĂNG KÝ VÀ THANH TOÁN" → Bên A / Bên B → mục 1 (số lượng vé + trỏ sang DS VĐV) → mục 2a bảng tổng hợp theo CỰ LY (TT/Cự ly/Giá vé/Số lượng/Doanh thu/Hoa hồng) → khối kết quả (Khuôn A: Bên B cần thanh toán = doanh thu − hoa hồng − thưởng; Khuôn B: 4 dòng Tổng doanh thu / Hoa hồng / Thưởng / Khấu trừ thuế TNCN 10% / Số tiền Bên A trả lại) → thông tin thanh toán (Khuôn B: hai chiều) → (Khuôn A: thông tin xuất hóa đơn, email ac@racejungle.com, thuế giá trị gia tăng 8%) → thời gian → chữ ký. Khối chữ ký ghi rõ danh nghĩa 2 bên (Bên A: CÔNG TY CỔ PHẦN ĐƯỜNG ĐUA MỚI, "Ký, ghi rõ họ tên và đóng dấu"; Bên B hộ kinh doanh: "CHỦ HỘ KINH DOANH …, Ký, ghi rõ họ tên") và chừa khoảng trống để ký.
- Trang tính DS VĐV (11 cột): Số thứ tự / Họ tên / Giới tính / Ngày sinh / Thư điện tử / Số điện thoại / Cự ly / Cỡ áo / **Căn cước hợp lệ** (Có/Không) / Câu lạc bộ / Ghi chú.
- 🔴 **KHÔNG in số căn cước công dân** — chỉ cột "Căn cước hợp lệ". **Làm sạch ô Số điện thoại**: nếu giá trị là chuỗi 12 chữ số (hoặc trùng ô căn cước nguồn) thì bỏ trống (nguồn hay điền nhầm căn cước vào ô điện thoại → lộ căn cước). Kiểm cuối: quét mọi ô DS VĐV, không được còn chuỗi 12 chữ số (số tài khoản ngân hàng dài hơn thì hợp lệ).
- 🔴 Hai tệp BTC của cùng đại lý có thể KHÁC THỨ TỰ CỘT — khớp cột theo TÊN TIÊU ĐỀ CỘT (họ tên/email/điện thoại/căn cước/cự ly…), tuyệt đối không dùng chỉ số cột cố định, nếu không căn cước lọt sang ô email.
- Số điện thoại lưu dạng chữ (thêm dấu nháy đầu) để giữ số 0.

## 5. Bản in để ký — TÁCH 2 TỆP theo hướng giấy

Mỗi biên bản xuất 2 PDF: **biên bản khổ DỌC** (nén vừa 1 trang, thân bài ~10pt Times New Roman) + **DS VĐV khổ NGANG**. 🔴 ĐỪNG gộp hai hướng vào một PDF — máy in ép mọi trang về một hướng. Dựng PDF từ HTML qua Chromium/Chrome chạy không giao diện: trong container đám mây `chromium --headless --no-sandbox --disable-dev-shm-usage --disable-gpu --no-pdf-header-footer --print-to-pdf=out.pdf in.html` (Chromium ở /opt/pw-browsers/chromium); TRÊN MÁY MAC dùng Google Chrome `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer --user-data-dir=<tmp> --print-to-pdf=out.pdf in.html` (Mac KHÔNG có LibreOffice). CSS: tệp biên bản `@page{size:A4 portrait}`, tệp danh sách `@page{size:A4 landscape}` riêng. Khi in trên máy Đức: xem [[may-in-cua-duc]] (địa chỉ máy in hay đổi — luôn `lpstat -v`+`arp -a`+`ping` trước, tạo đường IP mới nếu cần), `lpr -P <đường in> -# <số bản> -o media=A4 -o sides=one-sided -o fit-to-page <tệp>`, lập thành 02 bản.

## 6. Soi lỗi độc lập + giao

- Chạy một agent soi lỗi ĐỘC LẬP: tự đọc danh sách VĐV, tự tính lại doanh thu/hoa hồng từng cự ly/tổng/thuế, so với số neo đã chốt (phải khớp TỪNG ĐỒNG); kiểm số dòng DS = số vé; kiểm không lộ căn cước; kiểm thông tin ngân hàng hai bên và tên sự kiện; kiểm địa chỉ Bên A đúng trụ sở mới.
- Giao: ghi tệp lên Shared drive `RJ Sale & Sponsor/Đại lý/RJ Đại Lý/Bien ban doi soat dai ly/`, SendUserFile cho Giám đốc, chuyển bản cũ vào `Old Bien ban doi soat dai ly`.

## 7. Cổng bên thứ ba — vòng xác nhận đối soát

- iRace do **F.H.B Viet Nam Corporation** vận hành (phụ trách phát triển kinh doanh: Nông Thị Phượng nongphuong@fhbvietnam.com). Phí iRace **6,6%** doanh thu; iRace hoàn phần còn lại cho Race Jungle vào BIDV {{SKY_SEC:STK_DDM_BIDV_2}}. Gửi đối soát TỪNG ĐỢT vào care@/ac@/m@ kèm: Biên bản quyết toán, tệp đối soát doanh thu, hóa đơn nháp, danh sách đơn. ActiUp phí 7%; Pace8 chưa gửi bảng nào.
- **Cơ chế chốt**: iRace yêu cầu "kiểm tra và xác nhận qua loop email" để họ in ký bản cứng. Race Jungle trả lời trong luồng, nêu rõ: *Xác nhận số liệu Đợt &lt;N&gt; sự kiện &lt;giải&gt; từ ngày … đến …: Tổng số vé (bib), Tổng doanh thu bán vé, Phí iRace 6,6%, Khoản iRace hoàn lại.* **Không xác nhận = iRace không chốt được công nợ** (đây là nguồn mâu thuẫn tháng 10/2026: biên bản Cao Bằng Đợt 3 gửi 01/08 không ai xác nhận sau khi anh Hòa nghỉ).
- Đọc hộp ac@/care@/m@ (không phải ceo@): chạy TRÊN MÁY MAC qua Desktop Commander bằng `~/.rj-mailbox-venv/bin/python` với tài khoản dịch vụ `{{SKY_SEC_DIR}}/rj_mailbox_agent_sa.json`, **phạm vi `https://www.googleapis.com/auth/gmail.modify`** (quyền chỉ đọc CHƯA được uỷ quyền), `subject='<hộp>@racejungle.com'`. Máy ảo device_bash và container đám mây đều bị chặn ra googleapis — phải đi đường Desktop Commander. Mọi thư gửi ra ngoài cần Giám đốc duyệt trước khi bấm gửi; đầu mối liên hệ đối ngoại nay là Mr Đặng Đức, Giám đốc.

## Bẫy đã sập, đừng lặp lại

- Phân loại đợt theo TÊN TRANG/ghi chú, không tìm chữ "KM29" trong ô (Happy Feet ghi "FS 2.9").
- Khuôn B không trừ hoa hồng ở cột cuối (Bên B trả hết) — đừng dùng công thức Khuôn A.
- Tệp trên Shared drive thường chỉ có trên đám mây: đọc từ máy ảo bị "Resource deadlock avoided" và bị bỏ qua im lặng — phải `cp` bằng Desktop Commander trên máy gốc để buộc tải xuống trước.
- Đếm bằng bảng, đừng tin con số trong tin nhắn của đại lý.
- Dùng ĐÚNG địa chỉ trụ sở mới cho Bên A (Tầng 2, V11-B09 Khu đô thị mới An Hưng, Phường Dương Nội, Thành Phố Hà Nội, hiệu lực 12/10/2026) — đừng chép lại địa chỉ cũ từ biên bản mẫu trước đó.