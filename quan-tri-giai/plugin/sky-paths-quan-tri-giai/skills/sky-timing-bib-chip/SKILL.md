---
name: "sky-timing-bib-chip"
description: "Khối Tính giờ làm trọn bộ bib-kit giải chạy Race Jungle / Sky Paths: dải số, số đẹp, bib tên, tự thiết kế mọi bib từ tệp .ai gốc, tệp đề xuất gửi đơn vị tính giờ và tệp in."
---

# Bộ bib-kit do khối Tính giờ làm từ đầu đến in (bản 24, 10/11/2026)

Race Director (anh Đức) chốt 10/11/2026 11:13: **từ nay bộ bib-kit giao khối Tính giờ làm và in ấn đúng như Ultra Trail Cao Bằng 2026 ngày 10/11/2026.** Khối Tính giờ tự dựng thiết kế mọi loại bib từ tệp .ai gốc của giải, không chờ khối Thiết kế. Mẫu chuẩn: `UTCB2026 - De xuat bo bib_20261110_v9.11.pdf` và `UTCB2026 - Bib - File thiet ke_20261110_v10.ai` trong `RJ Product/11-2026-UTCB/11 UTCB/UTCB 2026/Ho so day du 20261108/4 Timing/1 Bib Chip/`. Chương trình và bản đầy đủ của skill: `RJ Product/00 He Thong Van Hanh (RD)/rj-timing-bib-chip/` (thư mục `scripts/`).

Chú giải: bib = số đeo; chip = chip tính giờ dán mặt sau bib; SWEEP = người quét cuối; PACER = người dẫn tốc độ; KV = bộ nhận diện chính thức của giải (Key Visual); A5 = 210 × 148 mm; A6 = 105 × 148 mm.

## 1. Đầu ra — đúng 2 tệp trong `4 Timing/1 Bib Chip/`
1. `<Mã><Năm> - De xuat bo bib_<ngày>_v<n>.pdf` — gửi đơn vị tính giờ (UTCB 2026: Running Connect).
2. `<Mã><Năm> - Bib - File thiet ke_<ngày>_v<n>.ai` — mỗi trang một bảng vẽ đúng khổ thật, 300 điểm ảnh mỗi inch.
- Mọi tệp khác vào `Tep phu tro bib <ngày>/` (ảnh mẫu ở `Anh mau de xuat/`, dữ liệu và tệp in ở `Goi gui don vi in bib/`).
- Không ghi đè. Bản cũ vào `Old De xuat bo bib/`, `Old File thiet ke bib/`, `Old Anh mau de xuat/`, `Old Goi gui don vi in bib/`.
- Đánh số bản tiếp theo khi Race Director yêu cầu (9.1, 9.2…). Khi anh nói "vẫn là bản đó" thì giữ số bản, bản trước đổi đuôi `_truoc_<việc>` rồi chuyển vào Old.

## 2. Cấu trúc tệp đề xuất (7 mục, chỉ danh sách và bảng)
1. **Thiết kế bib:** thiết kế · khổ · mẫu.
2. **Dải số cần in:** cự ly · dải số · số lượng · SWEEP · thẻ gửi đồ mỗi số · số lượng thẻ · PACER · kim băng / bộ; dòng tổng.
3. **Số đẹp (có chip):** số theo từng đầu số, bảng bộ kit số đẹp theo cự ly; dòng "Khi chạy số, tách bỏ mọi số đẹp trùng dải đã in".
4. **Tên (không chip):** chia hai khối Nam và Nữ, 9 tên mỗi hàng.
5. **Hạng mục in:** khổ · số lượng · chip; dòng Kim băng. Không cột lỗ đục, không vật liệu.
6. **Đóng gói:** mỗi bộ kit theo cự ly (bib ngực · bib lưng · thẻ gửi đồ ĐÍCH + số thẻ trạm · PACER · kim băng / bộ · số bộ), dòng SWEEP, dòng Số đẹp từng cự ly, dòng Bib tên. Ghi ngắn: mỗi bộ móc dính bằng kim băng thành một xấp, mỗi lỗ 1 kim băng; xếp theo thứ tự số.
7. **Mẫu thiết kế:** ảnh từng loại, nhãn ngắn.

**Giọng văn:** người đọc là đơn vị chuyên nghiệp. Không giải thích điều hiển nhiên, không chú thích nội bộ hay kiểu trí tuệ nhân tạo, không "chờ chốt", không tên khối, không phương án A/B, không đường dẫn, không phiên bản dữ liệu. Đầu trang: cụm logo, "Kính gửi: <đơn vị>", ngày. Chân trang: "Mr Đặng Đức — Race Director · <số>" (không bao giờ dùng chữ "Giám đốc"). Điểm chưa chốt dùng mặc định và ghi trong báo cáo gửi Race Director.

**Dàn trang A4:** mỗi mục là một khối không bị cắt ngang trang, tiêu đề đi cùng bảng, dòng mô tả của tiêu đề mục xuống dòng riêng (không để chữ tiêu đề rớt dòng). Nhóm ảnh mẫu cũng không bị cắt qua trang. Mở từng trang xem trước khi giao.

## 3. Luật nghiệp vụ
1. **Không gán số trước**, không danh sách vận động viên — chỉ dải số; số gán tại quầy phát racekit.
2. **Mã QR đặt cạnh số**, mã hoá chính số đó (bib tên: mã hoá chính tên). Áp cho mọi bib: ngực, lưng, SWEEP, PACER, số đẹp, thẻ gửi đồ.
3. **Không trùng số, không trùng tên** — hệ thống tính giờ, ảnh, màn hình đích không nhận diện được hai số hoặc hai tên giống nhau. Kiểm tự động 0 trùng (trong một bộ, các món dùng chung số không tính trùng). Bộ kit mỗi người là duy nhất.
4. **Bộ kit mỗi số thường:** bib ngực A5 có chip, 4 lỗ ở 4 góc · bib lưng A6 đứng, 4 lỗ ở 4 góc, không chip · thẻ gửi đồ 85 × 55 mm in hai mặt, 1 lỗ góc trên trái: mọi cự ly có thẻ ĐÍCH, cự ly dài thêm thẻ trạm theo cấu hình `the_gui_do_theo_cu_ly` · cự ly có PACER thêm bib PACER A5, 4 lỗ.
5. **PACER:** cùng số vận động viên (cùng bộ), chữ PACER thay ô cự ly, **không chip**, số lượng = số bib cự ly đó. Không có dải số riêng.
6. **SWEEP:** nhãn "SWEEP 01, 02…", có chip, **NGOÀI tổng bib vận động viên** (Race Director 10/11/2026 12:07: "1686 KHÔNG BAO GỒM Sweeper"; cấu hình `bib_quet_cuoi_ngoai_tong: true`). UTCB 2026: 1.686 bib vận động viên + 12 SWEEP = 1.698 bib ngực có chip; màu theo cự ly được chia.
7. **Số đẹp:** có chip, ngoài dải số thường (trùng dải thì tách bỏ), mỗi số 1 tấm, khoảng 25–30 số mỗi đầu số; gọi là **BIB SỐ ĐẸP** (không gọi "bản phủ" — Race Director 10/11/2026 12:12): bib thật A5, số riêng, có chip, **bán riêng tại sự kiện**, không phủ lên bib khác; 4 lỗ, 4 kim băng; mỗi số đẹp có bộ kit đầy đủ như số thường của cự ly đó.
8. **Bib tên (bán lẻ):**
   - Thiết kế y hệt một bib cự ly bình thường (dải logo, con dấu, đường dây nóng cả chiều xuôi lẫn chiều ngược, ô Medal / Meal / Finisher kit, nền, hàng nhà tài trợ, 4 lỗ), chỉ khác: **màu chung của KV** thay màu cự ly, **bỏ ô cự ly và bỏ biểu đồ độ cao**, số thay bằng **tên**, ô QR mã hoá **tên**.
   - Khổ A5, người mua phủ lên bib số được phát ngẫu nhiên; chip của bib bên dưới vẫn đọc; **không chip**; 4 kim băng mỗi tấm; **không tính vào tổng bib số**.
   - Danh sách tên: lọc từ danh sách đăng ký của giải những tên nhiều người mang nhất, **chia đều nam và nữ** (UTCB 2026: 27 + 27 = 54), mỗi tên in **một** bib, ai mua trước được trước. Bỏ ô "Tên" nhập nhầm họ hoặc tên đệm (Thị, Văn, Nguyễn, Đặng…).
   - Khối Tính giờ dựng sẵn tệp in đủ từng tên (mỗi tên một trang A5); bên in chỉ việc in, không phải tự thiết kế.
9. **Kim băng:** mỗi lỗ 1 kim băng. Kim băng / bộ = bib ngực (hoặc bib số đẹp) 4 + bib lưng 4 + số thẻ gửi đồ + PACER 4 (nếu có); bib tên 4. Soát tổng theo cự ly = tổng theo hạng mục. UTCB 2026 (bản 9.11): 16.220 số thường + 1.907 bộ số đẹp + 216 bib tên = 18.343.
10. **Đóng gói:** đơn vị tính giờ đóng sẵn từng bộ theo số, móc sẵn kim băng.

## 4. Thiết kế — khối Tính giờ tự dựng từ tệp .ai gốc
- Nguồn: tệp .ai gốc bib của giải (UTCB 2026: `BIB FINISH END.ai`, A5 ngang, 8 bảng vẽ — 7 cự ly + mặt sau; có ảnh 300 điểm ảnh mỗi inch trong `300ppi/`). Tệp .ai là PDF, mở được bằng PyMuPDF.
- Chương trình: `scripts/ve_bo_bib_tu_bang_ve_goc.py` (hàm dựng từng loại), `scripts/dung_bo_bib_UTCB2026.py` (ảnh mẫu và tệp .ai), `scripts/ve_bib_ten_A5.py` (bib tên).
- Cách dựng:
  - **Hàng logo ngang hàng lỗ đục trên** (dời cụm logo lên).
  - **Hàng nhà tài trợ theo thứ tự Race Director chốt** (UTCB 2026: Running Connect · Saigon Bản Giốc · The Lion · Cozy · Market 4P's · Revive · Lecka · Vạn Xuân · H Mosaic · BBetter · Bibpix · Panda Fit).
  - Xoá số mẫu và ô QR trống (vá nền), in số bằng phông số của giải, màu đúng màu số gốc của cự ly; QR trong ô trắng bo góc cạnh số.
  - PACER: thay chữ trong ô cự ly bằng "PACER".
  - Bib lưng A6 đứng: dải màu cự ly + cụm logo ngang hàng lỗ + ô cự ly; QR cạnh số; dòng đường dây nóng; hàng nhà tài trợ ngang hàng lỗ dưới; không biểu đồ.
  - Thẻ gửi đồ 85 × 55 mm: mặt trước dải màu cự ly (cự ly + cụm logo), tên nơi nhận, QR cạnh số; mặt sau ô Họ tên, Số điện thoại, Ghi chú đồ gửi + QR số.
  - Mặt sau dùng **chung một mẫu cho mọi bib** — không làm mặt sau riêng cho SWEEP hay PACER.
  - Bản phủ số đẹp = bib ngực cự ly đó in số đẹp; mặt sau có vùng chip.
- Ảnh mẫu `<Mã><Năm> - Mau NN-k <mô tả>_<ngày>_v<n>.png`, nhóm: 01 bib ngực (7 cự ly + mặt sau) · 02 SWEEP · 03 bib lưng A6 (7 cự ly + PACER) · 04 thẻ gửi đồ (mọi loại + mặt sau) · 05 cặp vận động viên + PACER · 06 bản phủ số đẹp A5 · 07 bib tên A5 (một nam, một nữ) · 08 bộ kit số đẹp mẫu 9999. Mô tả nhóm 06 và 07 phải có chữ "A5".
- Tệp .ai: gom mọi bảng vẽ thành một PDF nhiều trang đúng khổ, lưu đuôi .ai. Số trên bảng vẽ là số mẫu; số thật chạy theo tệp dữ liệu CSV.

## 5. Quy trình
1. Đọc cấu hình tính giờ của giải và danh sách đăng ký mới nhất (`RJ_CRM_Data_MASTER.xlsx`, trang của giải).
2. Dải số, số đẹp, tên: `scripts/bib_chip.py` và dữ liệu bản phủ `..._DuLieuBien_BibPhu_SoDep_Ten_<ngày>_v<n>.csv` (cột Giới cho tên); kiểm 0 trùng.
3. Thiết kế: chạy chương trình dựng bộ bib → ảnh mẫu + tệp .ai; chương trình bib tên → tệp in bib tên. Xem ảnh tổng hợp trước khi dùng.
4. Đề xuất: `scripts/de_xuat_bo_bib.py` (mục 1–6, tự soát kim băng, số bộ, chữ nội bộ) rồi `scripts/muc_mau_thiet_ke.py --so-muc 7` (mục 7).
5. Nạp KV qua biến môi trường `RJ_DESIGN_BAN_CHEP`; nạp lỗi thì dừng.
6. Xem lại từng trang PDF, gửi tệp cho Race Director, chuyển bản cũ vào Old, báo cáo ngắn kèm đường dẫn.

## 6. Luật chung
- Không gửi gì ra ngoài — Race Director gửi.
- Không tự hiện thẻ duyệt skill (chỉ khi Race Director bảo lưu skill).
- Bảng có số qua một lượt soát độc lập trước khi nộp bản chính thức.
- Không viết tắt; tên tệp `<Mã><Năm> - <nội dung>_<YYYYMMDD>_v<n>`; giờ Việt Nam.
- Máy của anh Đức không có quyền xoá: chuyển vào thư mục Old. Đường giao tệp chỉ đi tối đa 7 tầng thư mục — chép ra `~/Documents/Claude/_tam_xem/` trước khi lấy về; gửi nhiều tệp thì nén một tệp rồi giải nén trên máy.

## 6b. Cập nhật chiều 10/11/2026 (Race Director)
- **Tệp thiết kế chuẩn là tệp .ai chất lượng cao của bên thiết kế** (UTCB 2026: tệp zip "BIB + THẺ GỬI ĐỒ_Folder.zip" trong thư mục Downloads → "BIB + THẺ GỬI ĐỒ.ai", 33 bảng vẽ: 11 bib ngực A5 gồm mặt sau, SWEEP, PACER, bib tên; 9 bib lưng A6; 13 thẻ gửi đồ 90 × 54 mm). Có tệp này thì ảnh mẫu mục 7 xuất thẳng từ nó (PyMuPDF, 150 điểm ảnh mỗi inch), KHÔNG dùng bản tự dựng. Chỉ đọc, không sửa tệp zip. Tệp .ai sửa bằng PyMuPDF không mở lại đúng trong Illustrator — chỗ cần đổi trong tệp gốc thì báo bên thiết kế.
- **Lỗ đục đồng nhất mọi bib: 4 lỗ ở 4 góc** (bib lưng không dùng lỗ giữa). Ảnh mẫu bib lưng còn lỗ giữa thì thay khối lỗ trong luồng nội dung của bản chép rồi mới xuất ảnh.
- Mục 7: thẻ gửi đồ xếp mỗi cự ly một hàng.
- Số chuyển sang số đẹp: ghi vào cấu hình `loai_khoi_dai_so` (UTCB 2026: 10KM bỏ 1111, dải 1001–1225); chương trình bỏ số đó khỏi dải thường và ghi "(trừ 1111)" ở bảng dải số.
- Tệp gộp gửi đi: bảng thiết bị + bảng bộ bib-kit + toàn bộ tệp đề xuất này (skill sky-timing-thiet-bi-tram).

## 7. Bẫy đã gặp (10/11/2026)
- Hiểu sai "bản phủ tên" thành dải nhỏ 180 × 48 mm — Race Director chưa từng yêu cầu; bib tên và bib số đẹp luôn khổ A5 như bib thật.
- Đẩy việc thiết kế cho khối Thiết kế làm chậm cả buổi — khối Tính giờ tự dựng từ tệp .ai gốc.
- Bên in không biết "màu chung KV" là gì — phải giao tệp in đã thiết kế sẵn, bên in chỉ in.
- Bỏ mất thành phần của bib gốc khi làm bib tên (con dấu, dòng chữ ngược, ô Medal…) — giữ đủ, chỉ bỏ ô cự ly và biểu đồ.
- Tiêu đề mục dài làm chữ rớt dòng; mục và nhóm ảnh bị cắt qua trang — dùng khối không cắt, tách dòng mô tả.
- Danh sách tên in "lung tung" — phải lọc từ danh sách đăng ký và cân nam nữ.
- Ảnh mẫu cũ có số bản cao hơn lọt vào đề xuất — chuyển ảnh cũ vào Old trước khi ghép.