# Cổng ① — CEO soát bản dựng TRÊN MÁY (trước khi deploy)

Mục đích: CEO thấy đúng bản sắp lên chạy thật, **không phải** xem trên tên miền thật rồi mới phát hiện sai.

## HTML tự chứa (landing page, hồ sơ mời tài trợ, trang tổng)
1. **Dựng máy chủ web tạm trên máy** — công cụ Chrome của Claude KHÔNG mở được `file://` (đã thử 03/08, lệnh mở trang tự chèn `https://` vào trước → lỗi). Dùng máy chủ HTTP trên máy chạy lệnh:
```bash
cd "/Users/dangduc/Documents/Claude/Projects/<folder chứa trang>"
(nohup python3 -m http.server 8899 >/tmp/rjpreview.log 2>&1 &) ; sleep 2
curl -s -o /dev/null -w "%{http_code}\n" "http://127.0.0.1:8899/<đường dẫn>/"
```
Rồi `navigate` tới `http://127.0.0.1:8899/…`. Song song `open -a "Google Chrome" "<path>"` để CEO tự xem trên máy.
2. Chụp **2 khổ** đưa vào cuộc trò chuyện:
   - **Khổ máy tính** — cửa sổ mặc định.
   - **Khổ điện thoại 390×844** — ⚠️ `resize_window` KHÔNG đổi được vùng hiển thị của tab đang chụp (thử 03/08: cửa sổ co lại nhưng ảnh chụp vẫn ra layout khổ máy tính). Cách chạy được: dùng `javascript_tool` ép `document.documentElement.style.width='390px'` + `zoom`, hoặc mở tab mới rồi đổi cỡ TRƯỚC khi mở trang. Bắt buộc kiểm khổ điện thoại — lỗi khổ điện thoại đã xảy ra nhiều lần (thẻ `.hcard.feat` chữ đè ảnh).
3. Xong soát thì **tắt máy chủ**: `pkill -f "http.server 8899"`.
3. Trang dài → chụp thêm các mục quan trọng: ảnh đầu trang, bảng giá, nút kêu gọi cuối. Cuộn bằng `document.querySelector(...).scrollIntoView()`, chờ khoảng 1,2 giây. Nếu có hiệu ứng hiện dần `opacity:0` thì ép `[data-reveal]{opacity:1}` trước khi chụp.

## Ứng dụng / bảng theo dõi (Next.js — ERP, ops-dashboard)
```bash
cd "/Users/dangduc/Documents/Claude/Projects/Race Jungle/RJ Lưu trữ/RJ ERP (WORK)"
npm run dev        # rồi mở http://localhost:3000
```
Chụp các trang/phân hệ có thay đổi. Nếu cần biến môi trường thì dùng `.env.local` đã có trên máy — **không đọc, không in ra, không lưu lên Git**.

## Trợ lý trò chuyện tự động / đường nhận báo tự động (không có giao diện)
Không soát bằng mắt được → soát bằng **chạy thử thật trên máy hoặc bản xem trước**:
- Chạy hàm với dữ liệu gửi mẫu, in kết quả ra cuộc trò chuyện (che số điện thoại/email khách).
- Nêu rõ: đường dẫn API nào đổi, đầu vào/đầu ra thay đổi thế nào, có ảnh hưởng đơn hàng/tin nhắn đã gửi không.

## Nội dung PHẢI trình bày cho CEO (không được thiếu)
1. **Thay đổi so với bản đang chạy** — danh sách ngắn, từng dòng một việc. Không bắt CEO tự dò.
2. **Ảnh chụp** khổ máy tính + khổ điện thoại.
3. **Đề xuất số phiên bản** kèm lý do tăng số nhỏ hay số lớn.
4. **Dung lượng trang** nếu là HTML (`ls -lh index.html`) — báo nếu > 3 MB.
5. Điều gì **chưa chắc** hoặc cần CEO xác nhận (giá, ngày, câu chữ, ảnh).

## Sau khi CEO phản hồi
- **Yêu cầu sửa** → sửa → quay lại đầu Cổng ①. Không "sửa xong deploy luôn".
- **Duyệt nhưng chưa chốt phiên bản** → sang `versioning.md`, hỏi số phiên bản. Được đẩy lên Git, **chưa deploy**.
- **Duyệt + chốt phiên bản** → sang Cổng ③ (`git-deploy.md`).
