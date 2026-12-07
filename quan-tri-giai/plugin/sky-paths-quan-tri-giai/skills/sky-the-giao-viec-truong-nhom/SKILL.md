---
name: "sky-the-giao-viec-truong-nhom"
description: "Khối Nhân lực (STAFF-ORCHES) bóc tách bảng tổng triển khai chuyên môn thành bộ thẻ giao việc trưởng nhóm của một giải chạy: mỗi người một tờ A4 đủ người, kinh phí dự kiến (chưa có số thì chữ đỏ chấm chấm), từng khối việc có lịch, số người, đầu mối, bước tiếp theo, cách làm việc và tài liệu giao nhận kèm theo."
---

# Bộ thẻ giao việc trưởng nhóm (bản 3, 18/11/2026)

Khối làm chủ: Nhân lực, task "[skill] RJ P - Layer: STAFF-ORCHES". Race Director giao lệnh và duyệt. Mẫu: Ultra Trail Cao Bằng 2026, thẻ Vân Anh Crew bản 21.

## 1. Thẻ để làm gì

Bảng tổng "<MÃ GIẢI> - TRIỂN KHAI CHUYÊN MÔN" là bảng quản lý của chủ giải: viết gộp, chung chung, TUYỆT ĐỐI KHÔNG GỬI RA NGOÀI. Thẻ giao việc là thứ duy nhất phát cho từng trưởng nhóm: một tờ A4, cụ thể tới mức đọc xong là làm được và ký nhận việc.

## 2. Nguồn và thứ tự làm

1. Nguồn số duy nhất là bảng tổng dạng md, bản mới nhất trong thư mục "Hop trien khai ..." của Race Director. Trước khi làm, kiểm bản trên máy có mới hơn bản lần trước không; nếu khác thì hỏi.
2. Đọc thêm tài liệu các khối đã nộp (Phát bộ số đeo, Gửi đồ, Các buổi lễ, Tính giờ, Hậu cần, An toàn, Đường đua…) để lấy chi tiết; khi lệch thì số của bảng tổng là số đúng, và báo chỗ lệch.
3. Có thay đổi số thì sửa bảng tổng TRƯỚC (bản mới, số bản cuối tên tệp, giữ đủ số trang quy định), rồi mới dựng lại thẻ. Không sửa số thẳng trên thẻ.
4. Dựng thẻ bằng công cụ `dung_the_giao_viec_<ngày>_v<n>.py` bản mới nhất trong "The giao viec .../_Cong cu": đọc bảng tổng, ghép dòng việc theo trưởng nhóm, ghép dòng dự trù, chuyển chi phí từ cột bước tiếp theo sang bảng kinh phí, tự hạ cỡ chữ cho tới khi vừa 1 trang A4. Phải sửa đường dẫn nguồn theo máy đang chạy.
5. Xuất một tệp PDF chung để in duyệt và các thẻ rời, mỗi người một tệp. Đếm trang: mỗi thẻ đúng 1 trang.
6. Soát độc lập trước khi nộp (mục 7).
7. Lưu bản mới, chuyển bản cũ vào thư mục "Old ...". Không ghi đè.

## 3. Bóc tách từng thẻ — 7 bước, làm đủ cho từng người

1. GOM VIỆC: liệt kê mọi việc của người đó trong bảng tổng, kể cả việc nằm rải ở dòng của người khác.
2. TÁCH KHỐI VIỆC: mỗi khối việc một dòng riêng. Không để một ô dài gộp nhiều việc. Ví dụ đội phát bộ số đeo tách 5 dòng: Phát bộ số đeo; Nhận đồ gửi; Trả đồ gửi; Lễ Chăm sóc và Chia sẻ; Lễ trao giải.
3. LỊCH, NGƯỜI, CÁCH LÀM: mỗi khối việc ghi ngày, giờ, địa điểm chính xác; số người dự kiến mỗi buổi hoặc mỗi ca; cách làm cụ thể tại chỗ (ví dụ gửi đồ: chụp ảnh túi, phân loại theo trạm, xếp ở lều gần khu đích theo số đeo để tìm nhanh; trả đồ: tìm theo số đeo, đối chiếu ảnh, cho ký nhận).
4. TỰ PHÂN TÍCH ĐẦU MỐI cho từng khối việc, không chỉ ghi tên trưởng nhóm và không chờ chủ giải chỉ: ai cung cấp đồ hoặc dữ liệu, ai nhận lại, ai chở, ai lo phần mềm, ai nắm tình hình ở trạm; kèm số điện thoại. Ví dụ: người quản lý đội tính giờ cung cấp bộ số đeo cho đội phát; phân loại túi xong thì gọi người phụ trách hậu cần tới ký bàn giao để đưa túi ra trạm.
5. TÀI LIỆU KÈM THẺ: chỗ nào có giao nhận đồ, tiền hoặc dữ liệu thì soạn biên bản hoặc sổ ký một trang A4: bên giao, bên nhận, số nhận, đã dùng hoặc đã phát, còn lại giao lại, lệch, ghi chú; ký lúc nhận và lúc giao lại. Vật phẩm đặc biệt (ví dụ bộ số đẹp) ghi từng món. Trong thẻ ghi rõ "theo biên bản kèm thẻ".
6. CHI PHÍ: mọi thẻ BẮT BUỘC có bảng "Kinh phí dự kiến"; mọi nội dung về chi phí là dòng trong bảng đó; cột cuối của bảng việc chỉ là "Bước tiếp theo". Khoản chưa có số vẫn ghi dòng; ô thành tiền ghi **chữ đỏ `……`** (hoặc "Đề xuất chờ duyệt" kèm phương án và lý do, theo mục 10). Còn khoản đỏ thì dòng Cộng ghi chữ đỏ "chưa đủ: … khoản chờ điền".
7. CÁCH LÀM VIỆC: viết RIÊNG cho từng đội (ai xếp lịch và trình ai duyệt, nhóm Zalo của đội, đi lại, phòng, ăn, xe, luật ca nếu có trạm). Không có mục "Cách làm chung", không chép một danh sách cho mọi thẻ.

## 4. Bố cục một thẻ (đúng thứ tự)

1. Đầu thẻ: tên người, vai, số điện thoại, tên giải và ngày thi đấu.
2. "Người của đội": đội gồm ai, ai tuyển, ai giao, làm ngày nào.
3. "Kinh phí dự kiến": bảng Khoản | Người | Ngày công hoặc ca | Thành tiền; dòng cuối "Cộng". Đặt NGAY DƯỚI "Người của đội", TRÊN "Việc của đội".
4. "Việc của đội": bảng 4 cột — Đầu mục | Mô tả, vị trí, giờ làm, người và đồ cần | Đầu mối | Bước tiếp theo (chỉ bước tiếp theo, không có chi phí). Cột mô tả và cột bước tiếp theo viết gạch đầu dòng sát lề trái.
5. "Cách làm việc".
6. Hai ô ký: người nhận việc; Giám đốc đường chạy duyệt.
7. KHÔNG có chân trang. Nếu phải hạ cỡ chữ dưới 7 mới vừa một trang thì báo và đề xuất cách trình bày.

## 5. Luật nội dung (chủ giải nêu, đã phải sửa nhiều lần)

1. Thẻ của ai thì việc của người đó. Không đưa chế độ, lịch, chi phí hay việc của người khác vào thẻ (ví dụ "đề nghị tự đi lại" của người dẫn chương trình không nằm trong thẻ trưởng nhóm lễ). Việc của Ban Tổ chức (gửi công văn, chọn nhà in) không ghi thành bước của trưởng nhóm. Rà cả 4 cột, bảng kinh phí và mục cách làm việc trước khi xuất.
2. Chỉ mô tả đúng phạm vi chủ giải giao, đúng địa điểm (ví dụ đội lễ chỉ mô tả 2 buổi lễ chính ở sân khấu chính).
3. Số người do khối đề xuất phải ghi rõ là dự kiến, trưởng nhóm xếp lại.
4. Mục tiền tên là "Kinh phí dự kiến". Thù lao trưởng nhóm ghi "thù lao đề xuất", không ghi "trọn gói".
5. Phòng do Ban Tổ chức giao: không tính tiền phòng. Tiền ăn, xe ghi rõ phép tính (người × ngày × mức).
6. Người địa phương: ghi ai tuyển, ai giao, làm ngày nào, ai tập huấn, thù lao mỗi ngày đúng mức chủ giải nêu; không tự cộng thêm khoản.
7. Không ghi ai chốt. Không viết tắt, hoặc chú thích ngay lần đầu. Dùng "giờ COT", nghĩa là giờ muộn nhất phải rời trạm.
8. Số điện thoại người dân, chủ nhà trạm chỉ dùng nội bộ: chỉ in vào thẻ của người trực tiếp làm việc với họ. Không ghi tên và số của chủ giải; đường dây nóng của giải thì in được.
9. Không bịa: thông tin không có thì theo ba mức ở mục 10 (điền, đề xuất chờ duyệt, chữ đỏ `……`). Chỗ tự suy ra phải liệt kê để Race Director xác nhận.
10. Một khoản tiền chỉ nằm ở một thẻ; nếu hai thẻ cùng liên quan thì nêu phương án, không tự cộng vào cả hai mà không báo.
11. ĐỔI VAI một trưởng nhóm (ví dụ 21/11/2026: Duy Việt lên kho tổng ở khách sạn, Hoàng Hùng xuống cổng đích và thu tiền quầy chụp ảnh 360 độ): rà MỌI thẻ, bảng tổng, tài liệu kèm thẻ và phiếu của khối khác có tên người đó làm đầu mối; lập bảng "thẻ nào · dòng nào · đang ghi gì · sửa thành gì"; chuyển cả biên bản kèm thẻ sang người mới; rà việc cũ theo giờ, việc nào xung đột giờ trực mới thì chỉ đề xuất người nhận thay và đưa vào câu hỏi, không tự gán; tài liệu của khối khác (ví dụ phiếu ăn của khối Hậu cần) thì báo khối đó sửa, không tự sửa.
12. Việc thu tiền tại sự kiện (quầy dịch vụ): thẻ ghi ai thu, giá, cách thu, sổ thu có số thứ tự, đối chiếu cuối ca, nộp cho ai; chỗ chưa có ghi "chưa có"; không tự đặt giá, không ghi số tài khoản lên thẻ; kèm sổ thu một trang.
13. Tin Zalo gửi kèm thẻ: xuống dòng bằng Shift+Enter (hoặc dán văn bản nhiều dòng), mỗi ý một dòng có gạch đầu dòng, chia nhóm; không viết một khối liền.

## 6. Người chưa có thẻ

Quét bảng tổng, lập danh sách mọi người có việc mà chưa có thẻ (người lo phần mềm, đầu mối địa phương, đầu bếp, chủ trạm, người trực máy, đơn vị tính giờ…). Đề xuất ai cần thẻ riêng, ai nằm trong thẻ của trưởng nhóm. Không tự bỏ sót.

## 7. Soát trước khi nộp

- Mọi số tiền, giờ, số điện thoại trên thẻ đều có trong bảng tổng; dòng "Cộng" đúng phép cộng.
- Nhìn ảnh từng thẻ: không tràn trang, không vỡ bảng.
- Lỗi đã gặp, phải kiểm:
  - Dòng "Cộng" cộng trùng dòng tổng của bảng dự trù: lọc dòng tổng trước khi cộng.
  - So khớp số tiền bằng chuỗi con ("300.000" khớp nhầm trong "2.300.000") làm rớt khoản: so đúng nguyên số.
  - Khoản đã có trong bảng dự trù của đội lại được chuyển thêm từ cột bước tiếp theo: chỉ chuyển khoản chưa có.
  - Chép nhầm người quản lý một đội từ bản cũ của bảng tổng.
  - Tính tiền phòng vào đội khi Ban Tổ chức đã lo phòng.
  - Tự cộng tiền ăn cho người địa phương ngoài mức thù lao ngày.
  - Thẻ dùng chung một dòng bảng tổng cho hai người nên dính việc của người kia: lọc theo từng thẻ.

## 8. Duyệt và gửi

1. Nộp Race Director: tệp in duyệt chung, thẻ rời, tài liệu kèm thẻ, và báo cáo ngắn (đổi gì, số nào đổi, chỗ tự suy ra cần xác nhận, câu hỏi còn treo, người chưa có thẻ, cỡ chữ từng thẻ).
2. Mở sẵn tệp trên máy và đưa đường dẫn đầy đủ.
3. Chỉ sau khi từng thẻ được duyệt mới gửi thẻ đó cho đúng nhóm đó. Khối không tự gửi ra ngoài; chưa có lệnh gửi thì ghi rõ "chưa gửi".

## 9. Thẻ theo khung nhân sự triển khai (từ plugin 1.1.4, chủ giải tạm chốt 06/12/2026)

Khi Race Director đã dựng "Sổ tay triển khai <MÃ GIẢI>" (sky-race-director mục 6B), mỗi leader trong khung `sky-race-director/references/khung-nhan-su-trien-khai.md` có một thẻ. Thẻ vẫn theo bố cục mục 4 và luật mục 5. Phần "Việc của đội" thêm đúng những dòng sau theo vai:
- **CP-leader:** tên và mã trạm, ki lô mét, loại trạm; giờ mở, giờ đóng, giờ COT; giờ người nhanh nhất và người cuối tới; số người địa phương theo ca; thực đơn, nước; danh sách đồ nhận theo biên bản; sổ qua trạm; giờ báo zone-leader; cách đóng trạm khi người quét cuối qua.
- **Zone-leader:** các trạm của vùng; lộ trình đi vòng và thời gian xe giữa các trạm; giờ báo Leader đường đua; thứ tự cuốn trạm (đóng, dọn, gom rác, gom đồ về kho); việc thay CP-leader khi cần.
- **Route-marker:** chặng từ km … đến km …; ngày đánh dấu, ngày gỡ dấu; vật liệu đánh dấu (số lượng theo độ dài chặng); điểm nguy hiểm, điểm thoát hiểm, trạm gần nhất; việc ngày đua (đi tuần, sửa dấu, sơ cứu, báo người lạc); người dẫn đường địa phương đi kèm.
- **Đội quét cuối:** cự ly, đoạn đi, giờ xuất phát theo người cuối, trạm báo qua, cách đưa người bỏ cuộc về trạm, giờ báo Leader đường đua.
- **Leader trực tổng đài và bộ đàm:** ca trực (có ca đêm), số đường dây nóng, kênh bộ đàm, các nhóm Zalo phải đọc, sổ sự cố, luồng chuyển ca khẩn.
- **Leader khu đích, hậu phương, khu xuất phát, lễ, media** (hậu cần, kho bãi, logistic, tính giờ và trọng tài, racekit và gửi đồ, dinh dưỡng đích, an ninh đích, y tế và cứu hộ, khu xuất phát, lễ, media): số người tuyển theo định mức kèm phép tính; ca; giao nhận theo biên bản kèm thẻ.

Số người trên thẻ lấy từ bảng định biên của sổ tay triển khai. Định mức nào đang là "tạm" thì ghi "dự kiến".

## 10. Chuẩn thẻ trong sổ tay triển khai (chủ giải chốt 06/12/2026)

Áp cho mọi thẻ, theo `sky-race-director/references/chuan-so-tay-trien-khai.md` mục 3 và 4, mẫu là Phụ lục A của tệp `Mau so tay va the giao viec - Sky Paths v10 (than va phu luc A).pdf` cùng thư mục.
1. **Một trang, đủ 8 phần:**
   - dải đầu `<MÃ GIẢI> · THẺ GIAO VIỆC · <số>/<tổng>`;
   - tên vai;
   - khung người nhận (có ô giao việc trong project);
   - người của đội;
   - kinh phí dự kiến (có cột Đơn giá, dòng Cộng);
   - việc của đội (cột "Làm việc với ô và đầu mối");
   - cách làm việc;
   - hai ô ký.
2. **Đủ thông tin:** người nhận đọc xong làm được ngay: làm gì, ở đâu, giờ nào, với ai, cần đồ gì, được bao nhiêu tiền, nộp gì cho ai.
3. **Thiếu thông tin, ba mức:**
   - có nguồn thì điền;
   - suy ra được thì ghi "Đề xuất chờ duyệt", 1 đến 3 phương án, mỗi phương án nói đủ hoàn cảnh, cách làm, chi phí, lý do khuyên chọn. Không nói tắt, không dẫn chiếu khó theo dõi ("xem mục…", "như UTCB"); ghi thẳng nội dung và số thật lấy từ tài liệu thật;
   - không đủ cơ sở gợi ý thì **chữ đỏ và dấu chấm chấm `……`**, kèm một dòng đỏ nói cần điền gì, để Giám đốc điền.
4. Màu đỏ chỉ dùng cho chỗ chờ điền, chỉ trên bản duyệt nội bộ (ngoại lệ của luật bảng màu Key Visual). Bản phát cho người nhận việc không còn chữ đỏ.
5. **Số thẻ không cố định** (chủ giải chốt 07/12/2026): bằng số leader thật trong bảng định biên của sổ tay triển khai, tính từ số trạm, số vùng, số chặng, số cự ly của giải. Không lấy số thẻ của giải khác hay của tệp mẫu. Bộ thẻ là tệp riêng đi kèm sổ tay, mở đầu bằng bảng "Danh sách thẻ" (số thứ tự, vai, phạm vi, người nhận).
6. Soát thêm: tổng số thẻ khớp bảng định biên; mọi thẻ có bảng kinh phí; mọi khoản có số hoặc chữ đỏ; mọi đề xuất có hoàn cảnh và lý do; đếm số chỗ đỏ và số đề xuất, khớp trang câu hỏi của sổ tay.
