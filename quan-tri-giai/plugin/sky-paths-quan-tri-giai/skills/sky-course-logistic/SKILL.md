---
name: "sky-course-logistic"
description: "Lớp Hậu cần đường đua Race Jungle (task \"[skill] RJ S - Layer: Course Logistic\") — sổ tay, bảng, sơ đồ, thẻ xe, biển kho theo Key Visual chuẩn của đúng giải. Bản khung, phạm vi chờ Giám đốc mô tả."
---

# sky-course-logistic · bản 0.2 (06/11/2026) — BẢN KHUNG

Phạm vi nghiệp vụ của skill này (việc nào trong 16 việc của lớp Đường đua) **chưa được Giám đốc mô tả** — Giám đốc dặn "để đó đã" ngày 05/11/2026. Bản này chỉ có phần trình bày theo nhận diện của giải. Không tự thêm nội dung, số liệu, quy trình hậu cần khi chưa có mô tả; nội dung chỉ lấy từ điều Giám đốc đã chốt.

Liên hệ trên mọi sản phẩm: chỉ một đầu mối "Mr Đặng Đức — Giám đốc". Không viết tắt (buộc dùng thì chú thích lần đầu). Không ghi giải thích nội bộ trên sản phẩm phát cho vận động viên và lực lượng làm việc.

## Thư mục làm việc

`Documents/Claude/Projects/Race Jungle/RJ Product/00 He Thong Van Hanh (RD)/rj-course-logistic/`
- `nhan_dien/nhan_dien.py` — khối nhận diện nạp lúc chạy (xem dưới).
- `references/NhanDien_<MãGiải><Năm>_v*.md` — tóm tắt nhận diện của từng giải cho loại sản phẩm của skill; `…_v*.vaitro.json` — vai trò màu gọi tên biến; `KetQuaCham_NhanDien_<MãGiải><Năm>_v*.md` — kết quả chấm mẫu thực hành.
- `mau/dung_mau.py` — dựng 3 mẫu thực hành; `xuat/` — bản xuất có ngày và phiên bản cuối tên.
- Bản cũ chuyển vào `Old rj-course-logistic/`, không lưu đè.

## Nhận diện theo giải (bắt buộc trước mọi trình bày)

1. **Đầu vào:** tên giải + năm.
2. **Tra sổ đăng ký — chỗ tra duy nhất:** `Shared drives/Race Jungle/RJ Marketing/Ads, Content & Media/Design/RJ Design/2. RJ Design (update)/00_SoDangKy_KV_ChuanTheoGiai_v*.md`, lấy bản số lớn nhất. Không tự sửa sổ; thiếu gì báo Orchestrator.
3. **Mở thư mục chuẩn:** `<Tên giải>/<Năm>/KV/<thư mục có đuôi " - CHUAN">`. Đọc `00_DOC_TRUOC_*.pdf` và `07_QuyChuan/` (quy chuẩn, `BangMau/`, `Font/`), xem `00_Font/`, `05_Logo_CumLogo/`, các yếu tố `01`–`04`, bố cục mẫu `06_BoCucMau_PDF/`. Chỉ dùng tệp có `_ChinhThuc_`; KHÔNG dùng thư mục, tệp `Old*`.
4. **Nạp khối nhận diện** — `nhan_dien/nhan_dien.py`:
   ```python
   from nhan_dien import nap_nhan_dien
   nd = nap_nhan_dien("<Tên giải>", <năm>)   # gốc thư mục: tham số goc= hoặc biến môi trường RJ_DESIGN_GOC
   nd.trang_thai            # "CHINH_THUC" hoặc "CHUA_CO_BO_CHUAN"
   nd.dau_trang()           # <style>: khai phông + biến màu --kv-* đọc từ tệp màu chính thức + biến vai trò --nd-*
   nd.logo("cum", "sang")   # tệp gốc; loại: cum, giai, icon, coolmate, skypaths; nền: sang, toi
   nd.yeu_to("non_la")      # non_la, non_la_cum_ba, thac_nhat_lam_nen, thac_dao_nguoc, nui_nhat, hoa_tiet, con_dau, dai_bang, phan_cach_net_dut
   nd.bieu_tuong("XeDuaDon")
   ```
   Tệp Illustrator bảng màu (`07_QuyChuan/BangMau/*.ase`) dùng khi dựng bằng Illustrator, nạp làm màu toàn cục.
5. **Không chép cứng** mã màu, tên phông, đường dẫn logo của bất kỳ giải nào vào skill hay vào trang: trang chỉ gọi `var(--nd-...)` và đường dẫn khối trả về.
6. **Đọc trước khi trình bày:** `references/NhanDien_<MãGiải><Năm>_v*.md` bản số lớn nhất của đúng giải. Chưa có tệp này mà giải đã có bộ chuẩn: làm "Học Key Visual giải mới" (cuối tệp) trước.

## Áp nhận diện cho sản phẩm của skill này

Màu gọi bằng TÊN VAI TRÒ trong quy chuẩn của giải, không gọi bằng mã. Tệp `…vaitro.json` của giải ánh xạ vai trò → tên biến màu.

| Loại sản phẩm | Vai trò màu | Cụm logo | Phông | Yếu tố được dùng |
|---|---|---|---|---|
| Sổ tay (A4 dọc) | Nền mặc định của quy chuẩn; chữ chính; chữ phụ; thẻ nội dung (nền thẻ, viền thẻ); số thứ tự trên mảng phụ | Tệp cụm dựng sẵn nền sáng, góc trên trái, đủ vùng an toàn và cỡ nhỏ nhất của quy chuẩn | Tiêu đề: phông tiêu đề của giải (chữ in hoa); thân: phông thân | Yếu tố số một của giải (bắt buộc); chân trang; hoạ tiết mờ |
| Bảng | Đầu bảng = màu khối nhấn, chữ màu đọc được trên khối nhấn; hàng xen kẽ nền mặc định; đường kẻ = màu nét kẻ; ô đánh dấu = mảng phụ | Như sổ tay | Tiêu đề: phông tiêu đề; đầu cột, ô, số liệu: phông thân (chữ thường nếu dưới cỡ tối thiểu của tiêu đề) | Yếu tố số một nhỏ ở góc; bỏ ảnh lớn khi bảng dày số |
| Sơ đồ luồng, điều xe | Tuyến chính = màu chữ chính; tuyến phụ, đường xe = chữ phụ, nét đứt; nút = thẻ nội dung | Như sổ tay | Như bảng | Biểu tượng chính thức của giải |
| Bản đồ | Nền nhạt; tuyến = màu chữ chính; đường xe = chữ phụ nét đứt; điểm = biểu tượng chính thức | Góc trên trái hoặc dải đầu | Nhãn điểm: phông thân | Biểu tượng chính thức; không vẽ biểu tượng mới khi bộ đã có |
| Biểu đồ | Chuỗi chính = chữ chính; chuỗi phụ = chữ phụ; vùng tô = mảng phụ; lưới = nét kẻ | Theo trang chứa biểu đồ | Số liệu: phông thân | — |
| Biển, thẻ in (thẻ xe, biển kho) | Nền mặc định; tiêu đề chữ chính cỡ lớn; đường điền = nét kẻ | Tệp cụm dựng sẵn nền sáng, góc trên trái | Tiêu đề lớn: phông tiêu đề | Yếu tố số một; yếu tố phong cảnh của giải làm nền nhạt khi bố cục cho phép, không chạy ra sau cụm logo |
| Biểu mẫu, phiếu, phụ lục hợp đồng | Nền trắng hoặc nền mặc định; chữ chính; nét kẻ | Đầu trang | Phông thân; tiêu đề phông tiêu đề | Tối thiểu: một yếu tố số một nhỏ |

Mức cảnh báo: dùng đúng màu cảnh báo nếu quy chuẩn của giải có. Nếu không có: thông thường = thẻ nội dung · lưu ý = mảng phụ · khẩn = khối nhấn kèm biểu tượng nguy hiểm chính thức; phân biệt bằng chữ và biểu tượng, không thêm màu ngoài bảng.

Luật "nhạt", tỷ lệ diện tích từng màu, độ đậm hoạ tiết (sau nội dung và vùng trống), bóng đổ: theo quy chuẩn của giải; ghi số cụ thể trong tệp `NhanDien_*` của giải, không ghi ở đây.

## Kiểm trước khi giao

1. Chạy danh sách kiểm trong quy chuẩn của giải (và mục kiểm của tệp `NhanDien_*`): đạt / không đạt từng dòng, từng sản phẩm.
2. Kiểm phông đã nạp thật (`document.fonts.check` với tên phông tiêu đề) trước khi xuất.
3. Soi phóng to 200 % mọi chữ có mũ của phông tiêu đề, so với bảng kiểm thử chữ có mũ trong `07_QuyChuan/`; soi phóng to cụm logo (không méo, đúng bản nền, đúng thứ tự).
4. Đo tỷ lệ diện tích màu tối bằng máy, so giới hạn của quy chuẩn.
5. Một agent soát lỗi độc lập chấm lại; chưa đạt thì sửa và cho agent chấm lại tới khi đạt. Lưu kết quả chấm vào `references/`.
6. Tên tệp xuất có ngày và phiên bản ở cuối; bản cũ vào `Old rj-course-logistic/`. Bản màn hình và bản nhà in kiểm thêm cỡ logo tối thiểu theo phương tiện và chuyển chữ thành nét cho nhà in.

## Giải chưa có bộ chuẩn

Khối nhận diện trả `CHUA_CO_BO_CHUAN` khi sổ đăng ký chưa có thư mục " - CHUAN" cho giải/năm đó:
- KHÔNG mượn nhận diện của giải khác.
- Dùng logo và Key Visual của chính giải đó, năm gần nhất (hoặc chỗ "Tham khảo" sổ đăng ký ghi).
- Ghi rõ "chưa có bộ nhận diện chính thức" trên bản nháp, báo Giám đốc (qua Orchestrator).
- Khi giải đó có bộ chuẩn: làm "Học Key Visual giải mới".

## Các điều CẤM

- Vẽ lại logo bằng chữ gõ; kéo méo, xoay logo; đổi thứ tự trong cụm logo.
- Vẽ phỏng yếu tố Key Visual (nón, thác, núi, biểu tượng…) thay cho tệp gốc.
- Chồng dấu mũ hoặc nón bằng mã khi phông đã có sẵn; viết chữ in hoa có mũ bằng phông thân (sẽ hiện dấu mũ thường).
- Dùng tệp, thư mục `Old*` hoặc tệp không có `_ChinhThuc_`.
- Chép cứng mã màu, tên phông, đường dẫn logo của một giải vào skill.
- Tự sửa sổ đăng ký hoặc bộ chuẩn; tự gửi sản phẩm ra ngoài.
- Lỗi phông đã biết của một giải: không sửa tệp phông; làm theo hướng dẫn trong quy chuẩn của giải (nếu có) và ghi chỗ gặp vào tệp `NhanDien_*`.

## Học Key Visual giải mới

1. Đọc hết tệp đọc trước và quy chuẩn chính thức; xem hết logo, yếu tố, nền, bố cục mẫu.
2. Viết `references/NhanDien_<MãGiải><Năm>_v1.md` cho loại sản phẩm của skill — trích đúng quy chuẩn, lựa chọn của skill ghi "Cách áp dụng" — và `…_v1.vaitro.json`.
3. Dựng 3 mẫu tiêu biểu bằng `mau/dung_mau.py`, xuất ảnh và PDF.
4. Tự chấm theo danh sách kiểm, rồi agent soát lỗi độc lập chấm lại; sửa tới khi đạt; lưu kết quả chấm.

## Thay đổi bản này

**0.2 · 06/11/2026**
- Thêm mục "Áp nhận diện cho sản phẩm của skill này" (bảng theo loại sản phẩm, gọi màu bằng tên vai trò), "Kiểm trước khi giao", "Giải chưa có bộ chuẩn", "Các điều CẤM", "Học Key Visual giải mới".
- Bỏ khỏi tệp này mọi chi tiết riêng của một giải; chi tiết Ultra Trail Cao Bằng 2026 nằm ở `references/NhanDien_UTCB2026_v1.md`.
- Tệp tóm tắt nhận diện và tệp vai trò có phiên bản cuối tên; khối nhận diện lấy bản số lớn nhất.

**0.1 · 06/11/2026**
- Tạo khung skill; khối nhận diện; tệp nhận diện Ultra Trail Cao Bằng 2026; 3 mẫu thực hành và kết quả chấm. Chưa có sản phẩm nghiệp vụ (phạm vi chưa mô tả).