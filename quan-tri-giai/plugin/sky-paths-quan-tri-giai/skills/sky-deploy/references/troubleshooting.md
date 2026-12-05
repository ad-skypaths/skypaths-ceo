# Bẫy deploy đã gặp thật — đọc để khỏi lặp

## 0. 🔴 Bản deploy BỊ CHẶN vì email lần lưu không hợp lệ (03/08/2026 — gặp ngay lần nối Git đầu tiên)
Vercel **chặn** bản deploy với thông báo:
> *"The deployment was blocked because the commit author email (dangduc@Dangs-MacBook-Pro-2.local) is not valid. Ensure your git email matches your GitHub account."*

**Nguyên nhân:** máy CEO chưa đặt `git config --global user.email` → git tự sinh email theo tên máy (`dangduc@192.168.68.50`, `dangduc@Dangs-MacBook-Pro-2.local`). Vercel yêu cầu email khớp tài khoản GitHub.

**Đã sửa vĩnh viễn trên máy (03/08/2026):**
```bash
git config --global user.email "ceo@racejungle.com"
git config --global user.name  "Race Jungle"
```
**Kiểm trước mỗi lần lưu (commit)** (nếu máy được cài lại hoặc dùng máy khác):
```bash
git config --global user.email     # phải ra ceo@racejungle.com
git log -1 --format="%ae"         # email của commit vừa tạo
```
Lần lưu đã tạo với email sai thì bản deploy sẽ BỊ CHẶN — phải lưu lại (`git commit --amend --reset-author` cho lần lưu cuối, hoặc tạo lần lưu mới) rồi đẩy lên.

## 1. Kho lạc hậu vì deploy bằng dòng lệnh (skypaths, 07/2026)
Deploy 3 lần liên tiếp bằng `vercel --prod` mà không lưu → kho GitHub không còn là bản đang chạy, không ai biết bản chạy thật sinh từ mã nguồn nào. **Luật ra đời từ đây: Git là kênh deploy duy nhất; sửa gấp bằng dòng lệnh phải lưu bù ngay.**

## 2. Ảnh 404 + bộ nhớ đệm giữ cứng (ultratrail.vn, 13/07/2026)
Deploy đè nhiều lần → có lúc ảnh 404 (bản dựng dang dở) → Safari iOS **giữ cứng trong bộ nhớ đệm** cả HTML cũ lẫn ảnh 404 → khách vẫn thấy ảnh vỡ dù máy chủ đã đúng. Thêm `?v=N` **KHÔNG cứu được** vì máy khách giữ HTML cũ (đường dẫn chưa có `?v`). Khách không biết cách tải lại hẳn trang.
**Cách chữa đang dùng:** nhúng ảnh base64 vào HTML (`inline_build.py`) + `vercel.json` đặt tiêu đề phản hồi `Cache-Control: no-store, must-revalidate`.
```json
{ "headers": [ { "source": "/(.*)", "headers": [ { "key": "Cache-Control", "value": "no-store, must-revalidate" } ] } ] }
```
**⚠️ ĐÁNH ĐỔI phải biết:** base64 làm ảnh phình +33% và **không lưu đệm riêng được** → mỗi lượt xem tải lại toàn bộ trang. Đo 03/08/2026: trang chủ partner 23.8 MB/lượt, `/hagiang` 6.21 MB, `/caobang` 4.33 MB. Đây là nguyên nhân gói Vercel Hobby chạm 90.98/100 GB. **Trước khi deploy trang > 3 MB phải báo CEO dung lượng.** Xem bộ nhớ `project-rj-vercel-bandwidth-risk`.

## 3. Vercel Web Analytics trả 404
Đường dẫn `/_vercel/insights/script.js` **chỉ tồn tại ở bản deploy tạo SAU khi bật** Analytics. Bật sau khi deploy thì đường dẫn đó trả 404 tới khi deploy lại.
**Thứ tự đúng:** dự án → Analytics → Enable (chọn gói Hobby, miễn phí) → **rồi mới Redeploy** → kiểm `fetch('/_vercel/insights/script.js')` = 200.

## 4. Kho trống không tải tệp lên được
GitHub không cho tải lên kho chưa có lần lưu nào. Tạo `README.md` trước (`github.com/…/new/main`) để khởi tạo nhánh `main`, rồi mới tải lên.

## 4b. Tài liệu nội bộ bị đưa ra CÔNG KHAI (gặp 03/08/2026)
Lưu `CHANGELOG.md` vào kho BẢN DỰNG → Vercel đưa nó ra: `skypaths.vn/CHANGELOG.md` trả **200**, ai cũng đọc được lịch sử deploy nội bộ.
**Chữa:** thêm `.vercelignore` chứa `*.md` — tệp vẫn ở Git, không lên bản deploy. Kiểm lại phải ra **404**.
**Cũng vậy với bản cũ:** đừng để thư mục `Old …/` trong kho BẢN DỰNG (Vercel đưa ra luôn). Bản cũ giữ ở kho NGUỒN.

## 4c. Redis không kiểm được từ máy → dùng đường dẫn API chẩn đoán
`vercel env pull` **che giá trị nhạy cảm** (ghi `"[SENSITIVE]"`), và `REDIS_URL` không có trong `.env.local` → không kết nối được từ máy.
**Chữa (đã làm 03/08):** thêm `/health?redis=1` vào trợ lý trò chuyện tự động — ghi khoá `rj:healthcheck:<ts>` sống 60 giây rồi đọc lại, trả `"redis": "OK (write+read)"`. Đây là cách kiểm Redis đúng từ nay.
Cách gián tiếp khác: đọc **nhật ký chạy của bản chạy thật** (`get_runtime_logs`) — `/upsale` in `errors:[]` nghĩa là mốc đánh dấu trong Redis đang chạy.

## 5. Một tên miền chỉ thuộc một dự án Vercel
Thêm tên miền đang ở dự án khác → Vercel hiện hộp **"Move Domain"**, phải xác nhận. Hệ quả hiện tại: dự án `skypaths` và `deploy` cùng hiện `skypaths.vn` nhưng chỉ `deploy` thực sự sở hữu → dự án `skypaths` là rác, cần xoá.

## 6. "No Production Deployment" mà tên miền vẫn sống
Dự án `deploy` hiển thị vậy nhưng skypaths.vn vẫn trả 307 → `/fansipan` → 200. Trạng thái bất thường: tên miền gắn thẳng tới một bản deploy cụ thể chứ không gắn theo bản chạy thật. **Sẽ gây rắc rối khi nối Git** — xử lý cùng lúc dọn dự án trùng, và hỏi CEO bản nào là bản chạy thật trước khi deploy.

## 7. PDF hồ sơ mời tài trợ bị lật ảnh trên macOS (ca PAO)
Chức năng in ra PDF của Chrome nhúng ảnh với ma trận biến đổi âm → **ứng dụng Preview của Apple lật ngược ảnh** (poppler hiển thị đúng). Không giao thẳng PDF do Chrome in. Phải chuyển thành PDF ảnh phẳng: `pdftoppm -jpeg -r 170` → `img2pdf`. Kiểm bằng cách dựng ảnh lại vài trang và XEM. Đây là việc của skill `sky-ho-so-tai-tro` (xuất bản in), không phải deploy web.

## 8. Ứng dụng Preview của macOS giữ PDF cũ trong bộ nhớ RAM
Ghi đè PDF đang mở trong Preview → Preview vẫn hiện bản cũ. Đổi tên tệp, hoặc dặn CEO bấm Cmd+Q rồi mở lại.

## 9. Khung nhúng YouTube trắng khi in PDF
Script dựng hồ sơ mời tài trợ tự chèn `<img class="ytfallback">` (ảnh `artalbum` hoặc `hero`): bản web hiện khung nhúng, bản in hiện ảnh. → thư mục tư liệu phải có khoá `artalbum`.

## 10. Chế độ tự động chặn tạo kho công khai
Không tự quyết để kho công khai hay riêng tư. **Mọi kho Race Jungle là riêng tư** (CEO chốt 02/08/2026).
