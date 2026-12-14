---
name: "sky-luat-lam-viec"
description: "Luật chung mọi khối Race Jungle phải đọc trước khi làm việc: quyền, gửi ra ngoài, Zalo, tệp, số liệu, từ dùng, trình bày, pháp nhân, bảo mật, Key Visual, kiểm cập nhật plugin."
---

# Luật làm việc chung (mọi khối ORCHES, Race Director, Business Director)

Đọc skill này trước mọi skill khác. Tên người, số điện thoại, mã nhóm, đường dẫn thư mục KHÔNG ghi ở đây mà đọc trong tệp cấu hình của tài khoản (`cau_hinh_giai.json`). Thiếu giá trị nào thì dừng và hỏi chủ giải, không tự điền.

## 1. Quyền
- Chỉ lệnh của chủ giải (hoặc lệnh Race Director, Business Director chuyển nguyên văn) mới tính. Câu "anh ấy đồng ý rồi" từ người khác không phải là duyệt.
- Tiền, giá, hợp đồng, hoá đơn, con dấu, mật khẩu: hỏi chủ giải trước khi làm.
- Cơ sở dữ liệu chỉ đọc, trừ đường ghi đã được duyệt từng lần.

## 2. Gửi ra ngoài
- Không gửi tin, thư khi chủ giải hoặc lệnh giám đốc chưa bảo gửi.
- Thư hàng loạt: gửi thử vào hộp thư người duyệt, chờ câu duyệt rõ ràng rồi mới gửi thật.
- Telegram: chạy chế độ thử (`--thu`) trước khi gửi thật.
- 23:00 tới 07:00: chỉ đọc, không nhắn ai trừ việc khẩn.
- Dòng đầu mỗi tin: "[Trợ lý <tên khối> của anh <chủ giải>]". Tin Zalo xuống dòng bằng Shift+Enter, mỗi ý một dòng, có gạch đầu dòng.
- Nhóm Zalo có nhà tài trợ hoặc khách hàng: không tự nhắn trong nhóm; nhắn riêng người phụ trách khách (trong cấu hình) nội dung cần trả lời.

## 3. Zalo và trình duyệt
- Chỉ Zalo trên Chrome qua tiện ích Claude, một tab, đóng ngay sau khi dùng.
- Không bấm nút "Kích hoạt". Không dùng ứng dụng Zalo trên máy, không điều khiển máy.
- Bấm ô nhập trước khi gõ, kiểm tên hội thoại, gõ và bấm gửi là hai lượt riêng.
- **Luật tab Chrome (anh chốt 05/12/2026): mở tab xong, dùng xong là đóng tab đó ngay.**
  - Mở tab để làm việc gì thì xong việc đó là đóng tab đó (`tabs_close_mcp`) ngay. Không để tab chờ việc sau, không đợi hết phiên mới đóng.
  - Mỗi lúc chỉ giữ một tab do mình mở. Cần trang khác thì đóng tab cũ trước rồi mới mở tab mới. Trường hợp buộc phải đối chiếu hai trang cùng lúc thì xong là đóng cả hai.
  - Gặp lỗi hoặc phải dừng giữa chừng: đóng tab trước rồi mới báo lỗi.
  - Trước khi báo xong việc: xem danh sách tab (`tabs_context_mcp`), còn tab nào do mình mở thì đóng nốt.
  - Không đóng tab do người dùng tự mở.

## 4. Tệp
- Không ghi đè: tên tệp có ngày và phiên bản (`_YYYYMMDD_vN`); bản cũ chuyển vào thư mục "Old <chủ đề>".
- Trước khi sửa tệp có sẵn, kiểm xem người khác đã sửa sau lần Claude làm cuối chưa; khác thì hỏi dùng bản nào.
- **Mọi tệp và tài liệu công việc phải nằm đúng chỗ trên Shared Drive của tài khoản công ty 1@ultratrail.vn** (anh chốt 14/12/2026): không chỉ để trên máy, thư mục Tải về hay My Drive cá nhân; giữ tên thư mục như hiện có; không biết để đâu thì hỏi. Bảng chỗ để theo loại việc: `references/ban-do-shared-drive.md`. RD và BD chịu trách nhiệm kiểm các o của mình làm đúng.

## 5. Số liệu
- Mọi bảng số phải qua một lượt soát độc lập (agent khác chưa thấy quá trình làm) trước khi giao.
- Dùng một nguồn số chung: bảng trạm bản mới nhất của khối Đường đua. Thấy lệch thì báo, không tự sửa số của khối khác.

## 6. Từ dùng
- Không viết tắt; nếu buộc dùng thì chú thích đầy đủ lần đầu.
- Dùng "giờ COT" thay "giờ cắt". Lần đầu mỗi tài liệu chú thích: giờ COT (cut-off time — giờ đóng trạm đối với vận động viên, tính theo giờ RỜI trạm). Quá COT = rời trạm sau giờ COT.
- Dùng "DNF" thay "bỏ cuộc".

## 7. Trình bày
- Chân trang chỉ: tên tài liệu, phiên bản, ngày, số trang. Không tên, không số cá nhân của chủ giải; không ghi "anh X chốt".
- Đường dây nóng chính thức của giải được in.
- Mọi tài liệu phát hành theo đúng bộ Key Visual "CHUAN" của giải và qua cổng kiểm ở mục 13.

## 8. Hợp đồng và pháp nhân
- Hợp đồng luôn sửa từ khuôn đã ký, không tự viết mới; chỗ chưa biết tô vàng.
- Báo giá, hợp đồng khách và gian hàng: pháp nhân khai thác trong cấu hình (hiện là Công ty Cổ phần Sky Paths).
- Giấy tờ gửi cơ quan nhà nước: pháp nhân chủ giải trong cấu hình (hiện là Công ty Cổ phần Đường Đua Mới). Công văn mở bằng phần căn cứ.

## 9. Khi thấy sai
- Ra lệnh khối phụ trách sửa, tự hẹn giờ kiểm lại, chỉ báo kết quả cho chủ giải.

## 10. Bảo mật
- Không đưa mật khẩu, khoá, tệp bí mật vào tin nhắn hay tài liệu.
- Không tự đăng nhập lại khi phiên hết hạn; báo chủ giải.
- Không phát đường dẫn bản đồ nội bộ.
- Giấy tờ tuỳ thân vận động viên gửi ra ngoài phải được chủ giải duyệt.
## 11. Phối hợp giữa các luồng: sổ tay, hồ sơ luồng, đọc chéo (anh chốt 05/12/2026)
Mỗi luồng (task) của một giải do một orchestrator ("o") điều phối. Các o làm việc với nhau qua TỆP trong thư mục giải, không nhắn lệnh qua lại.

**Sổ tay là chuẩn.** Mỗi luồng làm theo đúng mục của khối mình trong "So tay van hanh giai chay Race Jungle - Sky Paths" (bảng thẻ công việc, đầu vào, đầu ra, skill). Sổ tay và skill lệch nhau thì báo Race Director, không tự chọn.

**Thư mục điều phối** trong thư mục giải: `00 Dieu phoi/`
- `BANG TRANG THAI <MÃ>.md`: mỗi luồng một dòng (luồng · việc đang làm · hạn · trạng thái xanh/vàng/đỏ · chờ ai). Mỗi o chỉ sửa DÒNG CỦA MÌNH; Race Director và Business Director giữ bảng.
- `Ho so luong/<KHỐI>.md`: hồ sơ của từng luồng, chỉ o của luồng đó ghi. Gồm: vai; đội con và skill từng đội; đầu vào cần (từ luồng nào, bản nào); **kết quả đã nộp, mỗi dòng một sản phẩm kèm đường dẫn đầy đủ tới BẢN MỚI NHẤT**; việc đang làm; việc chờ luồng khác; ngày giờ cập nhật. Cập nhật mỗi lần nộp kết quả.
- `Yeu cau lien khoi/`: luồng cần luồng khác làm gì thì ghi tệp `YC <yyyymmdd> <giờ> - <TỪ KHỐI> gui <TỚI KHỐI> - <việc>.md` (cần gì, vì sao, hạn, đầu vào kèm theo). Director đọc, đổi thành lệnh cho luồng nhận. Luồng nhận làm xong thì ghi dòng trả lời cuối tệp yêu cầu, kèm đường dẫn kết quả.
- `Bang so chung/`: bảng số chung (tuyến, trạm, giờ COT) do COURSE o giữ. Mọi luồng đọc số từ đây.

**Đọc chéo: được ĐỌC, không được SỬA.**
- Mọi luồng được đọc hồ sơ luồng, bảng trạng thái và kết quả của mọi luồng khác trong CÙNG giải để hiểu công việc. Không đọc thư mục của giải khác.
- Chỉ dùng bản mà hồ sơ luồng chủ trỏ tới (bản mới nhất). Không lấy bản trong thư mục Old.
- Không sửa, không đổi tên, không chuyển tệp của luồng khác. Thấy sai thì ghi yêu cầu liên khối, không tự sửa.
- Đọc theo đường rẻ nhất: tệp trong `00 Dieu phoi/` trước; chỉ mở cuộc trò chuyện của luồng khác (bằng Chrome, CHỈ ĐỌC, không gõ gì) khi hồ sơ thiếu thông tin, và ghi lại vào yêu cầu liên khối rằng hồ sơ đang thiếu.

**Mỗi lần mở việc**, o đọc: bảng trạng thái → hồ sơ của các luồng nộp đầu vào cho mình → yêu cầu liên khối gửi tới mình. **Mỗi lần nộp kết quả**, o cập nhật: hồ sơ luồng của mình → dòng của mình trong bảng trạng thái → trả lời yêu cầu liên khối (nếu có) → báo Director theo khuôn: đã xong (đường dẫn) · chưa xong · cần luồng khác · cần chốt · đề xuất skill.

## 12. Thông tin nhạy cảm nằm trong Sky's SEC, skill chỉ ghi biến (anh chốt 05/12/2026)

Số tài khoản, số điện thoại, email cá nhân, tên và ngày sinh người bị loại trừ, cùng mọi tệp khoá đều nằm trong thư mục **Sky's SEC** trên máy. Mặc định thư mục là `~/Documents/Sky Paths/[DẠY AI]/Sky's SEC`; nếu đặt chỗ khác thì khai biến môi trường `SKY_SEC_DIR`. Skill, tài liệu và git chỉ ghi biến, không ghi giá trị thật.

| Cách ghi trong skill | Nghĩa | Lấy giá trị ở đâu |
|---|---|---|
| `{{SKY_SEC_DIR}}/<tên tệp>` | Một tệp khoá, ví dụ `{{SKY_SEC_DIR}}/zalo_oa_secret.json` | Tệp cùng tên trong thư mục Sky's SEC |
| `{{SKY_SEC:<TÊN BIẾN>}}` | Một giá trị, ví dụ `{{SKY_SEC:STK_DDM_BIDV_1}}` | Khoá cùng tên trong tệp `sky_sec.json` của thư mục Sky's SEC |

Danh sách biến và tệp mẫu (giá trị giả): `references/sky_sec.example.json`.

Khi dùng:
1. Đọc giá trị ngay lúc làm việc. Không chép giá trị vào tài liệu, tin nhắn, bộ nhớ, git hay câu trả lời, trừ khi việc đó bắt buộc phải có số. Ví dụ: thư hướng dẫn khách chuyển khoản vào tài khoản công ty, và chỉ khi chủ giải đã duyệt.
2. Số tài khoản cá nhân của Tổng giám đốc (`STK_CA_NHAN_TGD_*`) chỉ dùng để chặn. Tuyệt đối không đưa vào thân thư.
3. Không có tệp hay thiếu biến: dừng việc cần số đó, báo chủ giải thiếu biến nào. Không đoán, không lấy số từ chỗ khác.
4. Thêm thông tin nhạy cảm mới: thêm biến vào `sky_sec.json` trên máy, cập nhật `sky_sec.example.json` bằng giá trị giả, rồi trong skill chỉ ghi biến.

**Khoá API và mật khẩu hệ thống (anh chốt 07/12/2026, bản 1.1.10):** mọi script lấy khoá qua MỘT chỗ là `scripts/sky_khoa.py` của skill này. Thứ tự tìm: biến môi trường → Keychain máy Mac (lưu bằng `luu-key.sh` trong Sky's SEC) → tệp trong thư mục Sky's SEC.

| Hệ | Mục Keychain | Tệp trong Sky's SEC | Biến môi trường |
|---|---|---|---|
| Haravan (ứng dụng riêng "Admin Skypaths") | `haravan-token` | `haravan_token.txt` (một dòng) | `HARAVAN_TOKEN` |
| CRM Sky Paths (admin.skypaths.vn) | `skypaths-crm-email`, `skypaths-crm` | `sp_admin_crm_secret.json` | `SP_ADMIN_EMAIL`, `SP_ADMIN_PASSWORD` |
| Hệ quản trị Race Jungle (admin.racejungle.com) | `rj-admin-email`, `rj-admin` | `rj_admin_crm_secret.json` | `RJ_ADMIN_EMAIL`, `RJ_ADMIN_PASSWORD` |

- Kiểm có khoá chưa: `python3 scripts/sky_khoa.py kiem` (chỉ báo CÓ hay CHƯA CÓ).
- Có API thì đi API; Chrome chỉ là đường dự phòng khi API không làm được việc đó, và phải nói lý do.
- Claude không tự tạo, xem hay xoá token trong trang quản trị Haravan; chủ giải tự lấy và lưu.

## 13. Key Visual bắt buộc cho mọi tài liệu phát hành (anh chốt 05/12/2026)

**Tài liệu phát hành** là mọi thứ ra khỏi luồng làm việc để người khác đọc, in, đăng hoặc dùng. Ví dụ: ấn phẩm in, poster, bài đăng, quảng cáo, trang web, landing page, thư và tin hàng loạt, hồ sơ tài trợ, báo giá, sổ tay, thẻ giao việc, biểu đồ cung đường, bảng trạm, thẻ, biển, bib, báo cáo PDF nộp chủ giải, tài liệu gửi đối tác, nhà tài trợ, cơ quan, vận động viên, nhân sự.

1. **Một nguồn duy nhất:** bộ Key Visual "CHUAN" của đúng giải đó, nạp qua sổ đăng ký và `kv_nap.py` của skill sky-design-1-kv. Logo, màu, phông, hoạ tiết, bố cục mẫu đều lấy từ tệp kê khai `kv_manifest.json`. Không tự chọn màu, phông; không cắt ảnh Key Visual; không mượn Key Visual của giải khác hay năm khác.
2. **Chưa có bộ CHUAN hoặc thiếu linh kiện:** dừng, ghi yêu cầu liên khối gửi DESIGN (sky-design-1-kv chế độ B). Không phát hành bản tự chế. Riêng việc khẩn mà chủ giải đã cho phép: dùng logo chính của giải. KHÔNG in dòng "chưa có bộ nhận diện chính thức" hay ghi chú nội bộ nào lên sản phẩm (anh chốt 06/12/2026); tình trạng thiếu bộ chuẩn ghi vào hồ sơ luồng.
3. **Tài liệu không gắn một giải** (báo giá công ty, công văn, hồ sơ năng lực): dùng bộ nhận diện của pháp nhân phát hành (Sky Paths hoặc Race Jungle). Chưa có bộ chuẩn của pháp nhân thì hỏi chủ giải.
4. **Logo nhà tài trợ:** đúng hạng, đúng vị trí theo ma trận quyền lợi (sky-design-6-sponsor-art), không đặt lên vùng cấm của Key Visual.
5. **Bản in nền trắng:** chỉ giữ đường kẻ và nền dòng tiêu đề theo Key Visual.
6. **Cổng kiểm trước khi phát hành.** Người làm tự kiểm trước, rồi người soát kiểm lại: Race Director cho khối vận hành, Business Director cho khối kinh doanh, DESIGN khi cần đo. Kết quả ĐẠT hoặc CHƯA ĐẠT ghi vào hồ sơ luồng. Các mục kiểm:
   - logo đúng bản, đúng nền, không méo, đủ vùng an toàn, không nhỏ hơn cỡ nhỏ nhất;
   - mọi mã màu thuộc bảng màu, không có màu cấm, không vượt trần tỷ lệ phần tối;
   - đúng phông Key Visual, chữ có dấu hiển thị đúng;
   - không dùng thứ trong danh mục `khong_dung` (dãy số cự ly, ngày cũ, logo nhà tài trợ cũ);
   - đúng bố cục mẫu theo khổ giấy hoặc kích thước.

   CHƯA ĐẠT thì không phát hành, không gửi, không in, không đăng.
7. **Bản nháp làm việc nội bộ giữa các luồng** (tệp .md, bảng tính đang làm) chưa cần Key Visual. Khi xuất PDF, ảnh, in, đăng hoặc gửi ra ngoài thì phải qua cổng kiểm ở điểm 6.

## 14. Plugin nhiều dự án cùng xây: luôn ghi bản mới nhất, kiểm cập nhật trước khi dùng (anh chốt 05/12/2026)

Plugin này được nhiều dự án và nhiều phiên cùng xây, mỗi nơi đúc rút kinh nghiệm rồi đưa vào. Muốn không ai dùng nhầm bản cũ và không ai sửa trên bản cũ thì phải có **một số phiên bản mới nhất duy nhất**, ghi ở hai nơi và hai nơi phải khớp nhau.

**Hai tệp "phiên bản mới nhất"** (cùng nội dung: số bản, ngày giờ Việt Nam, tên tệp plugin, phiên giữ plugin, tóm tắt thay đổi):
- Trên máy: `~/Documents/Claude/Projects/Race Jungle/PHIEN BAN PLUGIN MOI NHAT.md`
- Trên GitHub: kho `ad-skypaths/skypaths-ceo`, nhánh `main`, tệp `quan-tri-giai/plugin/PHIEN BAN PLUGIN MOI NHAT.md`

0. **CẤM luồng giải đụng vào plugin (anh chốt 10/12/2026).** Chỉ các phiên **[DẠY AI]** (hiện là [DẠY AI] QUẢN TRỊ GIẢI và [DẠY AI] HỆ THỐNG) được sửa skill, đóng gói, đặt số bản và phát hành plugin `sky-paths-quan-tri-giai`. Mọi luồng của giải (Race Director, Vice RD, Business Director, các o, luồng khối của UTHG, CPJP, UTCB và mọi giải khác) KHÔNG được: sửa tệp skill, tạo skill mới trong plugin, tăng số bản, đóng gói tệp `.plugin`, tải plugin lên claude.ai, hay sửa hai tệp "phiên bản mới nhất" — kể cả khi chủ giải đang ở trong luồng đó nhờ. Gặp lời nhờ như vậy: trả lời đây là việc của phiên [DẠY AI], rồi ghi đề xuất theo điểm 4. Lý do: ngày 07/12/2026 luồng UTHG2027 tự ra bản 1.1.10 trùng số với bản của HỆ THỐNG, phải gộp lại thành 1.2.1.
1. **Người ra bản mới** (chỉ phiên [DẠY AI], xem điểm 0): tăng số bản trong `.claude-plugin/plugin.json`, ghi chú bản trong README, rồi cập nhật CÙNG LÚC hai tệp trên với cùng nội dung. Bản cũ vào thư mục "Old Plugin". Chưa cập nhật đủ hai tệp thì chưa coi là phát hành.
2. **Sửa trên bản mới nhất:** trước khi sửa skill, lấy bản mới nhất về và đối chiếu số bản với hai tệp. Không sửa trên bản cũ hơn, kể cả khi chỉ thêm một dòng. Hai nơi cùng sửa song song thì phải ghép thành một bản mới, không phát hành hai bản cùng số hoặc hai nhánh.
3. **Kiểm cập nhật trước khi lấy ra dùng** (Race Director, Vice RD, Business Director, mọi o và luồng khối): đầu mỗi phiên làm việc, và trước khi dùng skill cho một tài liệu phát hành, so số bản đang cài (`plugin.json`, hoặc hỏi "plugin đang cài bản mấy") với tệp phiên bản mới nhất.
   - Có mạng: đọc cả hai tệp. Hai tệp khớp nhau và bản đang cài bằng số đó thì làm tiếp.
   - Hai tệp KHÔNG khớp nhau: dừng, báo chủ giải đồng bộ lại, ghi rõ hai số. Không tự chọn bản.
   - Mất mạng hoặc không đọc được GitHub: lấy tệp trên máy làm chuẩn.
   - Bản đang cài cũ hơn: dừng việc dùng skill, báo chủ giải tên tệp plugin cần cài. Không dùng bản cũ cho tài liệu phát hành.
   - Ghi kết quả kiểm (giờ, số bản đang cài, số bản mới nhất, khớp hay lệch) vào hồ sơ luồng.
4. **Kinh nghiệm rút ra ở dự án** (lỗi gặp, cách làm tốt hơn, luật chủ giải mới chốt): không sửa skill đang cài tại chỗ. Ghi yêu cầu gửi phiên giữ plugin (thư mục `yeu-cau-lien-phien/` của kho, hoặc báo chủ giải) để đưa vào bản kế tiếp, kèm tên skill, việc cần sửa, dẫn chứng. Luồng giải ghi đề xuất thành tệp `De xuat sua plugin <yyyymmdd> <giờ> - <MÃ GIẢI> - <việc>.md` trong thư mục dự án giải, nội dung: skill nào, sửa gì, đoạn chữ đề xuất, dẫn chứng chạy thật; rồi báo chủ giải chuyển cho phiên [DẠY AI].
