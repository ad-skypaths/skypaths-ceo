---
name: "sky-logistic-tach-do-hai-chang"
description: "Khối Hậu cần (Logistic-Orches) tách đồ ăn uống và vật tư trạm của một giải chạy thành tờ bốc đồ theo hai chặng: bốc từ từng kho nguồn, hạ xuống kho tổng tại nơi tổ chức, rồi chuyển đi từng trạm; kèm bảng nước mua tại trạm, phiếu giao bếp và bảng chia nhiệm vụ."
---

# Tách đồ hai chặng — tờ bốc đồ cho người bốc, tờ giao cho từng trạm

Dùng khi Race Director giao lệnh "tách đồ", "checklist ship", "phiếu xuất kho từng trạm", hoặc khi chủ giải gửi phiếu vật phẩm từng trạm (trạm kiểm soát, viết là CP) của một giải chạy Race Jungle / Sky Paths.

## Mục tiêu duy nhất

Người bốc đồ cầm một tờ giấy là biết ngay: **tôi bốc gì, ở kho nào, hạ ở đâu**. Người ở trạm cầm một tờ là biết: **trạm tôi nhận gì, bao nhiêu, ai giao**.

## Đầu vào và luật về số

1. Phiếu vật phẩm từng trạm của chủ giải (bản mới nhất) là **căn cứ duy nhất về số lượng**. Chép nguyên, không tính lại, không kéo số từ danh mục mua sắm hay bảng định mức cũ.
2. Thấy số có vẻ sai thì ghi vào danh sách câu hỏi lại gửi Race Director. Không tự sửa, không hỏi thẳng chủ giải.
3. Quyết định của Race Director sau phiếu (ví dụ bỏ một món ở một trạm) ghi rõ ngày giờ và áp vào mọi tờ.
4. Kiểm phiếu đã đủ mọi trạm và khu đích chưa; ghi tên ảnh hoặc tệp gốc của từng trạm.

## Bước 1 — Xếp mỗi món vào đúng MỘT nhóm

| Nhóm | Là gì | Đi đường nào |
|---|---|---|
| 1. Nước | Nước uống tại trạm | Mua tại từng trạm, KHÔNG qua kho |
| 2. Đồ trạm | Mọi dòng "kho xuất" trên phiếu, trừ nước | Kho nguồn → kho tổng → trạm |
| 3. Đồ bếp | Mọi dòng "bếp xuất": nguyên liệu, nồi, bếp | Giao người nấu thuê tại trạm |
| 4. Giao thẳng | Hàng nhà cung cấp địa phương giao thẳng trạm | Không qua kho, ghi riêng |

Một món chỉ nằm ở một nhóm. Cộng các nhóm phải bằng tổng toàn giải theo phiếu.

## Bước 2 — Chặng 1: kho nguồn → kho tổng tại nơi tổ chức

Mỗi kho nguồn một tờ. Với Race Jungle / Sky Paths hiện có hai kho nguồn:

- **Tờ A — bốc từ kho Thạch Thất:** đồ tồn của các giải trước (bát, cốc, nồi, bếp, ấm…) theo sổ kho.
- **Tờ B — bốc từ kho Vũ Tông Phan (153 Vũ Tông Phan):** hàng nhà tài trợ và hàng mới mua gửi về.
- **Tờ C — hạ xuống kho tổng:** toàn bộ hàng của A + B, có ô tích khi hạ, chỗ để trong kho, người nhận ký.

Mỗi dòng của tờ A, B: món · số cần theo phiếu · số đang có (đã đếm) · thiếu phải mua · số kiện · mã kiện · ô tích khi lên xe.

- Xác minh tờ A bằng sổ kiểm kho Thạch Thất (tên trong sổ, mã kho, số đếm); "bốc lên xe" = số nhỏ hơn giữa cần và có.
- Tờ B là hàng nhà tài trợ giao về 153 Vũ Tông Phan theo luật giao hàng tài trợ; người giữ kho (Lã Minh Lý) đếm và ghi số thật. Nhà tài trợ chưa chốt thì ghi rõ "nếu không tài trợ thì phải mua".
- **Tờ M** — món phiếu cần nhưng chưa có ở kho nào: ghi "CHỜ XÁC MINH", kèm nơi mua, nơi nhận là ĐỀ XUẤT, rồi chuyển khối Mua sắm. Tờ M gồm cả phần thiếu của tờ A.
- Đồ bếp đi qua kho chỉ gồm thiết bị (nồi, bếp ga) và hàng khô từ Hà Nội (mì). Nguyên liệu tươi và gạo mua tại địa phương, giao thẳng người nấu.

Luật:
- Món nào ở kho nào phải **xác minh** bằng sổ kho hoặc người giữ kho. Chưa rõ thì ghi "CHỜ XÁC MINH" và hỏi lại, không đoán.
- Tờ C phải bằng đúng A + B.
- Phần "thiếu phải mua" chuyển khối Mua sắm (PURCHASE-ORCHES).

## Bước 3 — Chặng 2: kho tổng → từng trạm

**Tờ D — mỗi trạm một tờ**, kể cả khu đích: món · số lượng · số kiện · mã kiện · chuyến xe · giờ đi · ô tích lên xe · ô tích tới trạm · người nhận tại trạm ký.

- Mã kiện gắn với mã trạm để chia hàng ở kho tổng không lẫn.
- Hàng phải tới trạm trước giờ mở trạm ít nhất 2 giờ; lấy giờ mở, đóng trạm từ dữ liệu trạm bản mới nhất của khối Đường đua.
- Trạm mở dài chia đợt tiếp hàng tươi (hoa quả, trứng, bánh).
- Ghi rõ ai chia hàng tại kho tổng, ngày nào.

Kiểm chéo bắt buộc: **cộng mọi tờ D = tờ C + phần phải mua (tờ A thiếu + tờ M)**, từng món, cột lệch bằng 0. Trong Excel, nối công thức thẳng tới tờ C và tờ M (không gõ tay), rồi mở bằng LibreOffice để lưu sẵn kết quả công thức.

- Lấy giờ xe tới trạm từ kế hoạch xe bản mới nhất, so với giờ mở trạm. Trạm nào chưa đủ 2 giờ thì đề xuất cho tuyến rời kho sớm hơn.
- Đợt tiếp hàng tươi phải in thành hai dòng riêng với hai số (đợt 1, đợt 2), không ghi chung "nửa số".
- Mã kiện: TT = kho Thạch Thất, VTP = kho Vũ Tông Phan, mã trạm kèm số thứ tự ở tờ D. Giải nghĩa mã ngay trên tờ.

## Bước 4 — Bảng nước mua tại từng trạm

Mỗi trạm một dòng: số lít theo phiếu · quy ra bình 20 lít (làm tròn lên) · nguồn mua · người đi mua hoặc nhận · giờ phải có tại trạm · cách trả tiền. Trạm chưa có nguồn nước thì đề xuất, ghi rõ là đề xuất.

## Bước 5 — Phiếu giao bếp

Chỉ cho trạm phiếu ghi có đầu bếp. Mỗi trạm một phiếu: người nấu là ai · nấu món gì · bao nhiêu suất · nhận nguyên liệu gì, bao nhiêu · nhận ở đâu, mấy giờ. Chủ nhà giữ một bản để kiểm người nấu.

- Bổ sung thứ phiếu chủ giải hay thiếu và ghi rõ là ĐỀ XUẤT: gia vị, nước nấu, bình ga, dao thớt, muôi.
- Làm rõ nguyên liệu tươi mua tại địa phương giao thẳng bếp hay qua kho tổng, ai mua, ngày nào.

## Bước 6 — Kiểm thiết bị đun nấu

Mọi trạm có món nóng (mì, cháo, cơm, đồ uống nóng) phải có bếp, nồi hoặc ấm. Trạm có mì mà không có thiết bị đun, hoặc ghi có đầu bếp mà 0 nồi 0 bếp: đề xuất phương án cụ thể và báo Race Director.

Đồ uống nóng pha gói (trà gừng Cozy, ca cao) cũng cần nước sôi. Ở Cao Bằng 2026 có 12 trạm có trà gừng hoặc mì mà phiếu không có thiết bị đun. Đề xuất lấy tồn kho Thạch Thất theo sổ: bếp ga nhỏ, ấm 5 lít, lon ga, phích. Ghi rõ là ngoài phiếu, không cộng vào tờ A–D.

## Bước 7 — Bảng chia nhiệm vụ và lịch xe

Một trang, mỗi dòng một việc: ai · làm gì · hạn · giao cho ai. Lịch xe đủ hai chặng.

## Bước 8 — Đối chiếu thực đơn đã công bố

So phiếu với thực đơn đã công bố cho vận động viên theo kiểu có hay không có (thực đơn không có số lượng). Món đã công bố mà phiếu không có: báo Race Director, không tự thêm.

## Sản phẩm nộp Race Director

1. Tờ A, tờ B, tờ C.
2. Bộ tờ D từng trạm.
3. Bảng mua nước.
4. Phiếu giao bếp.
5. Bảng chia nhiệm vụ và lịch xe.
6. Danh sách câu hỏi lại; phần thiếu phải mua.

Mọi tờ: PDF A4, chữ to, một món một dòng, kèm một tệp Excel nguồn có công thức cộng.

## Luật trình bày và an toàn

- Không viết tắt; lần đầu dùng mã trạm thì giải nghĩa.
- Không ghi đè tệp: thêm số phiên bản cuối tên, bản cũ chuyển vào thư mục "Old + tên chủ đề".
- Mọi bảng có số qua một lượt soát độc lập trước khi nộp.
- Số điện thoại chủ nhà, người địa phương chỉ dùng nội bộ, không in lên tờ phát rộng.
- Không gửi ra ngoài khi Race Director chưa duyệt.
- Tài liệu phát cho trạm không ghi "anh Đức chốt".

## Lỗi đã gặp — đừng lặp lại

- Đem phiếu mới của chủ giải so với danh mục và định mức cũ rồi báo thừa, thiếu: sai hướng. Phiếu mới là căn cứ; chỉ đối chiếu với thực đơn đã công bố.
- Xếp món vào kho nguồn theo phỏng đoán: phải xác minh.
- Đặt món của nhà cung cấp địa phương vào trạm không chuyển tới được (ví dụ bánh coóc mò ở Cao Bằng 2026 chỉ giao được tại CP5 và CP7, không ra các trạm M): hỏi đường giao trước khi xếp.
- Trạm có mì nhưng không có thiết bị đun nước.
- Quên hàng không qua kho (nước, hàng giao thẳng) nên cộng các tờ không khớp tổng.
- Số trên phiếu mới khác số đã đặt với nhà cung cấp trước đó (ví dụ bánh coóc mò: phiếu 1.146 cái, công văn 1.200 cái; nước: 226 bình, trước đã dự trù 581 bình). Phải đưa vào câu hỏi lại, không tự báo đổi cho nhà cung cấp.
- Hàng nhà tài trợ ở khu đích (nước chai Vạn Xuân) không phải "mua tại trạm". Ghi nguồn "CHỜ XÁC MINH" thống nhất ở mọi tờ.
- Món cùng một hàng mà phiếu ghi tên khác nhau (Lekca và Lecka): chuẩn hoá theo tên nhãn hàng ngay khi đọc phiếu.
- Ô bảng PDF dựng bằng HTML: không thoát chữ hai lần (lỗi hiện "&#x27;"). Dòng tiêu đề bảng phải lặp lại khi bảng sang trang.