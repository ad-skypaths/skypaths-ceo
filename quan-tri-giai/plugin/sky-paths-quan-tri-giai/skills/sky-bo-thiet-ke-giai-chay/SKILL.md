---
name: "sky-bo-thiet-ke-giai-chay"
description: "Bộ thiết kế trọn gói của một giải chạy Race Jungle / Sky Paths: gom đầu vào (KV, ý tưởng KV, logo gốc, icon, phông, màu, quyền lợi nhà tài trợ, mặt bằng) rồi điều phối thi công, ấn phẩm in, số báo danh, trực tuyến, Sponsor Art, vật phẩm."
---

# Bộ thiết kế của một giải chạy

Dùng khi làm BẤT KỲ phần thiết kế nào của một giải: Key Visual, mặt bằng, thi công, ấn phẩm in, số báo danh, ấn phẩm trực tuyến, Sponsor Art, vật phẩm kỉ niệm, video. Skill này là khung chung; mỗi giải chỉ khác ĐẦU VÀO.

Luật chung (áp mọi bước):
- Tiếng Việt, KHÔNG viết tắt (buộc dùng thì chú thích ngay lần đầu, kể cả mã nội bộ). Giữ nguyên tên task từng ký tự.
- Tài liệu gửi ra ngoài chỉ một đầu mối: "Mr Đặng Đức — Giám đốc".
- Không ghi đè: số phiên bản ở cuối tên tệp, bản cũ chuyển vào thư mục "Old" + chủ đề. Không dùng `rsync --delete`.
- Hỏi trước khi giả định; Giám đốc bận thì tự quyết và ghi rõ ở mục "Các quyết định tự đưa ra".
- Bảng có số và mọi bản giao: một agent soát lỗi độc lập kiểm trước.
- KHÔNG tự gửi cho nhà in, đơn vị thi công, nhà tài trợ — chỉ soạn sẵn.
- Xong đóng tab trình duyệt; luôn đưa đường dẫn bấm được hoặc mở sẵn thư mục.

## 1. Đầu vào của bộ thiết kế (gom đủ trước khi vẽ)

| Đầu vào | Nguồn | Kiểm |
|---|---|---|
| Thông tin giải | Điều lệ, lịch trình đã chốt, bảng quân số theo cự ly, danh sách cự ly, điểm xuất phát/đích, trạm | Ngày, địa điểm, cự ly, quân số khớp các nguồn |
| Key Visual chuẩn | Sổ đăng ký `Shared drives/Race Jungle/RJ Marketing/Ads, Content & Media/Design/RJ Design/2. RJ Design (update)/00_SoDangKy_KV_ChuanTheoGiai_v*.md` → `<Tên giải>/<Năm>/KV/<thư mục đuôi " - CHUAN">` | Chỉ tệp `_ChinhThuc_`; không dùng `Old*` |
| Ý tưởng Key Visual | Tệp đọc trước + quy chuẩn trong thư mục chuẩn (câu chuyện, yếu tố biểu tượng chính và phụ, tinh thần màu) | Hiểu ý tưởng trước khi bố cục |
| Logo gốc | `05_Logo_CumLogo`: logo giải, icon giải (ví dụ đội nón), cụm logo, logo đơn vị tổ chức ("Organized by"), logo đối tác đồng hành ("powered by") — bản nền sáng và nền tối | Đúng bố cục cụm logo, vùng an toàn, cỡ nhỏ nhất; CẤM vẽ lại logo bằng chữ |
| Icon, yếu tố, hoạ tiết, nền | `01`–`04` của thư mục chuẩn | Dùng tệp gốc, không vẽ phỏng |
| Phông chữ | `00_Font` (phông riêng của giải nếu có, ví dụ phông có sẵn dấu mũ cách điệu) + phông thân bài | Phông có sẵn dấu cách điệu thì CẤM chồng bằng mã |
| Bảng màu | `07_QuyChuan/BangMau` (biến CSS, tệp Illustrator RGB/CMYK) + luật tỷ lệ màu của quy chuẩn | Chỉ mã trong bảng; mã CMYK quy đổi phải in thử |
| Quyền lợi nhà tài trợ | Bảng tính Google Sheet "SKY PATHS - SPONSOR" (https://docs.google.com/spreadsheets/d/1UtLmcY2UJ-ijeBCVouiLDmkhDclZ-0Jg_TMAajCmwc4): trang "Tổng Hợp List NTT" (danh vị, trạng thái) và trang "Trả Quyền Lợi <mã giải năm>" | Lập ma trận (mục 3) |
| Logo nhà tài trợ | Tệp gốc của từng nhãn (hồ sơ nhãn, thư mục Sponsor Art) | Giữ màu gốc; thiếu thì ghi "thiếu tệp logo gốc" |
| Mặt bằng | Task Layout của giải: bản vẽ 2D có khu và mã hạng mục | Mã khu dùng chung cho thi công |
| Kích thước, số lượng năm trước | Tệp sản xuất năm trước, báo giá cũ | Dùng lại khi chưa có số mới |
| Đơn vị sản xuất | Nhà in, đơn vị số báo danh (riêng), đơn vị thi công | Mỗi đơn vị một gói riêng |

Thiếu Key Visual chuẩn: làm bước 2.1 trước, không mượn nhận diện giải khác.

## 2. Thứ tự dựng
1. **Key Visual chuẩn** (task KV của giải): ý tưởng → yếu tố, icon, hoạ tiết, nền → cụm logo → phông (kể cả chữ có dấu cách điệu) → bảng màu của người thiết kế → luật tỷ lệ màu → QUY CHUẨN BẰNG VĂN BẢN có số đo + danh sách kiểm trước khi giao → tệp đọc trước 3 trang (logo + icon, màu, phông + thư mục) → gói nén chỉ bản chính thức. Ghi vào sổ đăng ký.
2. **Mặt bằng** (task Layout): khu, mã hạng mục, kích thước định vị.
3. **Danh sách kiểm tổng của khối thiết kế** (tệp gốc duy nhất, các task con đồng bộ về): trang tính Hướng dẫn + bảng tổng kiểm soát (đếm mục, đã xong, cần chốt bằng công thức), Key Visual, Mặt bằng, Thi công, Ấn phẩm IN, Ấn phẩm Online, Sponsor Art, Vật phẩm kỉ niệm.
4. **Ma trận quyền lợi nhà tài trợ** (mục 3).
5. **Các khối thiết kế** (mục 4), chạy song song.
6. **Kiểm, đồng bộ về danh sách kiểm tổng, đóng gói bàn giao** (mục 5).

## 3. Ma trận quyền lợi nhà tài trợ
- Đọc trang "Trả Quyền Lợi" của giải bằng bộ đọc CSV (ô nhiều dòng; kiểm số cột từng dòng). Cột: Booth Expo Day, Booth Finish, Post giới thiệu, Post cảm ơn, Email, Album ảnh, MC đọc, Ảnh bìa FB, NTT Trao giải, Cổng start/finish, Nền stage, Nền khu race kit, Bảng chỉ dẫn, Sổ tay vđv, Bib vđv, Bảng giải thưởng, Video recap, Standy timeline/route, Web - khối ntt, Back drop/Frame, Quyền lợi đặc thù, Khác. "v" = được hiện logo.
- Tệp Excel 4 trang tính: Ma trận (hạng mục × nhãn, ấn phẩm, task phụ trách, số nhãn) · Theo nhà tài trợ (danh vị chính thức) · Thiết kế riêng phát sinh (tách từ Quyền lợi đặc thù và Khác) · Cần chốt (nhãn chưa nhập, cấp độ trống, nhãn không có quyền, lệch hồ sơ, ô bôi vàng trên bảng gốc).
- Ánh xạ: thi công ← cổng, phông sân khấu, phông khu nhận bộ vật phẩm, phông chụp ảnh, bảng đứng lịch trình/cung đường, bảng chỉ dẫn, gian hàng; in ấn ← số báo danh, bảng giải thưởng, thẻ báo chí, tờ rơi; trực tuyến ← sổ tay trực tuyến, ảnh bìa, web, bài đăng, thư điện tử; biên tập ← video, album; vận hành ← trao giải, người dẫn chương trình đọc.
- Luật: mỗi ấn phẩm ĐÚNG tập nhãn được quyền — không thiếu, không thừa; danh vị chính thức; thứ tự theo cấp độ (trống thì theo thứ tự bảng, ghi "tạm"). Không tự sửa bảng của bộ phận bán hàng.
- Lưu: thư mục Sponsor Art của giải, `<MaGiai><Nam> - Ma tran quyen loi hien thi nha tai tro v<n> <ngày>.xlsx`.

## 4. Các khối và luật riêng
- **Thi công**: chia theo khu và mã của mặt bằng; dùng lại kích thước năm trước; trán lều vẽ NGANG; cổng theo bản vẽ Giám đốc. Gói mời báo giá gửi ra ngoài phải sạch chữ nội bộ (tên tệp, "cần chốt", "dự toán", "Giám đốc vẽ", tên trang tính, mã cũ, số dòng): Excel có ô đơn giá vàng + thành tiền công thức + PDF mặt bằng kèm danh mục; số trên bản vẽ chỉ để định vị, kích thước theo bảng.
- **Ấn phẩm IN**: CHỈ in ấn thật giao nhà in; không đưa thi công, vật phẩm xưởng riêng. Trang tổng hợp A4 ngang theo nhóm, mỗi ấn phẩm: hình mẫu đúng tỷ lệ, kích thước, tràn lề 3 mm, chất liệu, gia công, số lượng + cách tính, nội dung bắt buộc, tệp gửi in (CMYK, 300 điểm ảnh mỗi inch, phông chuyển nét), hạn tính ngược từ ngày giải. Kèm bảng danh mục Excel cho nhà in điền giá.
- **Số báo danh**: đơn vị in riêng; mỗi vận động viên 1 bib ngực + 1 bib ba lô + 3 thẻ gửi đồ; số bib = số huy chương đã chốt, gồm người dẫn tốc độ và quét cuối; đánh số theo chữ số đầu của cự ly; in tên riêng; chip dán sau bib. Danh sách tên là dữ liệu cá nhân — không đưa vào gói cho đội thiết kế.
- **Ấn phẩm trực tuyến**: đúng kích thước từng nền tảng, vùng an toàn, lịch đăng tính ngược.
- **Sponsor Art**: theo ma trận; logo nhãn màu gốc; mỗi thiết kế ghi quyền lợi hợp đồng nó thực hiện và người duyệt bên nhãn.
- **Vật phẩm kỉ niệm** (áo, huy chương): theo bản sản xuất đã duyệt; ảnh chính thức lấy từ trang của giải.

## 5. Kiểm và bàn giao
- Trước khi giao mỗi ấn phẩm: danh sách kiểm của quy chuẩn Key Visual + đúng tập nhãn nhà tài trợ + soi phóng to chữ có dấu cách điệu và cụm logo + tỷ lệ màu tối đúng luật + không chữ nội bộ ở bản gửi ra ngoài.
- Đồng bộ mọi số liệu thay đổi về danh sách kiểm tổng; task con không tự sửa danh sách kiểm tổng, chỉ báo "Chênh lệch cần báo Orchestrator".
- Gói cho đội thiết kế: một tệp zip chỉ bản mới nhất, chia thư mục theo khối, có tệp đọc trước; bỏ Old, tệp tạm, dữ liệu cá nhân.

## 6. Tổ chức và dạy task con
Sáu lớp, mỗi lớp một skill riêng: 1 Key Visual `sky-design-1-kv` · 2 Mặt bằng `sky-design-2-layout` · 3 Thi công `sky-design-3-posm` · 4 Ấn phẩm in `sky-design-4-an-pham-in` · 5 Trực tuyến `sky-design-5-online` · 6 Sponsor Art `sky-design-6-sponsor-art` (task "[skill] RJ D - Layer: Design <số>-<tên>"). Mỗi giải có một task Leader Design (skill `sky-leader-design-giai`) đứng giữa DESIGN-ORCHES và 4 khối 3–6. DESIGN-ORCHES giao việc cho Leader, Leader chia việc cho khối; khối báo chênh lệch về Leader.
Khi mở task con cho một giải, Leader gửi: (1) đầu vào mục 1 của giải đó (đường dẫn cụ thể), (2) luật khối của task ở mục 4, (3) ma trận nhà tài trợ phần của task, (4) yêu cầu: học thuộc quy chuẩn Key Visual và viết bản tóm tắt cho đúng loại sản phẩm của task, làm 3 mẫu thực hành, tự chấm theo danh sách kiểm, agent độc lập chấm lại, rồi mới làm hàng loạt.

## Thay đổi bản này
- 08/11/2026: thêm tầng Leader Design mỗi giải và sáu skill lớp (mục 6).
- 07/11/2026: bản đầu, đúc kết từ bộ thiết kế Ultra Trail Cao Bằng 2026 (Key Visual nón lá, phông UTCB 2026, bảng màu chuẩn, ma trận quyền lợi nhà tài trợ v2).