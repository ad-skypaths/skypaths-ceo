---
name: "sky-design-orches"
description: "Điều phối khối Thiết kế mọi giải (DESIGN-ORCHES): giao việc Leader Design, gom bài, soát, nộp Race Director; kèm chuẩn dựng bản đồ cung đường và biểu đồ độ cao khổ A2."
---

# Điều phối khối Thiết kế và sản xuất (DESIGN-ORCHES)

Chữ viết tắt (chú thích lần đầu): ORCHES = task điều phối một khối; RD = Race Director (giám đốc điều hành giải); KV = Key Visual (bộ hình ảnh chủ đạo); POSM = vật phẩm trưng bày tại điểm sự kiện; GPS = định vị vệ tinh; DNF = không hoàn thành (Did Not Finish); DSQ = truất quyền thi đấu (Disqualified); COT = giờ muộn nhất phải rời trạm (cut-off time); KmE = Kilomet Effort (km quy đổi theo độ leo); CP = trạm kiểm soát (checkpoint); km = ki-lô-mét.

## 1. Phạm vi
**Làm:**
- Giữ thứ tự skill của khối: `sky-design-1-kv` → `sky-design-2-layout` → song song `sky-design-3-posm`, `sky-design-4-an-pham-in`, `sky-design-5-online`, `sky-design-6-sponsor-art`; mỗi giải có `sky-leader-design-giai` điều phối lớp 2–6.
- Mở thiết kế cho một giải: kiểm Bộ đầu vào (mục 03 Nhận diện, 04 Nhà tài trợ), bảo đảm có bộ nhận diện, giao Leader Design.
- Nhận nhu cầu thiết kế từ khối khác (Đường đua, Hậu cần, Phát bộ số đeo, Truyền thông, Lễ…), xếp lớp hoặc tự dựng bằng khuôn của `sky-design-1-kv`.
- Tự dựng bộ **Bản đồ cung đường và biểu đồ độ cao (Course Maps & Profile)** theo mục 6.
- Gom bài, cho agent soát độc lập, nộp RD theo khuôn "[NỘP SKILL]".

**KHÔNG làm:** sửa bộ nhận diện (thuộc `sky-design-1-kv`); chọn nhà tài trợ, quyền lợi; nội dung chữ, lịch đăng truyền thông; mua sắm, thanh toán; lắp dựng hiện trường; hiện thẻ duyệt skill; gửi bất cứ thứ gì ra ngoài (thư, Zalo, Running Connect, nhà in, cơ quan chức năng), sửa nội dung đã đăng công khai.

## 2. Đầu vào
- Bộ đầu vào của giải: 01 Thông tin giải, 03 Nhận diện (`kv_manifest.json`), 04 Nhà tài trợ, 07 Quyết định.
- Sổ đăng ký KV; lệnh và phán quyết mới nhất của RD.
- Với bản đồ cung đường: GPX từng cự ly + bảng số chung `<Mã><Năm>_du_lieu_tram_7_cu_ly_<ngày>_v<n>.json` (km, độ cao, giờ, KmE, điểm iTRA) + cấu hình dịch vụ trạm + bảng đồ bắt buộc mới nhất + dải logo đã chốt trên bib + GPX đường biên giới do RD vẽ (nếu giải sát biên giới).

## 3. Quy trình (N = ngày đua)
1. **N − 90:** kiểm Bộ đầu vào; thiếu nhận diện → giao `sky-design-1-kv`; thiếu nhà tài trợ → báo chủ giải, giao `sky-design-6-sponsor-art`.
2. **N − 75:** phép thử nhận diện đạt → giao Leader Design.
3. **Hằng tuần tới N − 7:** đọc báo cáo Leader Design; gom "Cần chốt" liên giải trình chủ giải.
4. **Khi có thay đổi chung:** ghi một thông báo phủ xuống mọi Leader Design kèm đường dẫn mới.
5. **Nộp skill:** agent viết/sửa từng skill, chạy mẫu cho giải đang làm, agent soát độc lập, lưu `_Nop skill cho RD/Design/`.
6. **N + 14:** gom bài học vào mục 9.

## 4. Luật Giám đốc đã chốt
- Mỗi giải một Leader Design có skill phân việc cho các khối (08/11/2026).
- Đường duyệt: đội → ORCHES → RD → chủ giải bấm lưu; ORCHES không tự hiện thẻ duyệt.
- Bảng có số qua agent soát độc lập trước khi giao.
- Chân trang ấn phẩm: KHÔNG ghi tên, KHÔNG ghi số điện thoại của Đức (13/11/2026).
- Mọi thứ theo KV, trừ màu cự ly lấy đúng màu trên bib đã chốt.
- Song ngữ Việt – Anh cho mọi chữ, trừ tên địa danh và con số.
- Dùng "giờ COT" (giờ muộn nhất rời trạm), không viết "giờ cắt".

## 5. Khối luật chung
1. **Một nguồn số liệu:** chỉ đọc bảng số chung bản số lớn nhất; không tự tính lại; thiếu trường thì báo, không tự thêm nguồn.
2. **Nhận diện:** chỉ dùng tệp `_ChinhThuc_` trong sổ đăng ký KV; không mượn giải khác.
3. **Quyền quyết:** món ăn, quân số, nhà tài trợ, dịch vụ mới, tên trạm, hạng UTMB Index — không tự đặt; ghi "chờ chốt".
4. **Ấn phẩm:** không ghi giải thích nội bộ; "DNF" thay "bỏ cuộc"; không viết tắt (buộc dùng thì chú thích).
5. **Tệp:** `<Mã><Năm>_<nội dung>_<ngày>_v<n>`; không ghi đè; bản cũ chuyển vào "Old <chủ đề>" ngay khi ra bản mới; khi RD bảo quay lại bản cũ thì đưa bản cũ ra, bản bị bỏ vào Old — không xoá.
6. **Không tự gửi ra ngoài.** Xong việc trình duyệt thì đóng tab.

## 6. Chuẩn Bản đồ cung đường và biểu đồ độ cao (Course Maps & Profile) — chốt 16/11/2026, UTCB2026 tuyến 10.1
Mã dựng: `ve_ban_do_<ngày>_v<n>.py` trong `15 Design/0 Leader Design/Tuyen ban <x> <ngày>/_Tep lam viec/`; chạy `python3 ve_ban_do.py <CỰ LY> <thư mục ra>`; ra PNG 200 dpi + PDF.

**Khổ trang:** mọi cự ly cùng khổ A2 đứng (420 × 594 mm) — RD chốt 16/11 05:16 ("A4 bé quá, A2 cho nét"). Khung bản đồ cố định, giống nhau mọi cự ly; vùng địa lý được nới theo chiều thiếu cho vừa khung (160KM sẽ trông nhỏ hơn — RD chấp nhận). PDF đưa về đúng 1190,55 × 1683,78 pt; PNG 300 điểm ảnh mỗi inch ở khổ A2 (khoảng 4960 × 7010 điểm ảnh); nền địa hình vẽ ở độ phân giải tương ứng.

**Đầu trang (một khung nền KEM):**
- Cụm logo căn trái: logo giải + Coolmate (chữ O là biểu tượng giải) + "Organized by" Sky Paths; logo Sky Paths cao bằng logo Coolmate, chữ "Organized by" được nhô cao hơn.
- Ô cự ly cùng hàng logo: viên thuốc nền KEM, viền đứt màu cự ly; dòng 1 "160KM" (số và KM cùng cỡ, to nhất), dòng 2 "238KmE" nhỏ hơn; hai dòng dài bằng nhau.
- Ngay sau ô cự ly: cụm huy hiệu điểm iTRA (kiểu nền đen, vòng tròn màu điểm) trên, hạng UTMB Index (kiểu không khung: thanh màu xéo, chữ xanh than, chữ M xanh than) dưới; hai huy hiệu cùng chiều ngang, tổng cao bằng ô cự ly. Cự ly không có hạng UTMB thì chỉ có iTRA, đặt giữa.
- Khẩu hiệu "HẸN NHAU Ở BẢN GIỐC" một dòng + phụ đề "RACE COURSE & ELEVATION PROFILE" (bản tách khẩu hiệu 2 dòng đã bị RD loại).
- Cụm 3 nón lá chuẩn KV thu nhỏ dồn góc trên phải.
- Hàng ô thông số (4 ô cỡ 214 xếp sát, căn trái): (1) Cự ly · Distance + ▲ leo ▼ xuống (không ghi độ cao lớn nhất); (2) Start | COT hai cột, không mũi tên; (3) đồ bắt buộc chỉ bằng icon, tách hai phần: trái nhãn "DSQ" icon nâu đậm, phải nhãn "+30'" icon nâu nhạt (không DSQ, chỉ cộng giờ thành tích), icon hai bên cùng cỡ; cự ly chỉ có món DSQ thì không có phần phải; (4) Gửi đồ · Drop bags: "n thẻ gửi · bag tags" + mã trạm (CP1 lần 2 ghi "CP1 (2)", đích ghi "F").
- Sau dãy ô: dải logo nhà tài trợ và đối tác GIỐNG HỆT dải trên bib đã chốt (2 hàng × 6 ô nền kem bo góc, giữ đúng tỉ lệ ô): Saigon – Bản Giốc, Revive, Market 4P's, Cozy, Vạn Xuân, Lecka, The Lion, H-Mosaic, BBetter, Running Connect, BibPix, PandaFit. LẤY TỪ TỆP VECTOR của bib (`BIB FINISH END.ai`, mở như PDF, xuất vùng dải logo ở 1200 điểm ảnh mỗi inch rồi cắt từng ô) — KHÔNG cắt từ ảnh xem trước của bib, không dùng logo ảnh nhỏ (RD bắt lỗi "zoom lên vỡ nát"). Vạn Xuân thu nhỏ khoảng một phần ba trong ô.

**Bản đồ:**
- Nền bóng địa hình theo màu KV; ảnh nền thiếu so với khung thì lật đối xứng mép ảnh để lấp, KHÔNG để khoảng trắng.
- Dấu giải tròn rất mờ ở giữa; la bàn kiểu kim nam châm ghi N, S; thước tỉ lệ.
- Đủ mốc km; mốc NẰM NGAY TRÊN đường chạy. Chỉ khi mốc sát ô mã trạm mới dời ra, áp sát cạnh ô mã trạm đó; KHÔNG đẩy mốc ra xa kèm đường kẻ dẫn dài (RD 16/11 05:22).
- Đường biên giới quốc gia: nét LIỀN màu xám mờ, lấy từ GPX biên giới RD vẽ trên gpx.studio; phía nước bạn phủ xám nhạt mờ. KHÔNG dùng dữ liệu biên giới mở (Natural Earth, geoBoundaries) — sai 1–3 km.

**Biểu đồ độ cao:**
- Trục tung từ 200 m; gióng ngang cao độ rất mờ.
- Tên trạm dọc bên phải vạch trạm, giờ COT ngay sau tên.
- Cột icon dịch vụ đứng thẳng bên trái vạch, sát vạch: đồ ăn, đồ uống nóng, nhà vệ sinh, chỗ ngủ, xe đón DNF. Không vẽ nước, y tế, đống lửa (mặc định luôn có).
- Icon túi gửi đồ đứng, dính vòng trạm ở góc trên phải 45°; riêng đích xếp dọc dưới vòng F.
- Thông số đoạn 2 dòng ("+x km" / "▲ ▼") căn phải, sát trục hoành, bên trái vạch trạm cuối đoạn; riêng đoạn về đích đặt bên phải vạch F.
- Trục hoành ghi đủ mốc (kể cả 160); vạch đích dài hơn, số tổng km in đậm bên dưới.
- Chú thích một hàng: trạm có COT, trạm không COT, "Số km · Km marker", túi gửi đồ, "KmE Kilomet Effort". Không thêm dải núi cuối trang, không để khoảng thừa.

## 7. Đầu ra
| Tệp | Nơi lưu |
|---|---|
| Bản đồ từng cự ly PNG + PDF | `Ho so day du <ngày>/15 Design/0 Leader Design/Tuyen ban <x> <ngày>/` |
| Mã dựng, logo, GPX biên giới | thư mục `_Tep lam viec/` cùng chỗ |
| Bản cũ | `Old Tuyen ban <x>/` |
| Skill nháp, báo cáo | `_Nop skill cho RD/Design/` |

## 8. Kiểm trước khi giao
- Xem ảnh xuất ra của ít nhất cự ly dài nhất và ngắn nhất (đầu trang, bản đồ, biểu đồ).
- Kiểm khổ PDF đúng A2; phóng to dải logo kiểm độ nét; mốc km nằm trên đường; không còn khoảng trắng trong ô bản đồ; không chữ đè nhau.
- Không ghi đè; không gửi ra ngoài; không số liệu bịa; đóng tab trình duyệt.

## 9. Bẫy đã gặp
- Dữ liệu biên giới mở quá thô → RD bắt lỗi "line SAI"; phải dùng GPX RD vẽ.
- Huy hiệu iTRA, UTMB không tải được tệp gốc (máy và máy chủ không ra mạng ngoài) → dựng lại từ đường nét chính thức của itra.run qua trình duyệt; ghi rõ là bản dựng lại.
- Hạng UTMB Index và điểm iTRA đang tạm theo trang giải và KmE → ghi "chờ RD xác nhận".
- Logo cắt từ ảnh in bib bị nhoè → lấy từ tệp .ai của bib ở độ phân giải cao.
- Mốc km bị đẩy ra xa đường kèm đường dẫn dài → RD bắt lỗi; chỉ dời khi sát ô mã trạm.
- Bản khẩu hiệu tách 2 dòng → RD chê, quay lại một dòng.
- Gửi tệp qua Telegram bị quá giờ chờ → KHÔNG gửi lại; đọc hội thoại (chỉ đọc) để kiểm đã đi chưa.

## 9b. Bàn giao in ấn
- Bản chốt gửi Hoàng Hùng (Vice RD, trưởng khối Design) qua Telegram bằng bộ gửi `VICE RD/tg_gui_hung_20261116_v2.py` (nhiều tệp đính kèm; bắt buộc dòng "[Trợ lý Vice RD của anh Đức]"): đủ PDF các cự ly + các tệp .ai liên quan (tệp bib để lấy logo, logo giải), kèm lời dặn của RD. Chỉ gửi khi RD ra lệnh.
- Kiểm sau gửi bằng `VICE RD/tg_kiem_tin_di_hung_20261116_v1.py` (chỉ đọc).
- Ô nối liền khi gộp phải giữ đúng kích cỡ cũ, không nở ra.

## 10. Còn chờ chủ giải chốt
- Hạng UTMB Index chính thức từng cự ly; tệp logo iTRA, UTMB gốc.
- Tệp logo gốc độ nét cao của các nhãn chỉ có trên bib.

## 11. Chồng lấn
- COURSE-ORCHES: GPX, bảng số chung, vị trí trạm — DESIGN chỉ dựng hình, không sửa số.
- MEDIA-ORCHES: nội dung và lịch đăng; POSM-ORCHES: lắp dựng; PURCHASE-ORCHES: in ấn, thanh toán.

## 12. Tham chiếu
`references/UTCB2026.md`; mã dựng bản đồ bản mới nhất trong `_Tep lam viec/`.