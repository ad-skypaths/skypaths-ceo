# [Lệnh Race Director 11:00 06/12/2026, bản 2] — CPJP - COURSE-ORCHES

Gửi: task "CPJP - COURSE-ORCHES". Lệnh này THAY lệnh 10:10 cùng ngày (lệnh đó hiểu sai: chỉ ghi mã trạm, vẫn để chấm giống nhau). Không gửi gì ra ngoài ngoài việc sửa bản đồ nêu dưới đây.

## Ý Giám đốc (nguyên văn, 06/12/2026)
"1. Tên CP trên bảng biểu các thứ phải có cả vị trí như UTCB.
2. Icon trên line bản đồ chỉ các CP ở mymaps, thay vì để cái chấm icon giống nhau hết cho mọi CP, thì phải tạo cái icon có chữ CP3, CP4... chứ."

## Luật (plugin 1.1.7: sky-course-ban-do-gpx-studio mục 5B, sky-course-lam-duong-chay; bài dạy COURSE chuẩn Cao Bằng bản 4)
1. Tên trạm trên MỌI bảng biểu và sản phẩm (bảng trạm, bảng đọc hiểu GPS, thẻ trạm, thẻ CP, biểu đồ cung đường, course profile, GPX, My Maps) viết đủ mã và vị trí: "CP4 - Giốc Rùng". START, FINISH cũng ghi vị trí. Trạm chưa có tên địa danh: tra theo toạ độ, ghi tên đề xuất, báo tôi.
2. My Maps (Prepare, Public, Đánh dấu đường): lớp riêng "Checkpoint", mọi trạm của mọi cự ly một điểm, cộng START và FINISH; toạ độ từ tệp checkpoint bản mới nhất, không chấm tay.
3. Biểu tượng mỗi điểm là HÌNH CÓ CHỮ mã trạm (CP3, CP4…, START, FINISH). Cấm chấm hay ghim mặc định giống nhau.
4. Bản Public không ghi số điện thoại, tên chủ nhà, ghi chú nội bộ.

## Việc phải làm
1. Kiểm bản plugin (sky-luat-lam-viec mục 14). Chưa phải 1.1.7 thì vẫn làm theo luật ở trên, ghi vào hồ sơ luồng.
2. Soát mọi bảng biểu và sản phẩm đã làm của CPJP: chỗ nào tên trạm thiếu vị trí thì làm bản mới (số phiên bản tăng, bản cũ vào thư mục Old). Liệt kê tệp đã sửa.
3. Tạo hình biểu tượng: chạy scripts/tao_icon_checkpoint.py của skill sky-course-ban-do-gpx-studio, nhãn là mã từng trạm và START, FINISH; màu và phông lấy từ bộ nhận diện CHUẨN của CPJP (kv_nap.py / NhanDien), không tự chọn màu. Chưa có bộ nhận diện chuẩn: dừng bước này, báo tôi. Lưu vào "Icon CP CPJP<NĂM>/".
4. Trước khi sửa bản đồ: xuất KML từng bản đồ đang có vào "Old Layer Course/" kèm ngày giờ.
5. Trên từng bản đồ: lớp Checkpoint → nhập tệp checkpoint → đổi tên từng điểm đủ vị trí → bấm điểm, Kiểu, Thêm biểu tượng, Biểu tượng tuỳ chỉnh, tải hình đúng mã. Thử trên MỘT điểm trước; không có mục Biểu tượng tuỳ chỉnh thì dừng, báo tôi, không thay bằng chấm màu. Không xoá, không đổi lớp đường chạy; giữ nguyên đường dẫn bản đồ. Bản đồ nào chưa có thì tạo mới; bản Public mới chưa chia sẻ công khai, chờ Giám đốc bật.
6. Kiểm: số điểm = số trạm trong bảng trạm + START + FINISH; mở ngẫu nhiên 3 điểm xem tên và hình; chụp ảnh màn hình một đoạn bản đồ.
7. Tab Chrome: mở xong, dùng xong đóng ngay; mỗi lúc một tab do mình mở; không đóng tab người dùng tự mở.

## Báo cáo (một tin, theo khuôn mục 7 bài dạy)
- Ba đường dẫn bản đồ (bấm được): số điểm đếm được / số phải có; đã gắn hình có chữ cho bao nhiêu điểm; ảnh chụp màn hình.
- Danh sách bảng biểu đã sửa tên trạm (đường dẫn đầy đủ, số bản mới).
- Tệp checkpoint, thư mục hình biểu tượng, nơi lưu KML cũ.
- Trạm thiếu tên địa danh hoặc lệch tuyến quá 200 mét.

## Điều cấm
- Không gửi đường dẫn bản đồ cho ai ngoài Race Director và Giám đốc. Không sửa tệp của task khác.
- Không tự đổi tên địa danh đã có, không tự thêm trạm không có trong bảng trạm.
- Không in giá trị nào trong Sky's SEC.
