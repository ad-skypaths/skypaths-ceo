---
name: "sky-timing-thiet-bi-tram"
description: "Khối Tính giờ lập bảng số lượng thiết bị tính giờ theo trạm (thảm đọc, ăng-ten + bộ giải mã, máy quẹt tay), chi phí và bảng bộ bib-kit để gửi đơn vị tính giờ."
---

# Bảng số lượng thiết bị tính giờ theo trạm (bản 1, 10/11/2026)

Race Director (anh Đức) chốt ngày 10/11/2026 với Ultra Trail Cao Bằng 2026. Mẫu chuẩn: `RJ Product/11-2026-UTCB/11 UTCB/UTCB 2026/Ho so day du 20261108/4 Timing/2 Points/UTCB2026 - Thiet bi tinh gio va bo bib-kit - Timing 2-Points_20261110_v8.pdf` (một tệp gộp: thiết bị + bộ bib-kit + toàn bộ tệp đề xuất bộ bib ghép sau bằng pdfunite; dưới bảng bộ bib-kit có dòng Ghi chú cho bên sản xuất, ví dụ "Các bản thiết kế bib lưng, thẻ gửi đồ sẽ được gửi riêng file .ai" — cấu hình `bib_kit.ghi_chu`; tiêu đề "THIẾT BỊ TÍNH GIỜ VÀ BỘ BIB-KIT", chạy với `--tieu-de`). Chương trình: `RJ Product/00 He Thong Van Hanh (RD)/rj-timing-points/scripts/so_luong_thiet_bi_tram.py`; cấu hình trạm: `4 Timing/_Tep lam viec/<Mã><Năm>_cau_hinh_thiet_bi_tram_<ngày>_v<n>.json`.

## Mục tiêu
- Chống gian lận, chống đi tắt (trạm nhánh, điểm gộp cuối trước đích).
- Kết quả trực tiếp.
- Tài liệu này CHỈ để biết số lượng gửi đơn vị tính giờ và in bộ bib-kit.

## Đầu ra — 1 tệp PDF, A4 dọc
1. **Theo trạm** (trang 1, co kéo cho vừa 1 trang), đúng 4 cột:
   - Trạm – thiết bị (tên trạm, ghi rõ trạm dùng gì);
   - Cự ly qua – km (mỗi cự ly: km thứ mấy; hai lượt thì "km … → km …");
   - Thời gian hoạt động (từ 90 phút trước người đầu tiên đến 60 phút sau người cuối hoặc COT muộn nhất, làm tròn ra giờ chẵn);
   - COT công bố.
2. **Tổng và chi phí:** thiết bị · số lượng · số điểm · đơn giá (đã trừ chiết khấu) · thành tiền; dòng cộng, thuế giá trị gia tăng, tổng gồm thuế. Chi phí chỉ ghi ở bảng tổng.
3. **Bộ bib-kit** (ghép sau): hạng mục · khổ · số lượng · chip — số lấy nguyên từ mục "Hạng mục in" của tệp đề xuất bộ bib mới nhất (skill sky-timing-bib-chip), không tính lại. Khi dải số đổi (ví dụ SWEEP tính ngoài 1.686 ngày 10/11/2026: bib ngực 1.698, bib lưng 1.880, PACER 89, thẻ gửi đồ 2.722, kim băng 17.606) thì dựng lại đề xuất bộ bib trước rồi mới dựng tệp này.
- Đầu trang: cụm logo, "Kính gửi: <đơn vị tính giờ>", ngày. Chân trang: "Mr Đặng Đức — Race Director · <số>".
- COT (cut-off time) = giờ cắt; ghi là "COT", giải nghĩa một lần ở dòng mô tả bảng.

## KHÔNG đưa vào (Race Director đã gạch)
- Số lượng người, vai trò người.
- Cách lắp đặt, kiểm trước giờ chạy, quy trình vận hành (đơn vị tính giờ tự hiểu; tài liệu hướng dẫn trưởng trạm làm riêng sau).
- Thiết bị dự phòng (kể cả "nguồn dự phòng" trong quy cách).
- Đèn chiếu sáng, sạc, rào, máy chụp, phiếu ghi tay.
- Máy quét mã QR: tách tệp riêng (`--loai qr`, để ở mục 3 Live).
- Chữ "khổ lớn" — chỉ ghi "Thảm đọc".
- Không tự thêm bảng, tệp hay hạng mục ngoài yêu cầu — lãng phí.

## Luật chọn thiết bị (UTCB 2026, Race Director chốt)
- Thảm đọc: cổng xuất phát, cổng đích, và điểm xuất phát riêng của cự ly khác nơi (42KM Trùng Khánh).
- Ăng-ten + bộ giải mã: CP1, CP2.1, CP4, CP5, CP6, CP7, CP8, CP9.
- Máy quẹt tay: CP1.1, CP2, CP2.2, CP3, M1, M3, M5.
- M2, M4, M6, M7: không đặt thiết bị đọc chip (chỉ quét mã QR ở tệp riêng).
- Giá (báo giá Running Connect 05/11/2026, chiết khấu 40%): điểm thảm 12.000.000 → 7.200.000 mỗi điểm (xuất phát và đích chung tính 1 điểm); máy cầm tay 6.000.000 → 3.600.000 mỗi điểm; **ăng-ten + bộ giải mã giá bằng máy quẹt tay**. Thuế giá trị gia tăng 8%.
- Giải khác: đọc danh mục điểm đọc và báo giá của giải đó; hỏi Race Director trạm nào dùng thiết bị nào trước khi dựng.

## Quy trình
1. Đọc danh mục điểm đọc mới nhất (`4 Timing/2 Points/<Mã><Năm>_danh_muc_diem_doc_<ngày>_v<n>.json`: km, người đầu, người cuối, COT theo cự ly và lượt).
2. Sửa cấu hình trạm (thiết bị từng trạm, giá, bộ bib-kit) — mỗi lần sửa ra bản mới, bản cũ vào `Old cau hinh thiet bi tram/`.
3. Chạy: `python3 so_luong_thiet_bi_tram.py --loai thiet-bi --bo-dau-vao <Bộ đầu vào> --danh-muc <JSON> --cau-hinh-tram <JSON> --don-vi "<đơn vị>" --ra <PDF> --ngay YYYYMMDD --lien-he "Mr Đặng Đức — Race Director · <số>"` (biến môi trường `RJ_DESIGN_BAN_CHEP` để nạp nhận diện).
4. Xem trang: bảng theo trạm vừa trang 1; không chữ "dự phòng", "khổ lớn", "đèn".
5. Bảng có số tiền: soát độc lập trước khi Race Director gửi. Không tự gửi ra ngoài.
6. Ra bản mới `_v<n+1>`, bản cũ vào `4 Timing/Old Timing/`; báo ngắn kèm đường dẫn.

## Bẫy đã gặp (10/11/2026)
- Tự thêm số người, cách lắp đặt, dự phòng, đèn — Race Director phải gạch từng thứ. Làm đúng yêu cầu, không hơn.
- Km xếp theo giờ làm lẫn xuất phát với đích — xếp theo cự ly (160KM → 5KM), mỗi cự ly một mục.
- Khối nội dung đặt "không cắt trang" làm trang 1 gần trống — bảng dài để tự ngắt, chữ nhỏ lại cho vừa trang.