---
name: "sky-hop-thu-ho-tro"
description: "Trả lời và xử lý thư khách ở hộp hỗ trợ support@skypaths.vn (hộp cũ support@racejungle.com trong thời gian chuyển) — luật, quyền can thiệp, đường tra hệ quản trị, khuôn thư và các bẫy đã trả giá. Đọc TRƯỚC khi đụng vào bất kỳ thư hỗ trợ nào."
---

# Hỗ trợ khách hàng Race Jungle — hộp thư hỗ trợ

Mục tiêu: **giải quyết xong việc của khách**, không phải đóng luồng cho hết. Tổng giám đốc Đặng Đức chốt 06/10/2026: *"Đây là xử lý nhé không phải cố làm để đóng."* Số luồng giảm không phải thước đo.

Câu chốt của Đức: *"Đừng để tôi mất tiền oan, mất danh tiếng, hoặc bị khách chửi là được."*

---

## 1. Nơi để đồ

Thư mục gốc trên máy Tổng giám đốc:
`~/Documents/Claude/Projects/Race Jungle/RJ Marketing/Support/He support v3/`

| Thứ | Đường dẫn |
|---|---|
| Luật đầy đủ 19 điều | `Support Kit v1.0/01_LUAT_VA_QUYEN_SUPPORT_v1.1.md` |
| Khuôn thư và logo | `Support Kit v1.0/02_thu_vien_template_thu_v1.1/` |
| Sinh mã quét chuyển khoản | `Support Kit v1.0/SINH_MA_QUET.py` |
| Kiểm thư hệ thống đã gửi chưa | `Support Kit v1.0/KIEM_THU_HE_THONG.py` |
| Quy trình gắn tài khoản cho suất chạy | `Support Kit v1.0/06_QUY_TRINH_GAN_TAI_KHOAN_CHO_SUAT_CHAY_v1.2.md` |
| Dựng thư từ khuôn | `DUNG_THU.py` — hàm `dung()`, `khoi()`, `bang()`, `nut()`, `canh_bao()` |
| Gửi thư vào luồng cũ | `GUI_THU.py` — hàm `gui(thread_id, toi, tep_html)` |
| Gửi thư mở luồng mới | `_w4_gui_thu_moi.py` / `GUI_THU_MOI.py` (khách chưa từng viết vào hộp hỗ trợ; vẫn một thư một người nhận) |
| Sổ thư đã gửi | `DA_GUI_v3.txt` |
| Thư đã dùng | `thu_da_dung/` |

**Chạy mã lệnh**: `~/.rj-mailbox-venv/bin/python <tệp>` — **phải chạy trên máy Tổng giám đốc**, không chạy trong máy ảo đám mây (đường dẫn `/Users/dangduc/...` không tồn tại ở đó).

**Khoá**: Gmail `{{SKY_SEC_DIR}}/rj_mailbox_agent_sa.json`, phạm vi `gmail.modify`, dùng `.with_subject("support@skypaths.vn")`.

🔴 **Đổi hộp thư từ 05/12/2026:** hộp hỗ trợ chuyển từ `support@racejungle.com` sang `support@skypaths.vn`. Trước lần chạy đầu tiên với hộp mới, kiểm hai điều: (1) hộp `support@skypaths.vn` có thật và nhận được thư; (2) tệp khoá trên được cấp quyền đọc và gửi trên hộp này (quyền cấp ở trang quản trị Google của tên miền skypaths.vn). Chưa đạt thì **DỪNG**, báo chủ giải, không quay lại hộp cũ tự ý. Trong thời gian chuyển, khách vẫn có thể gửi vào hộp cũ: hỏi chủ giải đã bật chuyển tiếp từ hộp cũ sang hộp mới chưa.

**Sổ huỷ nhận thư:** khách gửi thư tiêu đề `HUY NHAN THU` (từ đường dẫn "Huỷ nhận thư" ở chân thư hàng loạt) thì thêm một dòng `EMAIL,NGAY,NGUON=support` vào `~/Documents/Claude/Projects/Race Jungle/RJ Marketing/Email & ZNS/Danh sach chan email/SO_HUY_NHAN_THU.csv`, không ghi đè, rồi trả lời ngắn xác nhận đã huỷ. Skill `sky-gui-mail-hang-loat-resend` lọc theo sổ này trước mỗi lượt gửi. Hệ quản trị: `RJ App/RJ AI Skill/get-race-data/references/secret.local.json` — tệp này chứa `email` và `password`, **không** chứa khoá; phải `POST /auth/email/login` lấy mã thông hành.

---

## 2. Bốn bước bắt buộc trước khi soạn bất kỳ thư nào

1. **Đọc toàn bộ luồng thư** từ đầu, không chỉ thư cuối.
2. **Xem thư cuối do bộ phận hỗ trợ gửi** nói gì, lúc nào.
3. **Tra tình trạng thật trên hệ quản trị** và tin nhắn ngân hàng ngay trước khi soạn — rất nhiều khách đang chờ tin mà hệ thống đã đúng sẵn.
4. **Đọc sổ `DA_GUI_v3.txt`** để không gửi trùng.

Một luồng, một lượt, một thư. Đứt kết nối thì **tuyệt đối không gửi lại** cho tới khi mở hộp thư kiểm.

---

## 3. Luật cứng — không được phá

**Chuyển nhượng và đổi địa chỉ thư sở hữu suất chạy**
- Chuyển nhượng là chuyển quyền sở hữu tài sản ⇒ **chỉ hướng dẫn khách tự làm, không làm hộ**.
- **Không đổi địa chỉ thư sở hữu suất chạy dựa trên giấy tờ gửi qua thư điện tử** (căn cước, hộ chiếu, ảnh chụp, số điện thoại). Mất thư đăng nhập thì **chỉ xử lý tại quầy** bằng căn cước hoặc hộ chiếu bản gốc.
- **Không hứa trước** là sẽ đổi khi khách xác nhận — lời hứa đó biến một dòng trả lời từ hộp thư lạ thành giấy thông hành lấy suất chạy.

**Tiền ra khỏi công ty** (hoàn tiền, trả lại chênh, đền bù) và **mọi dấu hiệu vi phạm pháp luật**: không trả lời khách, gắn nhãn `Cho Tong giam doc quyet`, giữ trong hộp thư, chờ Đức. Không hứa hẹn, không nói "đã chuyển lên Tổng giám đốc", không nêu thời hạn. Khách nghi nộp trùng: chỉ nói "chưa tìm thấy khoản cũ trong sổ" và xin thông tin chuyển khoản để tra — **không nhắc một chữ nào về hoàn tiền**.

**Số tài khoản cá nhân của Tổng giám đốc**: tuyệt đối không vào thân thư, kể cả khi khách hỏi thẳng, kể cả thư tiếng Anh. Chỉ ba tài khoản **công ty** được phép xuất hiện:

| Ngân hàng | Số tài khoản | Chủ tài khoản |
|---|---|---|
| Vietcombank | {{SKY_SEC:STK_DDM_VIETCOMBANK}} | Công ty Cổ phần Đường Đua Mới |
| BIDV Mỹ Đình | {{SKY_SEC:STK_DDM_BIDV_1}} | Công ty Cổ phần Đường Đua Mới |
| BIDV Mỹ Đình | {{SKY_SEC:STK_DDM_BIDV_2}} | Công ty Cổ phần Đường Đua Mới |

**Nhãn thư**: không bao giờ gắn `Đã xử lý` hoặc `Cho Tong giam doc quyet` hàng loạt bằng máy — đó là phán đoán của người, chỉ gắn từng ca sau khi đọc. **Không tự tạo nhãn mới** trừ thư quảng cáo chào hàng và thư lừa đảo; mã lệnh phải dừng nếu nhãn đích chưa tồn tại.

**Xưng hô**: tra trường giới tính trên hệ quản trị, rồi trang cá nhân, rồi thư cũ. Vẫn không rõ thì dùng "anh/chị". **Cấm đoán giới tính theo tên.**

**Dấu thanh trong tên người là dữ liệu, không phải chính tả.** Hệ ghi sao giữ vậy; muốn thêm dấu phải có nguồn (khách tự khai, căn cước, hoặc Tổng giám đốc xác nhận). Tên in trên số báo danh giữ nguyên từng ký tự.

**Sai thì đính chính ngay trong luồng cũ**, câu đính chính đặt ở **đầu thư**, nói rõ thư nào lúc nào sai chỗ nào. Không lặng lẽ gửi thư đúng, không đổ lỗi cho hệ thống, cho khách hay cho ngân hàng.

---

## 4. Quyền được làm

- Toàn quyền tra cứu hệ quản trị.
- Toàn quyền điều chỉnh theo yêu cầu khách — **nhưng phải là chính chủ**. Thứ khớp quan trọng nhất là **địa chỉ thư**, không suy từ tên.
- **Hạ cự ly**: thoải mái nếu chính chủ. Phải nói rõ không trả lại tiền chênh, không phải đóng thêm phí. Dùng `markPaid` được (khi hạ thì `willTopUp=false`, hệ không tạo đơn bù).
- **Nâng cự ly**: thư báo phí **bắt buộc có mã quét** ghi sẵn số tài khoản, số tiền và nội dung chuyển khoản `DOICULY <mã đơn>`.
- **Đổi cự ly xong để hệ quản trị tự gửi thư xác nhận** — `POST /orders/change-distance` đã tự gửi (đo thật: đổi lúc 20:12:12, thư đi 20:12:13). Bắn thêm `send-update-email` là gửi thừa.
- **Tạo tài khoản** cho khách chưa có — theo quy trình v1.2, xem mục 7.
- **Đối tác chào tài trợ hoặc chào hàng**: trả lời giới thiệu `ceo@racejungle.com` và `info@racejungle.com`.
- **Câu hỏi chung chung**: trả lời luôn, không cần xác thực chính chủ. Thư vừa chung vừa riêng thì gửi thư phần chung trước, phần riêng sau.

---

## 5. Báo kế toán từng ca — LUẬT MỚI (Đức chốt 08/10/2026)

Nguyên văn: *"Sau này thêm vào skill là gửi thêm email cho kế toán từng case."*

**Mỗi lần can thiệp làm thay đổi tiền hoặc thay đổi vé thì gửi NGAY một thư riêng cho `ac@racejungle.com`** — không gom lại cuối ngày. Thư báo kế toán là thư riêng, tách khỏi thư gửi khách.

Kế toán đã hỏi đúng ba điều: *nâng từ cự ly nào lên cự ly nào, sự kiện nào sang sự kiện nào, của đơn hàng nào*. Mỗi thư phải trả lời được ba điều đó, cộng tiền và giờ.

| Loại can thiệp | Thư báo kế toán phải ghi |
|---|---|
| **Đổi cự ly** (nâng hoặc hạ) | Họ tên vận động viên · sự kiện · cự ly cũ → mới · mã đơn gốc · mã đơn bù (nếu có) · tiền chênh đã thu (hạ cự ly ghi 0, không hoàn) · giờ tiền về và giờ can thiệp, **giờ Việt Nam** · nguồn mã giao dịch |
| **Đổi sự kiện** | Như trên, ghi rõ sự kiện cũ → sự kiện mới |
| **Ghi danh mới có doanh thu** (nhập tay sau khi tiền về) | Họ tên · sự kiện · cự ly · mã đơn · số tiền · ngày tiền về · ngày nhập vào hệ |
| **Suất tặng 0 đồng** | Họ tên · sự kiện · cự ly · mã đơn · **giá niêm yết** · **lý do tặng** · người cấp suất |
| **Phí giấy phép biên giới** | Họ tên · quốc tịch · số tiền · nội dung chuyển khoản nguyên văn · tài khoản nhận · giờ tiền về |
| **Khoản không rõ hoặc nghi trùng** | Ghi riêng mục "cần kế toán soi", không tự xếp loại |

Cách ghi:
- **Mã giao dịch phải ghi rõ nguồn**: từ tin nhắn ngân hàng, hay do khách tự khai / từ ảnh biên lai. Đừng để kế toán tưởng là số từ sổ ngân hàng.
- **Không xếp loại khoản tiền theo số tiền trùng khớp.** Một khoản 500.000 đồng ghi "Family Support" không phải phí biên giới. Đọc nội dung chuyển khoản trước.
- Cự ly cũ có thể suy từ mức phí giai đoạn Noon vì bốn mức là duy nhất: 880.000 là 10→25 · 704.000 là 25→42 · 616.000 là 42→70 · 528.000 là 70→100.
- Bảng kê tổng gửi kế toán (khi cần) để ở `~/Downloads/RJ ke toan/`, tên có ngày và số phiên bản; bảng có số phải qua một agent soi lỗi độc lập trước khi gửi.

---

## 6. Bẫy trên hệ quản trị — tất cả đều đã trả giá để biết

Gốc: `https://admin.racejungle.com/api/v1`

**🔴 Múi giờ lệch bảy tiếng.** Mọi `createdAt` của hệ là **giờ quốc tế** (hậu tố Z). Tin nhắn ngân hàng đã là giờ Việt Nam. Chép thẳng giờ hệ vào báo cáo làm sai ngày — kế toán cắt kỳ theo ngày. **Luôn cộng 7 tiếng** và dán nhãn rõ cả hai mốc. Phép thử: nếu thấy can thiệp xảy ra *trước* khi tiền về thì gần như chắc đang quên cộng bảy tiếng.

**`GET /users?search=` KHÔNG PHẢI LÀ TÌM KIẾM.** Đã đo bốn cách (`search`, `filters`, `email`, `search+limit`): cả bốn trả về **trang đầu danh sách**, bỏ qua hoàn toàn tham số. Tin vào nó sẽ kết luận ngược hẳn sự thật.
→ **Cách đúng**: kéo toàn bộ danh bạ `GET /users?page=<n>&limit=100` (hệ chỉ khoảng 1.000 tài khoản, kéo hết dưới một phút) rồi đối chiếu tại chỗ.

**`GET /registrations` BẮT BUỘC phải có `raceId`.** Thiếu nó thì trả về **0 bản ghi** chứ không báo lỗi — rất dễ kết luận nhầm "khách không có vé". Tham số `runnerId` bị **bỏ qua hoàn toàn**. `search` không tìm được theo mã đơn — chỉ theo tên và thư.
→ **Cách đúng**: `raceId` + `search`, quét từng giải một. Hệ có khoảng 100 giải.

**`GET /registrations/by-runner` chỉ trả sáu trường** — không đủ để kết luận về vé của khách.

**`GET /orders?search=` bị bỏ qua hoàn toàn** — mã đơn nào cũng ra cùng một trang đầu.

**`GET /runners?search=` thì CÓ tìm thật**, và tìm theo **chuỗi con**. Hai đường `/users` và `/runners` hành xử khác hẳn nhau.

**`POST /registrations` (tạo ghi danh)**:
- Sinh **hai đơn**; suất chạy trỏ vào đơn **thứ hai**, còn mã đơn lệnh tạo trả về là đơn **thứ nhất**. Luôn đọc lại `registration.orderId` rồi mới lấy `referenceId`.
- **Không nhận trường `email`** — tạo xong thư vẫn trống, phải `PATCH` thêm một lần.

**Suất tặng 0 đồng (`comp`) không dùng thư biên nhận tự động của hệ** — `confirmation-recipients` trả `priceFormatted` là None, thư sẽ hiện ô giá trống. Mặc định viết thư riêng từ hộp hỗ trợ. (Ngoại lệ Đức tự chọn ngày 10/10/2026 cho lô đại lý Hải Nguyễn: vẫn bật thư tự động, chấp nhận ô giá trống — chỉ áp khi Đức nói rõ.)

**`PATCH /runners/<mã bịa>` trả về 200** thay vì 404 — đường ghi không kiểm hồ sơ có tồn tại không. **Bắt buộc đọc lại sau mỗi lần ghi.**

**`POST /users` tạo tài khoản KHÔNG CÓ VAI TRÒ** (`role = None`). Phải `PATCH /users/<id> {"role": {"id": 2}}` ngay sau đó.

**Thư đặt lại mật khẩu của hệ** mang tiêu đề tiếng Anh **"Reset password"**, gửi từ `product@racejungle.com`, ký tên **"app Team"** — không có chữ Race Jungle nào, và **liên kết chỉ sống 30 phút**. Nếu hướng dẫn khách dùng, phải báo trước cả hai điều này.

**Một địa chỉ thư có thể đang ôm nhiều người khác nhau.** Gắn hết vào một tài khoản nghĩa là cho một người thấy hồ sơ người khác. Soi tên vận động viên trước khi gắn.

**Mất dấu khi tra bảng kết quả.** Bảng kết quả (`my.raceresult.com`) lưu tên **có dấu**. Tra không dấu sẽ ra rỗng và dẫn tới kết luận sai. **Tra bằng số báo danh trước**, rồi thử cả hai cách có dấu và không dấu. Lỗi này đã suýt từ chối một khách đủ điều kiện thật. Đường dẫn trang kết quả có lúc mở ra **rỗng** — rỗng không có nghĩa là khách không có kết quả.

**Gmail bỏ qua dấu chấm** trong địa chỉ: `a.b@gmail.com` và `ab@gmail.com` là cùng một hộp thư, nhưng trong hệ quản trị là hai chuỗi khác nhau.

**Nhãn Gmail dùng Unicode khác nhau.** Luôn `unicodedata.normalize("NFC", ...)` cả hai vế khi so tên nhãn.

**Thư HTML không phân loại được bằng đoạn trích Gmail.** Mọi thư do `DUNG_THU.py` dựng đều mang phần văn bản thuần *"Thư này được trình bày ở dạng trang..."*. Phải lấy thân HTML thật rồi bóc thẻ.

---

## 7. Gắn tài khoản cho suất chạy mồ côi

Gốc rễ: khi khách **tự lập tài khoản**, hệ **tạo hồ sơ vận động viên MỚI** và **không gắn hồ sơ CŨ** đang giữ suất chạy đã trả tiền. Khách đăng nhập nhìn vào hồ sơ mới, trống. Một tài khoản **được phép** giữ nhiều hồ sơ.

Bốn bước, **không được bỏ bước 0 và bước 2**:

| Bước | Lệnh |
|---|---|
| 0 | Kéo toàn bộ danh bạ `GET /users?page=<n>&limit=100`, đối chiếu tại chỗ |
| 1 | `POST /users` `{email, password, firstName, lastName, mustChangePassword: true}` — mật khẩu ngẫu nhiên 20 ký tự, **dùng xong bỏ, không in, không lưu, không gửi cho ai** |
| 2 | `PATCH /users/<id>` `{"role": {"id": 2}}` |
| 4 | `PATCH /runners/<runnerId>` `{"userId": <id>}` → **đọc lại xác minh** |

Bước 3 (`POST /auth/forgot/password`) **bỏ** — không bắn hàng loạt thư đặt lại mật khẩu. Thay vào đó gửi thư của bộ phận hỗ trợ hướng dẫn khách tự bấm **Quên mật khẩu** ở `runner.racejungle.com`, có báo trước tiêu đề "Reset password" và hạn 30 phút.

Tách tên người Việt: **chữ cuối là tên**, phần còn lại là họ và tên đệm.

---

## 8. Dọn hộp thư

Luồng mà **thư cuối là của mình**, chia bốn nhóm:

| Nhóm | Việc |
|---|---|
| Mình gửi thư **xác nhận**, khách không phản hồi | Đặt nhãn `Đã xử lý` |
| Mình gửi **thông báo khoản cần thanh toán** | Nhắc lại sau 2 ngày |
| Mình gửi thông báo về **luật hoặc thông tin chung**, khách không trả lời | Đặt nhãn `Đã xử lý` |
| **Thư cuối là của khách** | Đọc lại từ đầu toàn bộ luồng, xử lý thật |

Mỗi lượt quét còn phải **rà lại những luồng mà bộ phận hỗ trợ đã hứa một mốc thời gian**. Chưa làm xong vẫn phải gửi thư ngắn nói chưa xong và hẹn lại giờ.

---

## 9. Dữ liệu phải thuộc

**Điều kiện cự ly**
- 70 ki lô mét: đã hoàn thành một giải địa hình từ 42 ki lô mét trở lên, **hoặc** điểm iTRA từ 3 trở lên.
- 100 ki lô mét: đã hoàn thành một giải địa hình từ 70 ki lô mét trở lên. **Hoàn thành 50 ki lô mét không đủ.**

**Mô hình giá**: giá niêm yết là 100%. Priority 0,60 · Early Bird 0,75 · Noon 0,88 · Late và Regular 1,00. Giá đoàn đại lý giảm thêm 15%.

**Phí nâng cự ly giai đoạn Noon**: 10→25 là 880.000 đồng · 25→42 là 704.000 đồng · 42→70 là 616.000 đồng · 70→100 là 528.000 đồng.

**Quy tắc ba số**: số hệ thống tính = số đã báo khách = số thực nhận. Lệch một đồng là **dừng và báo Tổng giám đốc**.

**Mốc hạn**
- Ultra Trail Cao Bằng 2026 thi đấu 27/11/2026 — đổi cự ly và đổi cỡ áo hạn 28/10/2026, chuyển nhượng số báo danh hạn 25/11/2026.
- Cúc Phương Jungle Paths 2026 thi đấu 26–27/12/2026.

**Mã giải**: Ultra Trail Cao Bằng 2026 `2bdd3df0-bb53-4318-aa90-55f886612630` · Cúc Phương Jungle Paths 2026 `40b694e3-c3c5-4100-a9c9-7367c843f97f`.

**Từ dùng — giờ COT (LUẬT Đức chốt 14/11/2026, áp mọi khối, gồm cả câu trả lời cho vận động viên)**
- Nguyên văn: *"Dùng giờ COT thay cho giờ Cắt trong mọi tài liệu và ý niệm nói chuyện. Giờ COT có duy nhất 1 ý nghĩa: giờ đóng trạm đó đối với VĐV, được tính là giờ rời đi. Tới sau giờ COT hoặc nán lại quá giờ COT được xem như quá COT. Hết COT hoặc quá COT, được xem như rời trạm sau giờ COT."*
- Chỉ dùng chữ **"giờ COT"**. Không viết "giờ cắt", "giờ cut-off", "giờ đóng cửa", "thời gian giới hạn tại trạm" khi nói khái niệm này, kể cả trong thư tiếng Anh (viết "COT (cut-off time)" rồi giải thích là giờ muộn nhất phải RỜI trạm).
- Lần đầu xuất hiện trong mỗi thư hoặc tài liệu, chú thích một lần: **"giờ COT (cut-off time — giờ đóng trạm đối với vận động viên, tính theo giờ RỜI trạm)"**.
- **Một nghĩa duy nhất**: giờ COT của một trạm là giờ muộn nhất vận động viên phải **RỜI** trạm đó — **không phải giờ phải tới trạm**.
- **Quá COT = rời trạm sau giờ COT**, gồm hai trường hợp: tới trạm sau giờ COT; hoặc tới trước nhưng nán lại, chưa rời trạm khi đến giờ COT. "Hết COT" và "quá COT" là một.
- Khách hỏi "tới trạm lúc X có được đi tiếp không": trả lời theo giờ RỜI trạm — tới trước giờ COT vẫn phải rời trạm trước giờ COT.
- Không tự nêu con số giờ COT của từng trạm khi Race Director chưa công bố bảng trạm; không tự đổi giờ.
- ⚠️ Thư viện câu trả lời `support.lib.rieng.v3.md` (mục cung đường và mục 4.3) cùng bản cũ `01_THU_VIEN_CAU_TRA_LOI_v7` đang ghi COT là "thời gian giới hạn hoàn thành" của cả cự ly — **sai với luật mới**, không chép nguyên câu đó vào thư cho tới khi Đức ra bản mới. Thời gian giới hạn của cả cự ly (ví dụ 70 ki lô mét 20 giờ) là khái niệm khác; chưa có lệnh đổi tên khái niệm này, chờ Race Director chốt.

---

## 10. Khuôn thư

Mọi thư gửi ra phải dùng khuôn, **ngắn gọn, có bảng biểu, trình bày đẹp, không lặp ý**, và **hiển thị được trên điện thoại** (có khối `@media` cho dưới 600 và dưới 420 điểm ảnh).

Chữ ký chuẩn sáu dòng, bản tiếng Anh khớp từng dòng (dòng thứ hai bản tiếng Anh: **Sky Paths Support Team**). Từ 05/12/2026 anh chốt tên bộ phận là **Bộ phận hỗ trợ Sky Paths**; khuôn thư và mã gửi thư trên máy còn ghi "Race Jungle" thì sửa theo khi dùng tới:

> Trân trọng, / **Bộ phận hỗ trợ Sky Paths** / Điện thoại: (+84) 33 355 4242 / Thư điện tử: support@skypaths.vn / Zalo Official Account: zalo.me/racejungle / Hướng dẫn đầy đủ: racejungle.com

Dòng *"Hệ thống support được hỗ trợ bởi AI Agents"* có mặt ở **mọi** thư, giữ nguyên cách trình bày: cỡ chữ 50%, màu `#B6BBC0`, không in đậm, không đường kẻ. **Không tự ý đổi cỡ chữ hay thêm đường kẻ.**

---

## 11. Cách viết và cách làm việc

- **Không viết tắt** — trong thư, trong báo cáo, trong tên cột bảng. Viết "ki lô mét", không viết "km".
- **Không ghi đè tệp cũ** — đánh số phiên bản ở cuối tên tệp, bản cũ chuyển vào thư mục `Old + tên chủ đề`.
- Mã lệnh **mặc định chạy thử**, phải thêm `--yes` mới ghi thật. Chạy lô lớn thì **làm 5 ca trước, dừng báo cáo, rồi mới chạy tiếp**.
- **Đọc lại sau mỗi lần ghi** để xác minh — không tin mã trả về.
- Báo cáo **trung thực**: nói rõ cái gì sai, sai ở đâu, đã sửa thế nào. Không giấu, không đổ lỗi.
- Thấy không chắc thì **dừng lại hỏi**, nhất là trước khi xoá dữ liệu hoặc làm điều không đảo ngược được.
- Trước khi tin một đường tra nào mới, **chạy một phép đối chứng** trên một ca đã biết chắc kết quả. Hai đường tra hỏng của hệ này đều bị bắt bằng cách đó.