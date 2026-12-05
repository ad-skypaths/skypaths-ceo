# Bảng đích deploy RJ — folder local ↔ repo ↔ Vercel project ↔ domain

> **Cập nhật 03/08/2026 (sau đợt rà soát + dọn).** Đây là NGUỒN DUY NHẤT để tra đích deploy. Artifact chưa có trong bảng → HỎI CEO rồi bổ sung, không đoán.
> Base path local: `/Users/dangduc/Documents/Claude/Projects/`
> **Vercel còn đúng 7 project** (đã xoá `skypaths` trùng, `runbrief`, `runbrief-preview-20260714`). Project `deploy` **đã đổi tên → `skypaths`**.
> **Mọi repo đều có `CHANGELOG.md` + tag version.** Repo BUILD có `.vercelignore` chặn `*.md` khỏi bị serve public.

## A. Đang chạy production

| Artifact | Folder local (nguồn build) | Repo GitHub | Vercel project | Domain | Kênh deploy |
|---|---|---|---|---|---|
| Landing UTCB + UTHG | `RJ Product/ULTRATRAIL-VN-WEB/` | `racejungle/ultratrail` (build, **v1.0**)<br>`racejungle/rj-ultratrail-builder` (nguồn, **v1.0**) | `ultratrail` | **ultratrail.vn** + `/caobang` + `/hagiang` | ✅ Git |
| Landing CPJP + CTJP | `RJ Product/Junglepaths-web/` | `racejungle/junglepaths` (build, **v1.0**)<br>`racejungle/rj-junglepaths-builder` (nguồn, **v1.0**) | `junglepaths` | **junglepaths.com** + `/cucphuong` + `/cattien` | ✅ Git |
| Landing FSP Camp | `RJ Product/08-2026-FSP-CAMP/Landing page/` | `racejungle/skypaths` (build, **v1.1** — đã đồng bộ ngược từ production)<br>`racejungle/rj-skypaths-source` (nguồn, **v1.0**) | **`skypaths`** (tên mới, trước là `deploy`) | **skypaths.vn** → `/fansipan` | ✅ Git |
| Kizuna Ekiden 2027 | `RJ Sponsor/(2027) Kizuna Ekiden/kizunaekiden/` | `racejungle/kizunaekiden` (**v1.0**) | `kizunaekiden` | **kizunaekiden.com** + `/sponsor` | ✅ Git |
| Proposal tài trợ | `RJ Sponsor/_Partner Web (partner.racejungle.com)/` | `racejungle/rj-partner-web` (**v1.1**) | `partner` | **partner.racejungle.com** + slug bí mật | ✅ Git |
| ERP Dashboard | `RJ ERP (WORK)/` | `racejungle/rj-erp-work` (**v1.0**) | `work` | **work.racejungle.com** | ✅ Git |
| Chatbot + /upsale + /pushdealer | `RJ Chatbot/` | `racejungle/rj-chatbot` (**v1.1**) | `rj-chatbot` | **chat.racejungle.com** + chat.junglepaths.com | ✅ Git |

## B. Chưa production (CEO gác lại 03/08)

| Artifact | Folder local | Repo | Ghi chú |
|---|---|---|---|
| RunBrief | `RunBrief/` | ~~`racejungle/runbrief`~~ | **CEO quyết định KHÔNG làm bây giờ.** Vercel project đã xoá; repo GitHub rỗng, chờ xoá (thiếu scope `delete_repo`). Code còn nguyên trên máy, 5 bản website chưa chọn bản chuẩn |
| Ops Dashboard | `RJ Back Office/rj-ops-dashboard/` | — | chưa deploy, chưa có repo |
| Ads builder | `RJ_MKT_Intl_Ads/` | — | ảnh ads host tại `ultratrail.vn/ads/utcb/` (trong repo `ultratrail`) |
| Skill RJ | `RJ AI Skill/` | `racejungle/rj-ai-skills` (**v1.1**) | không deploy web, chỉ version bằng Git |

## Ghi chú quan trọng

**1. skypaths.vn — ĐÃ XỬ LÝ XONG 03/08.** Trước đó: repo lạc hậu (3 lần CLI-deploy 11–14/07 không commit bù) + có project `skypaths` trùng tên. Đã làm: xác định bản đang live bằng checksum → **`fansipan_20260715_v4_coming_later`** (trang "Coming Later" 3.2 KB, noindex — KHÔNG phải landing bán vé đầy đủ) → đồng bộ ngược vào repo `skypaths` v1.0/v1.1 → xoá project trùng → đổi tên `deploy` → `skypaths`. Nay repo khớp production 100% (`c9a9d71e810b`) và Git-deploy chạy đúng.
Bản landing đầy đủ cũ giữ ở repo NGUỒN `rj-skypaths-source` (checksum `303eee20d07c`), **không** để trong repo build (Vercel sẽ serve public).
Cấu trúc live: `/` → 307 → `/fansipan` (200). `/fansipan/` có slash → 404.

**2. Repo NGUỒN ≠ repo BUILD.** Repo trần (`ultratrail`, `junglepaths`, `skypaths`) chứa bản đã build mà Vercel deploy. Repo `*-builder` / `*-source` chứa builder Python + asset gốc. Sửa nội dung thì sửa ở repo nguồn → build → deploy repo build. **Cả hai đều phải commit** cho mỗi golive.

**3. Vercel: 1 domain chỉ thuộc 1 project.** Muốn chuyển domain sang project khác: project đích → Settings → Domains → Add → hộp "Move Domain" → xác nhận.
**Cách tra CHẮC CHẮN domain thuộc project nào:** mở `vercel.com/<team>/~/domains/<domain>` → mục **"Connected Projects"**. ĐỪNG tin danh sách `alias` trong API `get_project`/`get_deployment` — nhiều project cùng list một domain dù chỉ một project thực sở hữu (đã nhầm 03/08). Cũng đừng so checksum qua URL `*-<hash>.vercel.app` của deployment — rewrite khác nhau nên ra kết quả lệch.

**6. `.vercelignore` — chặn tài liệu nội bộ bị serve public.** File `.md` trong repo BUILD sẽ được Vercel serve (đã thấy `skypaths.vn/CHANGELOG.md` trả 200). Mọi repo build phải có `.vercelignore` chứa `*.md`. File vẫn ở Git, chỉ không lên deployment. Kiểm sau deploy: `curl -o /dev/null -w "%{http_code}" https://<domain>/CHANGELOG.md` phải ra **404**.

**7. Lệnh Vercel CLI hay dùng (chạy trên máy host).** Xoá project: `printf "y\n" | npx vercel project rm <ten> --scope ceo-2818s-projects` (không có `--yes`, phải pipe `y`). Đổi tên: `npx vercel project rename <cũ> <mới> --scope …`. Liệt kê: `npx vercel project ls --scope …`. Xem env: `npx vercel env ls production` (trong folder đã link).

**4. DNS (PA Vietnam, CEO tự đăng nhập).** `@` A `216.198.79.1` · `www` CNAME `cname.vercel-dns.com.` (IP cũ `76.76.21.21` vẫn chạy). Sau khi lưu, 5–30' Vercel tự cấp SSL.

**5. Vercel team:** `ceo-2818s-projects` (`team_vL3Xc2PCbVCNftEo0fVBRifH`), plan **Hobby**. Băng thông là rủi ro thật — xem memory `project-rj-vercel-bandwidth-risk` trước khi deploy trang nặng.
