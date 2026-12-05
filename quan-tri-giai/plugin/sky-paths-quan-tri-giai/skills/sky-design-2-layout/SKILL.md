---
name: "sky-design-2-layout"
description: "Lớp Thiết kế 2 — mặt bằng khu sự kiện của một giải chạy: bản vẽ 2D (và phối cảnh) chia khu, mã hạng mục, danh mục, PDF A4 ngang cho thi công."
---

# Lớp Thiết kế 2 — Mặt bằng (task "[skill] RJ D - Layer: Design 2-Layout")

Khung chung: đọc `sky-bo-thiet-ke-giai-chay`. Đầu vào: Key Visual chuẩn (lớp 1, qua sổ đăng ký), bản vẽ tay hoặc chú thích của Giám đốc, danh mục hạng mục thi công. Đầu ra dùng cho lớp 3-POSM (mã khu dùng chung).

## 1. Sản phẩm
- PDF A4 ngang, 4 trang: tổng thể · cụm khu A · cụm khu B · danh mục.
- Nguồn thiết kế (khung Canva hoặc tệp .dc.html) giữ cùng thư mục.
- Lưu `RJ NEW LOOK/<Năm> <MaGiai> Layout/`, tên `<MaGiai><Nam>_MatBang2D_KhuSuKien_ThiCong_<ngày>_v<x.y>.pdf`; bản cũ vào `Old Mat bang 2D khu su kien`.

## 2. Luật vẽ (Giám đốc đã chốt)
- Không lấy bản năm trước làm nền khi Giám đốc nói không dùng.
- Nền bản đồ đơn sắc, trung tính, ĐÚNG thực địa (lấy từ bản đồ chuẩn, không vẽ nguệch ngoạc), ĐƠN GIẢN; mở rộng khung đủ chứa khu xa nhất.
- Toà nhà và địa hình vẽ đúng bản chất, dễ hình dung.
- Chia phân khu theo yêu cầu; tiêu đề khu giữ NGUYÊN chữ Giám đốc gõ (ví dụ "Khu 1: … Khu 2: … — Khu vực Khách sạn …").
- Giám đốc sửa vị trí trên bản vẽ → đặt CHÍNH XÁC như bản sửa, không tự "cải tiến".
- Mã hạng mục dạng `<khu>.<số hai chữ số>` (1.08), đánh lại theo khu cho dễ nhìn; thứ hay đổi thì đổi tên hạng mục theo lời Giám đốc, hạng mục chỉ ghi chú (âm thanh, ánh sáng, cờ rải rác) thì không vẽ.
- Cân bố cục vào giữa khổ A4 ngang; phóng to khu nhỏ cho đọc được.
- Phối cảnh 3D: chỉ đánh SỐ trên hình, chữ đưa vào chú thích; chữ lớn chỉ cho khu lớn, thoáng; không để chữ đè nhau.
- Giám đốc chọn một bản làm chuẩn thì DỪNG ở đó, bản sau chuyển vào Old (bài học "làm lố").
- Đánh số phiên bản `v<lớn>.<nhỏ>`: sửa nhỏ tăng số nhỏ, đổi nhận diện hoặc cách vẽ tăng số lớn.
- Không viết tắt cả trên bản vẽ (mũi tên ghi "BẮC").

## 3. Bản gửi đơn vị thi công
Xoá ghi chú nội bộ (nguồn bản đồ, "cần chốt", mã cũ, số dòng); số trên bản vẽ chỉ để định vị, kích thước lấy theo bảng của lớp 3-POSM. Soạn sẵn, Giám đốc duyệt mới gửi.

## 4. Khi Key Visual đổi
Chỉ thay nhận diện (cụm logo chính thức, phông của giải, mã màu qua biến, luật tỷ lệ tối); NỘI DUNG giữ nguyên từng chữ, vị trí, mã. Ghi danh sách thay đổi cố ý. Chữ có dấu cách điệu nhỏ hơn cỡ tối thiểu của quy chuẩn → báo "Cần chốt" (in khổ lớn hơn hoặc phóng tiêu đề).

## 5. Agent soát lỗi độc lập
- **So khác biệt hai bản**: gỡ thẻ, so chữ từng bảng và so vị trí (left, top, width, height, transform) bản cũ với bản mới; chỉ được khác ở danh sách thay đổi cố ý.
- **Soát mã**: mã trên bản vẽ khớp danh sách kiểm tổng và bảng thi công, không thiếu, không trùng.
- **Nhận diện**: chỉ mã màu trong bảng, tỷ lệ tối, độ tương phản, cụm logo đúng tệp, phóng to chữ có dấu.
Mẫu lệnh như lớp 1 (chỉ đọc, tiếng Việt, ĐẠT/CHƯA ĐẠT kèm bằng chứng). Sửa xong gọi lượt hai.

## 6. Ví dụ — Ultra Trail Cao Bằng 2026
5 khu: 1 Nhận bộ vật phẩm, 2 Sân khấu chính, 3 Gian hàng, 4 Cổng xuất phát/đích, 5 Cổ vũ. Khu 1·2·3 ở Khách sạn Sài Gòn Bản Giốc, khu 4·5 ở chân thác Bản Giốc. Bản chuẩn v4.4 (nội dung), v6.0 (nhận diện chính thức), thư mục `RJ NEW LOOK/2026 UTCB Layout`.

## Thay đổi bản này
- 08/11/2026: bản đầu, đúc kết từ task mặt bằng Ultra Trail Cao Bằng 2026.