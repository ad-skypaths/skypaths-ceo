# Bẫy deploy đã gặp thật — đọc để khỏi lặp

## 0. 🔴 Deployment BLOCKED vì email commit không hợp lệ (03/08/2026 — gặp ngay lần nối Git đầu tiên)
Vercel **chặn** deployment với thông báo:
> *"The deployment was blocked because the commit author email (dangduc@Dangs-MacBook-Pro-2.local) is not valid. Ensure your git email matches your GitHub account."*

**Nguyên nhân:** máy CEO chưa set `git config --global user.email` → git tự sinh email theo hostname (`dangduc@192.168.68.50`, `dangduc@Dangs-MacBook-Pro-2.local`). Vercel yêu cầu email khớp account GitHub.

**Đã fix vĩnh viễn trên máy (03/08/2026):**
```bash
git config --global user.email "ceo@racejungle.com"
git config --global user.name  "Race Jungle"
```
**Kiểm trước mỗi lần commit** (nếu máy được cài lại hoặc dùng máy khác):
```bash
git config --global user.email     # phải ra ceo@racejungle.com
git log -1 --format="%ae"         # email của commit vừa tạo
```
Commit đã tạo với email sai thì deployment sẽ BLOCKED — phải commit lại (`git commit --amend --reset-author` cho commit cuối, hoặc tạo commit mới) rồi push.

## 1. Repo lạc hậu vì CLI-deploy (skypaths, 07/2026)
Deploy 3 lần liên tiếp bằng `vercel --prod` mà không commit → repo GitHub không còn là bản đang chạy, không ai biết production sinh từ source nào. **Luật ra đời từ đây: Git là kênh deploy duy nhất; hotfix CLI phải commit bù ngay.**

## 2. Ảnh 404 + cache cứng (ultratrail.vn, 13/07/2026)
Deploy đè nhiều lần → có lúc ảnh 404 (build dang dở) → Safari iOS **cache cứng** cả HTML cũ lẫn 404 ảnh → khách vẫn thấy ảnh vỡ dù server đã đúng. Thêm `?v=N` **KHÔNG cứu được** vì máy khách giữ HTML cũ (URL chưa có `?v`). Khách không biết hard-refresh.
**Cách chữa đang dùng:** nhúng ảnh base64 vào HTML (`inline_build.py`) + `vercel.json` header `Cache-Control: no-store, must-revalidate`.
```json
{ "headers": [ { "source": "/(.*)", "headers": [ { "key": "Cache-Control", "value": "no-store, must-revalidate" } ] } ] }
```
**⚠️ ĐÁNH ĐỔI phải biết:** base64 làm ảnh phình +33% và **không cache riêng được** → mỗi lượt xem tải lại toàn bộ trang. Đo 03/08/2026: partner homepage 23.8 MB/lượt, `/hagiang` 6.21 MB, `/caobang` 4.33 MB. Đây là nguyên nhân Vercel Hobby chạm 90.98/100 GB. **Trước khi deploy trang > 3 MB phải báo CEO dung lượng.** Xem memory `project-rj-vercel-bandwidth-risk`.

## 3. Vercel Web Analytics trả 404
Route `/_vercel/insights/script.js` **chỉ tồn tại ở deployment tạo SAU khi bật** Analytics. Bật sau khi deploy thì endpoint 404 tới khi redeploy.
**Thứ tự đúng:** project → Analytics → Enable (chọn gói Hobby, miễn phí) → **rồi mới Redeploy** → verify `fetch('/_vercel/insights/script.js')` = 200.

## 4. Repo trống không upload được file
GitHub không cho upload vào repo chưa có commit nào. Tạo `README.md` trước (`github.com/…/new/main`) để khởi tạo nhánh `main`, rồi mới upload.

## 4b. Tài liệu nội bộ bị serve PUBLIC (gặp 03/08/2026)
Commit `CHANGELOG.md` vào repo BUILD → Vercel serve nó: `skypaths.vn/CHANGELOG.md` trả **200**, ai cũng đọc được lịch sử deploy nội bộ.
**Chữa:** thêm `.vercelignore` chứa `*.md` — file vẫn ở Git, không lên deployment. Kiểm lại phải ra **404**.
**Cũng vậy với bản cũ:** đừng để folder `Old …/` trong repo BUILD (Vercel serve luôn). Bản cũ giữ ở repo NGUỒN.

## 4c. Redis không test được từ máy → dùng endpoint chẩn đoán
`vercel env pull` **che giá trị sensitive** (ghi `"[SENSITIVE]"`), và `REDIS_URL` không có trong `.env.local` → không connect được từ local.
**Chữa (đã làm 03/08):** thêm `/health?redis=1` vào chatbot — ghi key `rj:healthcheck:<ts>` TTL 60s rồi đọc lại, trả `"redis": "OK (write+read)"`. Đây là cách kiểm Redis đúng từ nay.
Cách gián tiếp khác: đọc **runtime log production** (`get_runtime_logs`) — `/upsale` in `errors:[]` nghĩa là watermark Redis chạy.

## 5. Một domain chỉ thuộc một Vercel project
Thêm domain đang ở project khác → Vercel hiện hộp **"Move Domain"**, phải xác nhận. Hệ quả hiện tại: project `skypaths` và `deploy` cùng hiện `skypaths.vn` nhưng chỉ `deploy` thực sự sở hữu → project `skypaths` là rác, cần xoá.

## 6. "No Production Deployment" mà domain vẫn sống
Project `deploy` hiển thị vậy nhưng skypaths.vn vẫn trả 307 → `/fansipan` → 200. Trạng thái bất thường: domain alias tới một deployment cụ thể chứ không phải production alias. **Sẽ gây rắc rối khi nối Git** — xử lý cùng lúc dọn project trùng, và hỏi CEO bản nào là production trước khi deploy.

## 7. PDF proposal bị lật ảnh trên macOS (case PAO)
Chrome print-to-PDF nhúng ảnh với CTM âm → **Apple Preview lật ngược ảnh** (poppler render đúng). Không giao thẳng PDF do Chrome in. Phải rasterize thành PDF ảnh phẳng: `pdftoppm -jpeg -r 170` → `img2pdf`. Verify bằng cách render lại vài trang và XEM. Đây là việc của skill `rj-sponsor-proposal` (xuất bản in), không phải deploy web.

## 8. Preview macOS cache PDF trong RAM
Ghi đè PDF đang mở trong Preview → Preview vẫn hiện bản cũ. Đổi tên file, hoặc dặn CEO Cmd+Q rồi mở lại.

## 9. iframe YouTube trắng khi in PDF
Builder proposal tự chèn `<img class="ytfallback">` (ảnh `artalbum` hoặc `hero`): web hiện iframe, bản in hiện ảnh. → assets phải có key `artalbum`.

## 10. Auto-mode chặn tạo repo public
Không tự quyết visibility. **Mọi repo RJ là private** (CEO chốt 02/08/2026).
