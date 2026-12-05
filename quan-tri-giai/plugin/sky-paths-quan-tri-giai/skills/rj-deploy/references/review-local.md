# Cổng ① — CEO review bản build TRÊN MÁY (trước khi deploy)

Mục đích: CEO thấy đúng bản sắp lên production, **không phải** xem trên domain thật rồi mới phát hiện sai.

## HTML tự chứa (landing, proposal, homepage hub)
1. **Dựng local server** — Chrome MCP KHÔNG mở được `file://` (đã thử 03/08, navigate tự chèn `https://` vào trước → lỗi). Dùng HTTP server trên máy host:
```bash
cd "/Users/dangduc/Documents/Claude/Projects/<folder chứa trang>"
(nohup python3 -m http.server 8899 >/tmp/rjpreview.log 2>&1 &) ; sleep 2
curl -s -o /dev/null -w "%{http_code}\n" "http://127.0.0.1:8899/<đường dẫn>/"
```
Rồi `navigate` tới `http://127.0.0.1:8899/…`. Song song `open -a "Google Chrome" "<path>"` để CEO tự xem trên máy.
2. Chụp **2 khổ** đưa vào chat:
   - **Desktop** — cửa sổ mặc định.
   - **Mobile 390×844** — ⚠️ `resize_window` KHÔNG đổi được viewport của tab đang chụp (thử 03/08: window co lại nhưng screenshot vẫn ra layout desktop). Cách chạy được: dùng `javascript_tool` ép `document.documentElement.style.width='390px'` + `zoom`, hoặc mở tab mới rồi resize TRƯỚC khi navigate. Bắt buộc kiểm mobile — lỗi mobile đã xảy ra nhiều lần (thẻ `.hcard.feat` chữ đè ảnh).
3. Xong review thì **tắt server**: `pkill -f "http.server 8899"`.
3. Trang dài → chụp thêm các section quan trọng: hero, bảng giá, CTA cuối. Cuộn bằng `document.querySelector(...).scrollIntoView()`, chờ ~1.2s. Nếu có hiệu ứng reveal `opacity:0` thì ép `[data-reveal]{opacity:1}` trước khi chụp.

## App / dashboard (Next.js — ERP, ops-dashboard)
```bash
cd "/Users/dangduc/Documents/Claude/Projects/Race Jungle/RJ Lưu trữ/RJ ERP (WORK)"
npm run dev        # rồi mở http://localhost:3000
```
Chụp các trang/module có thay đổi. Nếu cần env thì dùng `.env.local` đã có trên máy — **không đọc, không in ra, không commit**.

## Chatbot / webhook (không có UI)
Không review bằng mắt được → review bằng **test thật trên local hoặc preview**:
- Chạy hàm với payload mẫu, in kết quả ra chat (che số điện thoại/email khách).
- Nêu rõ: endpoint nào đổi, input/output thay đổi thế nào, có ảnh hưởng đơn hàng/tin nhắn đã gửi không.

## Nội dung PHẢI trình bày cho CEO (không được thiếu)
1. **Thay đổi so với bản đang chạy** — danh sách ngắn, từng dòng một việc. Không bắt CEO tự dò.
2. **Ảnh chụp** desktop + mobile.
3. **Đề xuất số version** kèm lý do minor/major.
4. **Dung lượng trang** nếu là HTML (`ls -lh index.html`) — báo nếu > 3 MB.
5. Điều gì **chưa chắc** hoặc cần CEO xác nhận (giá, ngày, câu chữ, ảnh).

## Sau khi CEO phản hồi
- **Yêu cầu sửa** → sửa → quay lại đầu Cổng ①. Không "sửa xong deploy luôn".
- **Duyệt nhưng chưa chốt version** → sang `versioning.md`, hỏi số version. Được push Git, **chưa deploy**.
- **Duyệt + chốt version** → sang Cổng ③ (`git-deploy.md`).
