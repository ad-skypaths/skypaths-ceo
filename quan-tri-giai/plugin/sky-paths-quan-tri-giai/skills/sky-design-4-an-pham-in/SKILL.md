---
name: "sky-design-4-an-pham-in"
description: "Lớp Thiết kế 4 — ấn phẩm in giao nhà in của một giải chạy: danh mục, trang tổng hợp A4 ngang có hình mẫu, bảng Excel cho nhà in, luật số báo danh, thẻ, tờ dụng cụ bắt buộc."
---

# Lớp Thiết kế 4 — Ấn phẩm in (task "[skill] RJ D - Layer: Design 4-Print")

Khung chung: đọc `sky-bo-thiet-ke-giai-chay` (mục 4 "Ấn phẩm IN" và "Số báo danh"). CHỈ ấn phẩm in thật giao nhà in; không đưa hạng mục thi công (lớp 3-POSM) hay vật phẩm xưởng riêng.

## 1. Sản phẩm
- Trang tổng hợp (artifact, in được A4 ngang) chia nhóm. Mỗi ấn phẩm: mã `IN-<nhóm>.<số>`, hình mẫu đúng tỷ lệ, kích thước, tràn lề 3 mm, chất liệu, gia công, số lượng + cách tính, nội dung bắt buộc, nhãn tài trợ theo ma trận, tệp gửi in (CMYK, 300 điểm ảnh mỗi inch, phông chuyển nét), hạn tính ngược từ ngày giải. Cuối trang: "Các quyết định tự đưa ra".
- Excel danh mục cho nhà in điền giá (tổng bằng SUMIF, không dùng SUMPRODUCT kiểu N()), tab "Quyết định và chênh lệch".
- Khi Giám đốc cần: xuất PDF + Excel + HTML + .md gói chung một zip, mở sẵn thư mục.

## 2. Luật Giám đốc đã chốt (áp mọi giải trừ khi Giám đốc đổi)
- **Số báo danh** do task BIB CHIP phụ trách đơn vị in riêng; lớp này thiết kế mẫu và đối chiếu. Mỗi vận động viên: 1 số ngực + 1 số đeo ba lô (khổ A6, 1 móc) + thẻ gửi đồ. Số đẹp theo chữ số đầu của cự ly. Vận động viên thường chỉ có số; loại chữ thì một chữ chung cho một nhóm, màu riêng. Dải cự ly tô màu theo màu dây. Ghi các luật này vào tệp cho người thiết kế.
- **Thẻ gửi đồ** theo trạm, ghi rõ cự ly được dùng; thẻ đích cho các cự ly từ 10 km.
- **Các loại thẻ**: không có ô ảnh.
- **Số điện thoại của giải** (đường dây nóng, y tế, đường chạy) in trên số báo danh, thẻ, thẻ gửi đồ, số báo danh lưng, xe ban tổ chức, xe đưa đón, xe đội đường chạy, tờ dụng cụ bắt buộc.
- **Tờ dụng cụ bắt buộc**: A5, in đen trắng, một mẫu cho tất cả.
- **KHÔNG có**: vòng tay Tyvek, sổ tay bản in (chỉ bản trực tuyến, lớp 5), chữ "quét cuối" trên đồ đội quét.
- Ấn phẩm một màu không ghi CMYK bốn màu. Không lộ tên đơn vị thứ ba chưa ký.
- Logo nhãn giữ màu gốc; logo nhỏ phải xin bản lớn trước khi in. Số lượng ấn phẩm theo nhãn (bảng cảm ơn, giấy chứng nhận, thư mời) = số nhãn trong ma trận.

## 3. Thiết kế mẫu đúng Key Visual
Bài học 06/11 (Giám đốc: "xấu và quá ẩu"): trước khi vẽ, đọc hết quy chuẩn Key Visual, viết tóm tắt cho ấn phẩm in, làm 3 mẫu thực hành, tự chấm, agent chấm lại rồi mới làm hàng loạt. Dùng tệp cụm logo gốc, phông của giải (không chồng dấu bằng mã), mã màu qua biến, đo tỷ lệ phần tối từng mẫu. Thư mục Key Visual chuẩn trống hoặc lạ → báo ngay, dùng bản sao đã lấy và ghi rõ.

## 4. Agent soát lỗi độc lập (gọi theo mốc; sửa xong gọi lượt hai)
- **Soi lỗi bảng danh mục in**: cộng lại số lượng từng dòng và tổng, so với trang tổng hợp và PDF.
- **Phóng to chữ có dấu cách điệu** trên từng hình mẫu.
- **Bảng màu và độ nhạt**: chỉ mã trong bảng, tỷ lệ tối dưới trần.
- **Đối chiếu bộ nhận diện chính thức** theo danh sách kiểm của quy chuẩn.
- **Ma trận nhà tài trợ**: xem từng ảnh mẫu, liệt kê logo thấy được (không tính cụm logo giải), báo thiếu, thừa, đổi màu, sai danh vị.
Mẫu lệnh: chỉ đọc, tiếng Việt, không viết tắt, nguồn sự thật chép vào lệnh, mỗi lỗi có tệp và bằng chứng, kết luận ĐẠT/CHƯA ĐẠT.

## 5. Ví dụ — Ultra Trail Cao Bằng 2026
`Design/Design/UTCB2026/An pham IN v1/`, bản 6.1: 28 ấn phẩm, 16.354 bản. Bảng giải thưởng 5 nhãn; thẻ báo chí nhà tài trợ 9 thẻ. Số điện thoại: đường dây nóng +84 333 55 4242, y tế +84 9 6655 4242, đường chạy +84 33 677 5979. Còn treo: cách đánh số số báo danh lệch với bộ số báo danh, tên trạm thẻ gửi đồ.

## Thay đổi bản này
- 08/11/2026: bản đầu, đúc kết từ task ấn phẩm in Ultra Trail Cao Bằng 2026.