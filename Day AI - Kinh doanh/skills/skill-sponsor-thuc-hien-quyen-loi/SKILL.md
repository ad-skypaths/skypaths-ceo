---
name: skill-sponsor-thuc-hien-quyen-loi
description: "[skill] sponsor thuc hien quyen loi — Theo dõi việc trao đủ quyền lợi cho từng nhà tài trợ giải chạy Race Jungle / Sky Paths sau khi ký: dựng ma trận quyền lợi hiển thị của giải (nhãn nào xuất hiện trên ấn phẩm nào), thẻ việc cho từng quyền lợi (logo ấn phẩm, gian hàng, trạm trải nghiệm, bài đăng, thư và Zalo, số đeo mời, người có ảnh hưởng, album), giao việc cho các khối, nhận logo và hiện vật từ nhãn, thu bằng chứng nghiệm thu. Dùng khi nghe 'ma trận quyền lợi', 'quyền lợi nhà tài trợ đã làm chưa', 'thiếu logo nhãn', 'chuẩn bị gian hàng tài trợ'."
---

# [skill] sponsor thuc hien quyen loi — phiên bản 1.0 (12/12/2026)

Luồng 6 trong nhóm "[skill] sponsor".

## 0. Hợp đồng

**LÀM:** dựng ma trận, thẻ việc, lịch, theo dõi trạng thái, thu bằng chứng.
**KHÔNG LÀM:** không tự thiết kế thay khối Thiết kế, không gửi gì cho nhãn hay nhà in khi chưa duyệt, không tự sửa danh vị trong bảng của khối kinh doanh.

### Đầu vào
Hợp đồng và phụ lục quyền lợi đã ký của từng nhãn · danh sách ấn phẩm của giải · mốc chốt in ấn · lịch giải.

### Đầu ra
- **Ma trận quyền lợi hiển thị** `<MÃ GIẢI> - Ma tran quyen loi hien thi nha tai tro v<số> <năm tháng ngày>.xlsx` (ví dụ đã có: `UTCB2026 - Ma tran quyen loi hien thi nha tai tro v2 20261107.xlsx`).
- **Bảng theo dõi quyền lợi** `THEO DOI QUYEN LOI - <MÃ GIẢI>_v<số>.md`.
Không ghi đè.

## 1. Ma trận quyền lợi hiển thị
- Hàng: từng ấn phẩm và điểm chạm (cổng xuất phát, phông nền sân khấu, số đeo, áo, sổ tay giải, biển cung đường, bảng trao giải, trang web, bài đăng, thư, ...).
- Cột: từng nhãn đã ký (và danh vị).
- Ô: có / không / kích thước hoặc vị trí logo.
- Luật: mỗi ấn phẩm đúng tập nhãn trong ma trận, không thiếu, không thừa. **Nhãn chưa ký hoặc không có quyền thì bỏ khỏi mọi ấn phẩm chung.**
- Danh vị lệch giữa ma trận, hợp đồng và lời chủ giải → tạm theo ma trận, ghi đủ ba nguồn trong mục "Cần chốt".
- Giải nghĩa mọi chữ viết tắt của bảng gốc.

## 2. Thẻ việc mỗi quyền lợi
Mã thẻ `SP-<NHÃN>-<số>`. Mỗi thẻ: quyền lợi theo phụ lục (dòng số mấy) · số lượng cam kết · khối làm (Thiết kế, Thi công, Truyền thông, Bán vé, Vận hành) · hạn · người duyệt phía nhãn · bằng chứng nghiệm thu cần thu · trạng thái (Chưa làm / Đang làm / Chờ nhãn duyệt / Xong / Đã có bằng chứng).

| Quyền lợi | Khối làm | Bằng chứng nghiệm thu |
|---|---|---|
| Logo trên ấn phẩm | Thiết kế (mẫu) + Thi công (sản xuất, dựng) | ảnh chụp từng hạng mục tại hiện trường, có ngày giờ |
| Cờ phướn (nhãn tự sản xuất) | Thi công bảo quản, dựng | ảnh tại vị trí |
| Gian hàng, khu trải nghiệm | Vận hành | ảnh gian hàng, sơ đồ vị trí |
| Trạm trải nghiệm, phát mẫu trên đường chạy | Vận hành, trạm | ảnh, số lượng mẫu đã phát |
| Bài trang Facebook | Truyền thông | đường dẫn bài, ảnh chụp số tương tác |
| Thư, Zalo Official Account | Bán vé / Truyền thông | số gửi, số tới nơi (Resend, ZNS) |
| Báo chí | Truyền thông | đường dẫn bài báo |
| Người có ảnh hưởng | Truyền thông | đường dẫn bài, ảnh |
| Số đeo mời | Bán vé | danh sách suất đã cấp (chỉ tên và cự ly, không gửi dữ liệu cá nhân ra ngoài) |
| Album ảnh, đoạn phim | Truyền thông, nhiếp ảnh | đường dẫn album, phim |

## 3. Lịch theo mốc ngày đua N
| Mốc | Việc |
|---|---|
| Ngay sau ký | xin logo (bản màu, bản trắng, định dạng vector), bộ nhận diện, người duyệt phía nhãn |
| N−60 đến N−30 | ma trận gửi khối Thiết kế; mẫu từng ấn phẩm gửi nhãn duyệt |
| Mốc chốt in ấn | khoá ma trận; nhãn ký sau mốc này chỉ có quyền lợi không cần in |
| N−14 đến N−1 | nhận hiện vật, xác nhận gian hàng, danh sách người của nhãn tới giải |
| Ngày đua | chụp bằng chứng từng hạng mục theo danh sách |
| N+1 đến N+7 | gom bằng chứng, chuyển `[skill] sponsor bao cao nghiem thu` |

## 4. Soát lỗi độc lập (hai lượt)
- Lượt một: so tập nhãn từng ấn phẩm với ma trận; cộng lại số quyền lợi đã làm so với phụ lục; soi logo bị đổi màu, sai danh vị.
- Lượt hai: chỉ kiểm lỗi lượt một đã sửa và đếm lại.
Kết luận một dòng ĐẠT / CHƯA ĐẠT kèm danh sách lỗi.

## 5. Cổng kiểm
- Mỗi dòng phụ lục quyền lợi của mỗi nhãn có ít nhất một thẻ việc.
- Logo nhãn giữ màu gốc.
- Không nhãn nào chưa ký xuất hiện trên ấn phẩm.
- Mọi quyền lợi "Xong" có bằng chứng.
