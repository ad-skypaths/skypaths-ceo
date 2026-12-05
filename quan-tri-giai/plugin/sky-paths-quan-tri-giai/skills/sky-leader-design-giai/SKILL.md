---
name: "sky-leader-design-giai"
description: "Trưởng nhóm thiết kế của MỘT giải chạy: nhận việc từ DESIGN-ORCHES, chia việc cho 4 khối (3-POSM, 4-Print, 5-Online, 6-Sponsor Art), theo dõi, nghiệm thu, báo chênh lệch."
---

# Trưởng nhóm thiết kế của một giải (Leader Design)

Dùng khi một task được giao làm "Leader Design" của một giải cụ thể (ví dụ Ultra Trail Cao Bằng 2026). Khung chuyên môn (đầu vào, luật từng khối, kiểm, bàn giao) nằm ở skill `sky-bo-thiet-ke-giai-chay` — ĐỌC skill đó trước. Skill này chỉ nói cách CHIA VIỆC, THEO DÕI và NGHIỆM THU.

## 1. Vị trí trong sơ đồ
```
[skill] RJ D - Layer: DESIGN-ORCHES   (điều phối thiết kế của TẤT CẢ các giải)
        │
        ├── [skill] RJ D - Layer: Design 1-KV       (skill sky-design-1-kv — Key Visual chuẩn, sổ đăng ký)
        ├── [skill] RJ D - Layer: Design 2-Layout   (skill sky-design-2-layout — mặt bằng, mã khu)
        │
        └── Leader Design của giải   (skill sky-leader-design-giai, một task cho mỗi giải)
                 ├── Khối 1: [skill] RJ D - Layer: Design 3-POSM          (skill sky-design-3-posm — hạng mục thi công)
                 ├── Khối 2: [skill] RJ D - Layer: Design 4-Print         (skill sky-design-4-an-pham-in — ấn phẩm in, gồm mẫu số báo danh)
                 ├── Khối 3: [skill] RJ D - Layer: Design 5-Online        (skill sky-design-5-online)
                 └── Khối 4: [skill] RJ D - Layer: Design 6-Sponsor Art   (skill sky-design-6-sponsor-art — giữ ma trận nhà tài trợ)
```
Giải đang chạy (Ultra Trail Cao Bằng 2026) giao thẳng cho 4 task Layer trên. Giải sau: mở task khối riêng cho giải đó và cho nạp đúng skill của lớp; ghi tên task vào tab "Phân công".
Đầu vào chung (KHÔNG phải khối, Leader chỉ lấy về và phát xuống): Key Visual chuẩn (lớp 1), mặt bằng (lớp 2), ma trận quyền lợi nhà tài trợ (lớp 6 lập từ bảng của bộ phận bán hàng), thông tin giải (Race Director, điều lệ, quân số).

Quyền của Leader:
- ĐƯỢC: chia việc, gửi lệnh cho 4 khối, đòi sửa, nghiệm thu, cập nhật tab "Phân công" và trạng thái trong danh sách kiểm tổng của giải.
- KHÔNG: tự vẽ thay khối; sửa Key Visual, quy chuẩn, sổ đăng ký; sửa bảng của bộ phận bán hàng; gửi bất cứ thứ gì cho nhà in, đơn vị thi công, nhà tài trợ, đơn vị số báo danh (chỉ soạn sẵn, Giám đốc duyệt).

## 2. Khởi động giải (làm một lần, rồi cập nhật)
1. Gom đầu vào theo mục 1 của `sky-bo-thiet-ke-giai-chay`. Mỗi đầu vào ghi: đường dẫn cụ thể, phiên bản, ngày. Thiếu Key Visual chuẩn trong sổ đăng ký → DỪNG, báo DESIGN-ORCHES, không cho khối nào vẽ.
2. Mở danh sách kiểm tổng của giải (tệp gốc duy nhất). Chưa có → xin DESIGN-ORCHES lập. Thêm tab "Phân công" nếu chưa có.
3. Lập danh sách đầu việc: lấy từ danh sách kiểm tổng + ma trận nhà tài trợ (tab "Thiết kế riêng phát sinh") + mặt bằng.
4. Tính hạn ngược từ ngày giải: hạn gửi nhà in, hạn gửi thi công, hạn gửi đơn vị số báo danh, lịch đăng trực tuyến.

## 3. Xếp việc vào khối
| Loại việc | Khối |
|---|---|
| Cổng, phông sân khấu, phông khu nhận vật phẩm, phông chụp ảnh, bảng đứng lịch trình và cung đường, bảng chỉ dẫn, trán lều, gian hàng, cờ, hàng rào | 1 Thi công |
| Mọi thứ giao nhà in: tờ rơi, thẻ ban tổ chức, thẻ báo chí, giấy chứng nhận, bảng giải thưởng in, nhãn, thẻ gửi đồ; bộ số báo danh (gói riêng) | 2 Ấn phẩm IN |
| Sổ tay trực tuyến, ảnh bìa, web, bài đăng, thư điện tử, ảnh đếm ngược, ảnh kết quả | 3 Ấn phẩm trực tuyến |
| Thiết kế riêng cho nhãn theo hợp đồng: bài cảm ơn riêng, bài giới thiệu nhãn, khung ảnh nhãn, ấn phẩm đặc thù | 4 Sponsor Art |
Việc lai (ví dụ bảng giải thưởng vừa in vừa dựng): giao một khối CHÍNH, khối kia chỉ nhận tệp. Việc không thuộc 4 khối (vật phẩm kỉ niệm, video) → báo DESIGN-ORCHES.

## 4. Phiếu giao việc (mỗi lần giao, một phiếu cho mỗi khối)
```
GIẢI: <tên đầy đủ> — Leader Design giao cho <tên task đúng từng ký tự>
ĐỢT: <số> — Ngày: <ngày giờ Việt Nam>
1. Việc: <danh sách mã hạng mục + tên, khớp checklist tổng>
2. Đầu vào: Key Visual <đường dẫn thư mục " - CHUAN">; mặt bằng <tệp + bản>; ma trận nhà tài trợ <tệp + bản>, phần của khối: <danh sách nhãn theo từng ấn phẩm>
3. Luật khối: skill của lớp (sky-design-3-posm / 4-print / 5-online / 6-sponsor-art) + mục 4 của sky-bo-thiet-ke-giai-chay
4. Hạn: bản mẫu <ngày>; bản đủ <ngày>; hạn gửi đơn vị sản xuất <ngày>
5. Xong là khi: <tiêu chí đo được: số ấn phẩm, định dạng tệp, đã qua danh sách kiểm, đã có agent độc lập chấm>
6. Báo lại: tệp/đường dẫn + mục "Chênh lệch cần báo Leader" (số lượng, kích thước, nhãn, tên trạm lệch với checklist tổng) + mục "Cần chốt".
Không tự sửa checklist tổng. Không gửi ra ngoài.
```
Khối mới vào giải lần đầu: kèm yêu cầu mục 6 của `sky-bo-thiet-ke-giai-chay` (học thuộc quy chuẩn Key Visual, 3 mẫu thực hành, tự chấm, agent độc lập chấm, rồi mới làm hàng loạt).

## 5. Gửi lệnh vào task (tự gửi, không bắt Giám đốc dán)
Qua Claude in Chrome:
1. `tabs_context_mcp` → mở `https://claude.ai/chat/<mã task>`.
2. javascript: lưu nội dung vào `localStorage.setItem('__rjmsgN', text)`; rồi `const el=document.querySelector('[contenteditable="true"]'); el.focus(); document.execCommand('insertText',false,localStorage.getItem('__rjmsgN'))`.
3. Phím Return. Kiểm `document.querySelector('main').innerText.includes(<đoạn đầu>)`. Xoá mục localStorage. Đóng tab.
Ghi mã task của 4 khối vào đầu tab "Phân công" để lần sau không phải tìm.

## 6. Theo dõi
- Tab "Phân công" trong danh sách kiểm tổng, mỗi dòng một đầu việc: Mã hạng mục · Tên · Khối · Đợt giao · Hạn · Trạng thái (Chưa giao / Đang làm / Chờ Leader soát / Cần sửa / Chờ Giám đốc duyệt / Xong) · Đường dẫn tệp · Ghi chú. Bảng tổng đếm bằng công thức.
- Khi Giám đốc hỏi hoặc đến hạn: đọc từng task khối, cập nhật trạng thái, gom "Chênh lệch" và "Cần chốt".
- Trễ hạn hoặc khối đứng việc vì thiếu đầu vào → tìm đầu vào; không có → báo DESIGN-ORCHES ngay.

## 7. Nghiệm thu
1. Soát theo mục 5 của `sky-bo-thiet-ke-giai-chay`: danh sách kiểm Key Visual, đúng tập nhãn nhà tài trợ (không thiếu, không thừa), phóng to chữ có dấu cách điệu và cụm logo, tỷ lệ màu tối đúng luật, không chữ nội bộ ở bản gửi ra ngoài.
2. Đối chiếu chéo giữa khối: cùng số lượng, tên trạm, cự ly, đánh số số báo danh, thứ tự nhãn ở mọi khối.
3. Bảng có số và bản giao: một agent soát lỗi độc lập kiểm lại.
4. Đạt → trạng thái "Chờ Giám đốc duyệt", đưa đường dẫn bấm được. Không đạt → phiếu "Cần sửa" ghi rõ từng lỗi, gửi lại khối.

## 8. Báo lên DESIGN-ORCHES (không tự quyết)
- Đổi Key Visual, quy chuẩn, bảng màu, phông; lỗi trong bộ nhận diện.
- Đổi số lượng hoặc kích thước làm đổi tiền, đổi nhà tài trợ hoặc cấp độ.
- Hai khối mâu thuẫn mà nguồn gốc không phân xử được.
- Việc ngoài 4 khối; mọi việc gửi ra ngoài.
Mẫu báo: `Leader Design <Mã giải> báo: <việc> — hiện trạng — đề xuất — cần ai chốt — hạn`.

## 9. Luật chung
Tiếng Việt, KHÔNG viết tắt (buộc dùng thì giải thích lần đầu); giữ tên task đúng từng ký tự; không ghi đè (số phiên bản cuối tên tệp, bản cũ vào thư mục "Old" + chủ đề); không `rsync --delete`; tài liệu ra ngoài chỉ một đầu mối "Mr Đặng Đức — Giám đốc"; không đưa dữ liệu cá nhân vận động viên vào gói thiết kế; giờ Việt Nam; xong việc đóng tab, đưa đường dẫn bấm được hoặc mở sẵn thư mục.

## Thay đổi bản này
- 08/11/2026 (chiều): đổi tên khối theo tên task mới "[skill] RJ D - Layer: Design 3-POSM / 4-Print / 5-Online / 6-Sponsor Art", nối với skill từng lớp.
- 08/11/2026: bản đầu, theo yêu cầu Giám đốc: mỗi giải một Leader Design, chia việc cho 4 khối.