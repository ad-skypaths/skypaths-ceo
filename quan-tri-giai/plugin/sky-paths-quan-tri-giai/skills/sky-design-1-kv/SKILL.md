---
name: "sky-design-1-kv"
description: "Lớp Thiết kế 1 — Key Visual và bộ nhận diện của một giải chạy: dựng mới hoặc bóc tách KV cũ thành bộ linh kiện rời, có tệp kê khai cho mọi lớp và agent khác nạp thẳng, quy chuẩn, sổ đăng ký."
---

# Lớp Thiết kế 1 — Key Visual (task "[skill] RJ D - Layer: Design 1-KV")

Khung chung: đọc `sky-bo-thiet-ke-giai-chay` trước. Lớp này là NGUỒN nhận diện cho MỌI nơi dùng: các lớp thiết kế 2–6 VÀ các lớp vận hành (Course, Logistic, Race Director…) khi họ làm sổ tay, biểu đồ cung đường, bản giao việc. Không có Key Visual chuẩn thì không lớp nào được vẽ.

**Thước đo "đạt":** một agent chưa từng thấy Key Visual, chỉ đọc tệp kê khai (mục 2), dựng được một trang đẹp đúng nhận diện mà KHÔNG phải tự cắt ảnh, tự rút màu, tự đoán phông hay tự tìm logo.

## Bài học gốc (08/11/2026)
COURSE-ORCHES thử dựng biểu đồ cung đường với Key Visual Cúc Phương 2024. Giám đốc: "chưa đẹp, bóc tách kém". Cụ thể: dán nguyên ảnh Key Visual thu nhỏ thay logo, hoạ tiết cắt thô từ ảnh, màu rút tự động, phông trung tính vì phông chưa tải về máy, dãy số cự ly trong ảnh lệch cự ly thật. Nguyên nhân: giải đó chỉ có ảnh Key Visual phẳng, KHÔNG có bộ linh kiện rời, và lớp này chưa có quy trình bóc tách. => Mọi Key Visual phải thành BỘ LINH KIỆN + TỆP KÊ KHAI trước khi lớp khác dùng.

## 1. Hai chế độ làm việc
- **A. Dựng mới** (giải năm nay): theo mục 4.
- **B. Bóc tách Key Visual có sẵn** (giải cũ, năm trước, hoặc chỉ có ảnh): theo mục 5. Ra cùng bộ linh kiện và tệp kê khai như chế độ A, đánh dấu mức độ tin cậy từng linh kiện.
Khi lớp khác xin nhận diện của một giải chưa có trong sổ đăng ký: lớp này làm chế độ B trước, lớp kia chờ, KHÔNG để lớp kia tự cắt ảnh.

## 2. Tệp kê khai `kv_manifest.json` (bắt buộc, đặt ở gốc thư mục chuẩn)
Mọi đường dẫn tương đối từ thư mục chuẩn. Trường tối thiểu:
```
giai, nam, ban, trang_thai (chinh_thuc | boc_tach | thu_nghiem), ngay
cau_chuyen: biểu tượng chính, phụ, tinh thần màu (2–3 câu)
logo: { giai_nen_sang, giai_nen_toi, icon, cum_logo_nen_sang, cum_logo_nen_toi, don_vi_to_chuc, doi_tac_dong_hanh }
      mỗi mục: tệp SVG + PNG nền trong suốt ≥ 3000 điểm ảnh cạnh dài, vùng an toàn, cỡ nhỏ nhất (mm và điểm ảnh), tin_cay (tep_goc | tu_anh)
yeu_to: [ { ten, vai_tro (hoạ tiết góc | nền lặp | điểm nhấn | khung), tep_svg, tep_png, mau_duoc_phep, dao_mau_duoc } ]
nen: [ { ten, tep, sang|toi, duoc_dung_cho } ]
phong: [ { vai_tro (tieu_de | than_bai | so), ho, tep_ttf_otf, do_dam, giay_phep, phong_du_phong, thay_the (có/không) } ]
mau: { ma_hex, ten, vai_tro, ty_le_toi_da, cmyk_quy_doi } + cap_chu_nen_dat_tuong_phan + do_chuyen_mau
luat: trần tỷ lệ tối, chữ có dấu cách điệu, điều cấm
bo_cuc_mau: { a4_doc, a4_ngang, a3_ngang_bieu_do, vuong_1080, doc_1080x1350, anh_bia_1640x624, so_tay_trang } — mỗi loại: tệp mẫu + vị trí logo, lề, lưới, chỗ đặt hoạ tiết
khong_dung: thứ trong ảnh Key Visual gốc KHÔNG được cắt ra dùng (dãy số cự ly, ngày, logo nhà tài trợ cũ)
kiem_tep_tai_ve: danh sách tệp + kích thước + mã băm
```
Kèm `kv_nap.py` (hàm nạp chung: đọc kê khai, kiểm tệp có thật trên máy và không phải lối tắt đám mây, trả đường dẫn + biến CSS + đăng ký phông). Lớp khác chỉ gọi hàm này, không tự viết hàm tìm logo.

## 3. Cấu trúc thư mục chuẩn
`RJ Design/2. RJ Design (update)/<Tên giải>/<Năm>/KV/<Tên bản> - CHUAN/`
- `kv_manifest.json`, `kv_nap.py`
- `00_DOC_TRUOC_NhanDien_<MaGiai><Nam>_ChinhThuc_v<n>.pdf` — 3 trang: (1) logo + icon + cách kết hợp, màu logo theo nền sáng/tối; (2) bảng màu + luật tỷ lệ; (3) phông + sơ đồ thư mục.
- `00_Font/` — phông THẬT (không phải lối tắt), chép thêm vào `07_QuyChuan/Font/`. `00_Nguon/` — tệp gốc AI, PSD, ảnh Key Visual nguyên bản.
- `01`–`04` — yếu tố, icon, hoạ tiết, nền, RỜI TỪNG MÓN, nền trong suốt, SVG + PNG. Nền tối chỉ là ngoại lệ, tên tệp có `_Toi_NgoaiLe_`, quy chuẩn ghi rõ khi nào được dùng.
- `05_Logo_CumLogo/` — logo giải, icon, cụm logo bản nền sáng và nền tối, đuôi `_ChinhThuc_v<n>`.
- `06_BoCucMau/` — bố cục mẫu đủ loại trong `bo_cuc_mau`, có cả mẫu A3 ngang biểu đồ cung đường và mẫu tài liệu giao việc A4 cho lớp vận hành.
- `07_QuyChuan/` — quy chuẩn bằng văn bản (.md + .pdf), `BangMau/` (biến CSS, tệp Illustrator RGB và CMYK, json), bảng kiểm thử chữ có dấu cách điệu.
- `<MaGiai><Nam>_BoNhanDien_ChinhThuc_v<n>.zip` — CHỈ bản chính thức, có cả phông.
- Ghi sổ đăng ký `2. RJ Design (update)/00_SoDangKy_KV_ChuanTheoGiai_v*.md`: giải, năm, thư mục, trạng thái (chính thức / bóc tách / thiếu), ngày.

## 4. Chế độ A — dựng mới
1. Đọc ý tưởng Giám đốc đưa (phác thảo, ảnh tham khảo). Chốt câu chuyện: biểu tượng chính, biểu tượng phụ, tinh thần màu.
2. Dựng bản xem (artifact có tab Key Visual và tab Bố cục). Giám đốc sửa bằng bình luận trên artifact: xử lý TỪNG bình luận, mỗi quyết định ghi ngay vào nháp quy chuẩn.
3. Quyết định bị Giám đốc bỏ (ví dụ "bỏ nón ở chỗ bo tròn") phải XOÁ khỏi mọi tệp và quy chuẩn.
4. Phông có dấu cách điệu: ưu tiên phông do người thiết kế sửa sẵn. CẤM chồng dấu bằng mã (SVG đặt lên chữ). Nhận phông mới: so kích thước tệp và mã băm, làm bảng kiểm thử mọi chữ có dấu, phóng to soi; sai ý Giám đốc thì DỪNG, không phủ ra các lớp.
5. Bảng màu: lấy từ người thiết kế, đo lại trên ảnh gốc. Mỗi mã: tên, vai trò, tỷ lệ tối đa, mã CMYK quy đổi (ghi "nhà in phải in thử"), cặp chữ/nền đạt độ tương phản. Ghi rõ mã cũ bị cấm.
6. Cụm logo: bản nền sáng và nền tối cùng tỷ lệ (chênh dưới 10%), vùng an toàn, cỡ nhỏ nhất, logo đơn vị tổ chức LUÔN nằm dưới dòng "Organized by".
7. Tách RỜI từng yếu tố và hoạ tiết từ tệp gốc (không cắt từ ảnh phẳng); dựng bố cục mẫu đủ loại trong `bo_cuc_mau`.
8. Viết quy chuẩn bằng SỐ ĐO (mục "0. Đọc trước" ở đầu, danh sách kiểm trước khi giao ở cuối). Lỗi phông phát hiện được: làm ảnh minh hoạ, ghi mục "Lỗi phông báo người thiết kế".
9. Viết `kv_manifest.json` + `kv_nap.py`, chạy phép thử mục 7.
10. Chốt bản chính thức: chuyển MỌI bản trung gian vào `Old KV <MaGiai><Nam>`. Gói giao toàn thể nhân viên chỉ có bản cuối (Giám đốc: "đừng đưa những cái cũ vào"). Báo DESIGN-ORCHES đường dẫn mới, đường dẫn cũ đã hỏng, để phủ xuống các lớp.

## 5. Chế độ B — bóc tách Key Visual có sẵn
1. **Tìm tệp gốc trước, ảnh sau**: quét thư mục thiết kế của giải–năm tìm AI, PSD, PDF, SVG, EPS, tệp logo, thư mục phông; hỏi người thiết kế nếu cần. Tệp Google Drive chỉ có trên mây hoặc là lối tắt → tải về và ghi `kiem_tep_tai_ve`; không tải được thì báo Giám đốc bật "Available offline" cho thư mục đó, KHÔNG âm thầm dùng bản thay thế.
2. **Logo**: có tệp gốc thì dùng; chỉ có ảnh → tách nền, chuyển nét sang SVG, dựng bản nền sáng và nền tối, ghi `tin_cay: tu_anh`, xin Giám đốc xác nhận. CẤM dùng ảnh Key Visual thu nhỏ thay logo; cấm lấy logo năm khác thay vào.
3. **Hoạ tiết và yếu tố**: tách từng món, nền trong suốt, làm sạch mép; hoạ tiết hình học thì VẼ LẠI bằng SVG theo mẫu (đẹp hơn cắt ảnh). Không cắt mảng ảnh dính chữ, số, logo khác.
4. **Màu**: đo bằng phân cụm màu trên vùng sạch (bỏ ảnh chụp, bỏ bóng), ra 4–7 mã, đặt vai trò, kiểm tương phản; so với tệp gốc nếu có.
5. **Phông**: nhận dạng từ tệp gốc hoặc bằng mắt (ghi tên ứng viên), tải bản có giấy phép; phông trả phí chưa có thì dùng phông gần nhất có hỗ trợ tiếng Việt, đánh dấu `thay_the`.
6. **`khong_dung`**: liệt kê thứ trong ảnh gốc không được tái dùng.
7. Dựng tối thiểu bố cục mẫu A3 ngang biểu đồ và A4 tài liệu, viết kê khai `trang_thai: boc_tach`, ghi sổ đăng ký, chạy phép thử mục 7.

## 6. Luật tỷ lệ màu "nhạt"
Quy chuẩn phải có trần diện tích màu tối đo được bằng điểm ảnh (ví dụ UTCB 2026: nâu đất ≤ 15%, mộc ≤ 8%, tổng phần tối ≤ 18%) và cách đo.

## 7. Phép thử trước khi ghi sổ (bắt buộc, cả hai chế độ)
Giao một agent MỚI, chỉ đưa đường dẫn thư mục chuẩn, yêu cầu dựng 3 trang: biểu đồ cung đường A3 ngang (dữ liệu giả), bìa tài liệu giao việc A4, bài đăng vuông. Đạt khi: không phải cắt ảnh hay rút màu, logo là tệp rời đúng nền, phông đúng (kiểm bằng `document.fonts.check` hoặc pdffonts), hoạ tiết sắc nét khi phóng 200%, tỷ lệ tối trong trần. Giám đốc xem 3 trang này trước khi đổi trạng thái sang "chính thức".

## 8. Agent soát lỗi độc lập của lớp
Gọi sau mỗi mốc; sửa xong GỌI LƯỢT HAI.
- **Soát chữ có dấu cách điệu**: mở bảng kiểm thử, phóng to từng chữ, báo chữ thiếu dấu, lệch, chồng đôi, sai góc.
- **Kiểm màu**: mọi mã trong tệp chỉ thuộc bảng màu, không còn mã cấm, đo tỷ lệ phần tối từng bố cục.
- **Soát bộ linh kiện**: mọi đường dẫn trong `kv_manifest.json` tồn tại, đúng kích thước, nền trong suốt, không phải lối tắt đám mây; phông mở được; không linh kiện nào là mảng ảnh Key Visual cắt thô.
- **Soát gói bàn giao**: đủ thư mục mục 3, không còn tệp trung gian, phông có trong gói, cụm logo hai nền cùng tỷ lệ, tệp đọc trước đúng.
Mẫu lệnh: "Bạn là người soát lỗi độc lập, CHỈ ĐỌC, không sửa tệp. Tiếng Việt, không viết tắt. Nguồn chuẩn: <quy chuẩn + kê khai + bảng màu>. Tệp cần soát: <đường dẫn>. Kiểm: <danh sách đánh số>. Mỗi lỗi: tệp, vị trí, bằng chứng (số đo), đề xuất. Kết luận một dòng: ĐẠT hoặc CHƯA ĐẠT."

## 9. Phục vụ lớp khác
- Lớp khác (kể cả Course, Logistic, Race Director) lấy nhận diện CHỈ qua sổ đăng ký + `kv_nap.py`. Thiếu linh kiện → gửi yêu cầu về lớp này, không tự vá.
- Bài thử mượn nhận diện giải khác chỉ khi Giám đốc ra lệnh thử; sản phẩm thật không mượn.

## 10. Ví dụ
- **Ultra Trail Cao Bằng 2026** (chính thức, dựng mới): `Ultra Trail Cao Bằng/2026/KV/Ver3 NonLa 20261105 - CHUAN`. Biểu tượng chính nón lá (icon đội nón nghiêng 26°), phụ thác Bản Giốc (hoạ tiết thác, có bản đảo màu). Chữ hoa Â Ê Ô và dạng có thanh: dấu mũ thành nón nghiêng, chạm đỉnh chữ, dấu thanh trên nón — có sẵn trong `Phong_UTCB_2026_ChinhThuc_v1.ttf`. Nền tối thì nón sáng như màu logo. Bảng màu người thiết kế Việt: #613D24, #FFF4EC, #DFC7AE, #FFFFFF, #6A5245, #B0967F; cấm #4D311C. Bỏ cầu vồng, bỏ nón ở chỗ bo tròn. Còn thiếu theo bản skill này: `kv_manifest.json`, `kv_nap.py`, bố cục mẫu A3 biểu đồ và A4 giao việc.
- **Cúc Phương Jungle Paths 2024** (chưa có bộ): chỉ có ảnh `KV CPJP2024 copy-01…08.jpg`, logo là lối tắt chưa tải, phông Barlow và SVN-Gotham chưa có trên máy. Phải chạy chế độ B trước khi lớp nào dùng lại.

## Thay đổi bản này
- 08/11/2026 (tối): thêm chế độ B bóc tách, tệp kê khai `kv_manifest.json` + hàm nạp `kv_nap.py`, bố cục mẫu cho lớp vận hành, phép thử bằng agent mới, luật tệp trên mây — sau bài thử biểu đồ cung đường của COURSE-ORCHES.
- 08/11/2026: bản đầu, đúc kết từ task Key Visual Ultra Trail Cao Bằng 2026 (05–06/11).