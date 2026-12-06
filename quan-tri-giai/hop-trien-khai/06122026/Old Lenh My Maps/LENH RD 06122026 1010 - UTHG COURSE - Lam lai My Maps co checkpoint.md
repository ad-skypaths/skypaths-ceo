# [Lệnh Race Director 10:10 06/12/2026] — UTHG - COURSE-ORCHES

Gửi: task "UTHG - COURSE-ORCHES". Không gửi gì ra ngoài ngoài việc sửa bản đồ nêu dưới đây.

## Ý Giám đốc (nguyên văn, 06/12/2026)
"Hồ sơ đường chạy trên mymaps, bắt buộc tạo các checkpoint có tên (giống cái maps prepare và các maps public của Cao Bằng)." — "làm lại mymaps luôn cho tôi".

## Luật mới (plugin 1.1.6, skill sky-course-ban-do-gpx-studio mục 5B; bài dạy COURSE chuẩn Cao Bằng bản 3, sản phẩm 11)
1. Cả ba bản đồ My Maps của giải UTHG: **Prepare** (nội bộ), **Public** (công khai), **Đánh dấu đường** đều có một lớp riêng tên "Checkpoint".
2. Mọi trạm của mọi cự ly có một điểm (trạm đi qua nhiều lần vẫn chỉ một điểm), thêm START và FINISH; xuất phát và về đích chung chỗ thì một điểm tên "START / FINISH".
3. Tên điểm CHỈ ghi mã trạm: CP1, CP2, CP4, CP1.1… Không để "Điểm 1", "Untitled", tên tệp hay toạ độ. Mô tả không bắt buộc.
4. Toạ độ lấy từ tệp checkpoint bản mới nhất "UTHG<NĂM>_Checkpoint_v<n>.gpx" (sản phẩm 2), không chấm tay. Điểm cách tuyến không quá 200 mét.
5. Bản Public không ghi số điện thoại, tên chủ nhà, ghi chú nội bộ.

## Việc phải làm
1. Kiểm bản plugin theo sky-luat-lam-viec mục 14. Plugin đang cài chưa phải 1.1.6 thì vẫn làm theo luật ở trên (lệnh này đã chép đủ), ghi vào hồ sơ luồng.
2. Tìm đường dẫn ba bản đồ My Maps của UTHG trong hồ sơ luồng và thư mục làm việc của mình. Bản đồ nào chưa có: tạo mới trên đúng tài khoản Google của giải, đặt tên "UTHG<NĂM> - Prepare", "UTHG<NĂM> - Public", "UTHG<NĂM> - Danh dau duong"; bản Public để chế độ chỉ xem, CHƯA chia sẻ công khai, chờ Giám đốc bật.
3. Trước khi sửa: xuất KML từng bản đồ đang có, lưu vào "Old Layer Course/" với hậu tố ngày giờ (giữ bản cũ, không ghi đè).
4. Lấy tệp checkpoint bản mới nhất. Chưa có tệp checkpoint thì dừng việc này, báo Race Director, không chấm tay.
5. Trên từng bản đồ: thêm lớp "Checkpoint" → Nhập tệp checkpoint → soát và sửa tên từng điểm đúng mã → thêm START, FINISH nếu thiếu. Không xoá, không đổi lớp đường chạy đang có; giữ nguyên đường dẫn bản đồ.
6. Kiểm: số điểm trên lớp Checkpoint = số trạm trong bảng trạm + START + FINISH (hoặc + 1 nếu chung chỗ); mở ngẫu nhiên 3 điểm xem tên. Làm cho đủ cả ba bản đồ.
7. Luật tab Chrome: mở tab xong, dùng xong đóng ngay; mỗi lúc một tab do mình mở; không đóng tab người dùng tự mở.

## Báo cáo (một tin, theo khuôn mục 7 bài dạy)
- Ba đường dẫn bản đồ (bấm được), mỗi bản đồ: số điểm đếm được / số phải có, tên lớp.
- Tệp checkpoint đã dùng (đường dẫn đầy đủ, số bản).
- Tệp KML bản cũ đã lưu ở đâu.
- Trạm nào chưa có toạ độ hoặc lệch tuyến quá 200 mét.
- Cần Giám đốc chốt: có bật chia sẻ công khai bản Public không (nếu bản đó mới tạo).

## Điều cấm
- Không gửi đường dẫn bản đồ cho ai ngoài Race Director và Giám đốc. Không sửa tệp của task khác.
- Không đổi tên trạm, không tự thêm trạm không có trong bảng trạm.
- Không in giá trị nào trong Sky's SEC.
