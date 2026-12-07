---
name: "sky-quan-ly-doi-soat-cong"
description: "Quản lý và đối soát các cổng bán vé bên thứ ba của Race Jungle (iRace, ActiUp, Pace8, RaceOffice/Worldsmarathons, 5BIB): rút dữ liệu từng cổng, nhập khách thiếu vào hệ quản trị, đối soát doanh thu/phí và xác nhận biên bản với cổng. Gọi khi cần nhập khách cổng, đối soát cổng, hoặc xác nhận/dựng biên bản đối soát cổng."
---

# Quản lý và đối soát cổng bán vé bên thứ ba

Viết tiếng Việt có dấu, KHÔNG VIẾT TẮT. Mọi tài liệu có bảng số phải qua một lượt soi lỗi độc lập trước khi giao/ghi. Không im lặng là đồng ý. Hành động GHI (nhập ghi danh, gửi thư) phải xem trước → Giám đốc duyệt → mới thực thi.

## 0. Năm cổng và đặc điểm

| Cổng | Phí | Pháp nhân / đầu mối | Hoa đơn / thuế | Gửi đối soát vào |
|---|---|---|---|---|
| iRace | 6,6% | F.H.B Viet Nam Corporation (Nông Thị Phượng, Hồng Phúc) | dịch vụ lập trình, không chịu thuế GTGT | care@ / ac@ / m@ |
| ActiUp | 7% | CỔ PHẦN TECHHAUS VIỆT NAM | | ac@ |
| Pace8 | | pace8.vn | | |
| RaceOffice (Worldsmarathons) | | khách QUỐC TẾ, giá EUR | | |
| 5BIB | | đang thu hẹp, tranh chấp cổ phần | | ketoan@5bib.com |

Cơ chế chung: cổng thu tiền trên nền tảng riêng, giữ phí dịch vụ, **hoàn phần còn lại cho Race Jungle** (iRace hoàn vào BIDV {{SKY_SEC:STK_DDM_BIDV_2}}). Hệ quản trị admin.racejungle.com KHÔNG có dữ liệu của bốn cổng iRace/ActiUp/Pace8/RaceOffice (trường `source` không mang tên cổng) — phải rút từ cổng rồi nhập tay.

## 1. Rút dữ liệu từng cổng (cần Chrome đã đăng nhập sẵn; KHÔNG tự gõ mật khẩu cổng bên thứ ba)

- **iRace** `icrm.irace.vn`: dữ liệu KHÔNG ở `/athletes` (hiện 0) mà ở TỪNG ĐƠN. Liệt kê `/events/<slug>/orders/personal` và `/orders/group`, rồi `fetch` từng `/orders/<uuid>` kèm cookie; trang đơn nhóm liệt kê từng vận động viên theo khối "Thông tin cá nhân". (`javascript_tool` chạy fetch rồi đọc innerText; đừng trả về cookie/chuỗi truy vấn — bị chặn.)
- **ActiUp** `racejungle.workspace.actiup.net`: API `ws.api.actiup.net` luôn 401 — ĐỪNG dò lại. Cào bảng `/attendees/sports`, lọc ô "Event name" rồi bấm Search; phân trang bằng `ref` tìm lại bằng `find`.
- **Pace8** `pace8.vn/portal/<slug>/personal` và `/group`: đọc thẳng chữ trên trang.
- **RaceOffice** `admin.raceoffice.app`: thẻ sự kiện → Order management → tab Participants.
- **5BIB**: nút "Xuất file" chỉ chạy khi Giám đốc bấm — nhắc ông bấm.
- Nút Export của ActiUp/Pace8 không tạo tệp — dựng chuỗi CSV bằng JavaScript trong trang rồi Blob + thẻ a tải về `~/Downloads`, chép vào `GPT-Works/Nhap tu cong ban ve/<cổng>/`. Đặt tên theo ngày, KHÔNG ghi đè.

## 2. Đối chiếu hằng ngày (ai thiếu trong hệ)

- Rút sổ ghi danh bằng `GET /orders?page=&limit=100` (phân trang, tránh 429). Hoặc `GET /registrations?raceId=`.
- **Khớp 4 khoá, CHỈ trong đúng giải đó**: số căn cước, thư điện tử, họ tên bỏ dấu, số điện thoại 9 số cuối. **Khớp toàn hệ (mọi giải mọi năm) ra SAI** — nhiều người trùng ở giải cũ.
- Hai bẫy: (1) ghép MỘT-ĐỐI-MỘT, một ghi danh không nhận nhiều dòng cổng; (2) cổng ghi THƯ NGƯỜI MUA lên mọi dòng cùng nhóm → đừng khẳng định "đã có" chỉ bằng `/runners?search=<thư>`. Tên trường hệ dùng `runnerPhone`, `runnerCccd` (không phải `phone`/`cccd`) — cột trả 0 tuyệt đối thì xem lại tên trường trước khi mừng.
- Tác vụ hẹn giờ "RJ C - Đồng bộ kênh bán & báo cáo CRM hằng ngày" 06:47 CHỈ ĐỌC, ra báo cáo `Nhap tu cong ban ve/_Bao cao/doi-chieu-4cong-YYYYMMDD.md` + `doi-chieu-5bib-...` — lấy danh sách thiếu từ đây.

## 3. NHẬP khách cổng thiếu vào hệ (Giám đốc chốt 13/10/2026)

- **Giá: ghi ĐÚNG GIÁ VÉ khách đã trả trên cổng, trạng thái ĐÃ THANH TOÁN (CONFIRMED).** (Khác suất tặng 0đ.)
- **KHÔNG gửi thư xác nhận của Race Jungle** (họ đã nhận xác nhận từ cổng). Chỉ tạo ghi danh.
- **Ca chuyển nhượng lỗi trên cổng**: KHÔNG đụng — Giám đốc đẩy sang task Support xử lý.
- Đường nhập: `POST /api/v1/orders/agency` (không mất thư điện tử như `POST /registrations`). Mỗi người MỘT lệnh → mỗi người một đơn. Đường này sinh HAI đơn: `agency-manual` (có ghi chú) + `agency-buyer` (gắn tài khoản người chạy).
- Chạy trên máy Mac (Desktop Commander) hoặc máy ảo đám mây (07/12/2026 đã gọi được admin.racejungle.com từ đám mây). Dùng phần xác thực của skill sky-lay-du-lieu-he-quan-tri / sky-quan-tri-dai-ly.
- **Quy trình bắt buộc**: đọc CSV cổng → khử trùng 4 khoá với hệ → **xem trước** (liệt kê ai sẽ tạo, cự ly, giá) → **soi lỗi độc lập** → **Giám đốc duyệt** → ghi thật (tham số `THAT`/`--yes`) → **kiểm lại độc lập** lọc theo `agencyId` ở CẤP GHI DANH.
- Bẫy dữ liệu: bảng tính rụng số 0 đầu (căn cước còn 10–11 số thay vì 12, điện thoại còn 9) — thêm lại số 0; kiểm 3 lớp (3 số đầu = mã tỉnh, số thứ 4 = giới tính 0 nam 1 nữ, hai số kế = năm sinh). Giấy tờ có đuôi `-1`/ký tự lạ = đặt suất trống → dừng, hỏi. Khách nước ngoài (RaceOffice) không căn cước → dùng hộ chiếu/quốc tịch, giá quy đổi từ EUR.

## 4. ĐỐI SOÁT doanh thu và xác nhận biên bản với cổng

- Cổng gửi biên bản đối soát TỪNG ĐỢT qua email (Biên bản quyết toán, tệp đối soát doanh thu, hóa đơn nháp, danh sách đơn) và xin "kiểm tra và xác nhận qua loop email" để họ in ký bản cứng.
- **Kiểm**: tự tính lại từ dữ liệu cổng (số vé, doanh thu, phí theo % của cổng, khoản hoàn) rồi so với tệp của cổng; khớp thì **xác nhận trong chuỗi thư đó**: *Xác nhận số liệu Đợt N sự kiện <giải> từ ngày…: Tổng số vé (bib), Tổng doanh thu bán vé, Phí <cổng> %, Khoản hoàn lại.* **Không xác nhận = cổng không chốt được công nợ** (bài học iRace Cao Bằng Đợt 3 gửi 01/08 không ai xác nhận sau khi anh Hòa nghỉ).
- **Nếu cổng CHƯA gửi biên bản**: tự dựng đối soát từ dữ liệu rút được (theo mẫu biên bản quyết toán của cổng đó), soi lỗi độc lập, trình Giám đốc rồi gửi.
- **Đầu mối gửi ra ngoài: Mr Đặng Đức, Giám đốc.** Mọi thư gửi ra ngoài phải Giám đốc duyệt trước khi bấm gửi.

## 5. Mở hộp ac@/care@/m@ để đọc thư cổng (không phải ceo@)

- Chạy TRÊN MÁY MAC qua Desktop Commander: `~/.rj-mailbox-venv/bin/python` + tài khoản dịch vụ `{{SKY_SEC_DIR}}/rj_mailbox_agent_sa.json`, **phạm vi `https://www.googleapis.com/auth/gmail.modify`** (quyền chỉ đọc CHƯA được uỷ quyền → lỗi unauthorized_client), `subject='<hộp>@racejungle.com'`. Máy ảo device_bash và máy ảo đám mây đều bị máy trung gian chặn ra googleapis (403) — bắt buộc đi Desktop Commander.

## 6. Nơi lưu

- Dữ liệu cổng + báo cáo: `Shared drives/Race Jungle` → thực tế dùng `~/Documents/Claude/Projects/Race Jungle/GPT-Works/Nhap tu cong ban ve/` (`01 Worldsmarathons RaceOffice/`, `02 iRace/`, `03 ActiUp/`, `04 Pace8/`, `05 5BIB/`, `_Bao cao/`, `_De nhap vao he quan tri/`).
- Liên quan: skill `sky-doi-soat-dai-ly` (đại lý/nhóm bán), `sky-lay-du-lieu-he-quan-tri`, `sky-quan-tri-dai-ly`, `sky-tao-dang-ky-van-dong-vien`.