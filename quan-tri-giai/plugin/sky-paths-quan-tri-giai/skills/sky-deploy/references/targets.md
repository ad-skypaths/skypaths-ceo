# Bảng đích deploy Race Jungle — thư mục trên máy ↔ kho ↔ dự án Vercel ↔ tên miền

> **Cập nhật 03/08/2026 (sau đợt rà soát + dọn).** Đây là NGUỒN DUY NHẤT để tra đích deploy. Artifact chưa có trong bảng → HỎI CEO rồi bổ sung, không đoán.
> Đường dẫn gốc trên máy: `/Users/dangduc/Documents/Claude/Projects/`
> **Vercel còn đúng 7 dự án** (đã xoá `skypaths` trùng, `runbrief`, `runbrief-preview-20260714`). Dự án `deploy` **đã đổi tên → `skypaths`**.
> **Mọi kho đều có `CHANGELOG.md` + thẻ phiên bản.** Kho BẢN DỰNG có `.vercelignore` chặn `*.md` khỏi bị đưa ra công khai.

## A. Đang chạy thật

| Artifact | Thư mục trên máy (nguồn bản dựng) | Kho GitHub | Dự án Vercel | Tên miền | Kênh deploy |
|---|---|---|---|---|---|
| Landing page UTCB + UTHG | `RJ Product/ULTRATRAIL-VN-WEB/` | `racejungle/ultratrail` (bản dựng, **v1.0**)<br>`racejungle/rj-ultratrail-builder` (nguồn, **v1.0**) | `ultratrail` | **ultratrail.vn** + `/caobang` + `/hagiang` | ✅ Git |
| Landing page CPJP + CTJP | `RJ Product/Junglepaths-web/` | `racejungle/junglepaths` (bản dựng, **v1.0**)<br>`racejungle/rj-junglepaths-builder` (nguồn, **v1.0**) | `junglepaths` | **junglepaths.com** + `/cucphuong` + `/cattien` | ✅ Git |
| Landing page FSP Camp | `RJ Product/08-2026-FSP-CAMP/Landing page/` | `racejungle/skypaths` (bản dựng, **v1.1** — đã đồng bộ ngược từ bản chạy thật)<br>`racejungle/rj-skypaths-source` (nguồn, **v1.0**) | **`skypaths`** (tên mới, trước là `deploy`) | **skypaths.vn** → `/fansipan` | ✅ Git |
| Kizuna Ekiden 2027 | `RJ Sponsor/(2027) Kizuna Ekiden/kizunaekiden/` | `racejungle/kizunaekiden` (**v1.0**) | `kizunaekiden` | **kizunaekiden.com** + `/sponsor` | ✅ Git |
| Hồ sơ mời tài trợ | `RJ Sponsor/_Partner Web (partner.racejungle.com)/` | `racejungle/rj-partner-web` (**v1.1**) | `partner` | **partner.racejungle.com** + đuôi đường dẫn bí mật | ✅ Git |
| Bảng theo dõi ERP | `RJ ERP (WORK)/` | `racejungle/rj-erp-work` (**v1.0**) | `work` | **work.racejungle.com** | ✅ Git |
| Trợ lý trò chuyện tự động + /upsale + /pushdealer | `RJ Chatbot/` | `racejungle/rj-chatbot` (**v1.1**) | `rj-chatbot` | **chat.racejungle.com** + chat.junglepaths.com | ✅ Git |

## B. Chưa chạy thật (CEO gác lại 03/08)

| Artifact | Thư mục trên máy | Kho | Ghi chú |
|---|---|---|---|
| RunBrief | `RunBrief/` | ~~`racejungle/runbrief`~~ | **CEO quyết định KHÔNG làm bây giờ.** Dự án Vercel đã xoá; kho GitHub rỗng, chờ xoá (thiếu phạm vi `delete_repo`). Mã nguồn còn nguyên trên máy, 5 bản trang web chưa chọn bản chuẩn |
| Bảng theo dõi vận hành | `RJ Back Office/rj-ops-dashboard/` | — | chưa deploy, chưa có kho |
| Bộ dựng quảng cáo | `RJ_MKT_Intl_Ads/` | — | ảnh quảng cáo đặt tại `ultratrail.vn/ads/utcb/` (trong kho `ultratrail`) |
| Skill RJ | `RJ AI Skill/` | `racejungle/rj-ai-skills` (**v1.1**) | không deploy trang web, chỉ lưu phiên bản bằng Git |

## Ghi chú quan trọng

**1. skypaths.vn — ĐÃ XỬ LÝ XONG 03/08.** Trước đó: kho lạc hậu (3 lần deploy bằng dòng lệnh 11–14/07 không lưu bù) + có dự án `skypaths` trùng tên. Đã làm: xác định bản đang chạy bằng mã băm kiểm tra → **`fansipan_20260715_v4_coming_later`** (trang "Coming Later" 3.2 KB, chặn máy tìm kiếm — KHÔNG phải landing page bán vé đầy đủ) → đồng bộ ngược vào kho `skypaths` v1.0/v1.1 → xoá dự án trùng → đổi tên `deploy` → `skypaths`. Nay kho khớp bản chạy thật 100% (`c9a9d71e810b`) và deploy qua Git chạy đúng.
Bản landing page đầy đủ cũ giữ ở kho NGUỒN `rj-skypaths-source` (mã băm `303eee20d07c`), **không** để trong kho bản dựng (Vercel sẽ đưa ra công khai).
Cấu trúc đang chạy: `/` → 307 → `/fansipan` (200). `/fansipan/` có dấu gạch chéo cuối → 404.

**2. Kho NGUỒN ≠ kho BẢN DỰNG.** Kho tên trần (`ultratrail`, `junglepaths`, `skypaths`) chứa bản đã dựng mà Vercel deploy. Kho `*-builder` / `*-source` chứa script Python dựng trang + tư liệu gốc. Sửa nội dung thì sửa ở kho nguồn → dựng → deploy kho bản dựng. **Cả hai đều phải lưu (commit)** cho mỗi lần đưa lên chạy thật.

**3. Vercel: 1 tên miền chỉ thuộc 1 dự án.** Muốn chuyển tên miền sang dự án khác: dự án đích → Settings → Domains → Add → hộp "Move Domain" → xác nhận.
**Cách tra CHẮC CHẮN tên miền thuộc dự án nào:** mở `vercel.com/<team>/~/domains/<domain>` → mục **"Connected Projects"**. ĐỪNG tin danh sách `alias` trong API `get_project`/`get_deployment` — nhiều dự án cùng liệt kê một tên miền dù chỉ một dự án thực sở hữu (đã nhầm 03/08). Cũng đừng so mã băm qua đường dẫn `*-<hash>.vercel.app` của bản deploy — luật chuyển hướng nội bộ khác nhau nên ra kết quả lệch.

**6. `.vercelignore` — chặn tài liệu nội bộ bị đưa ra công khai.** Tệp `.md` trong kho BẢN DỰNG sẽ bị Vercel đưa ra (đã thấy `skypaths.vn/CHANGELOG.md` trả 200). Mọi kho bản dựng phải có `.vercelignore` chứa `*.md`. Tệp vẫn ở Git, chỉ không lên bản deploy. Kiểm sau deploy: `curl -o /dev/null -w "%{http_code}" https://<domain>/CHANGELOG.md` phải ra **404**.

**7. Lệnh Vercel hay dùng ở dòng lệnh (chạy trên máy chạy lệnh).** Xoá dự án: `printf "y\n" | npx vercel project rm <ten> --scope ceo-2818s-projects` (không có `--yes`, phải dẫn chữ `y` vào). Đổi tên: `npx vercel project rename <cũ> <mới> --scope …`. Liệt kê: `npx vercel project ls --scope …`. Xem biến môi trường: `npx vercel env ls production` (trong thư mục đã nối với dự án).

**4. Bản ghi tên miền (DNS) (PA Vietnam, CEO tự đăng nhập).** `@` A `216.198.79.1` · `www` CNAME `cname.vercel-dns.com.` (IP cũ `76.76.21.21` vẫn chạy). Sau khi lưu, 5–30 phút Vercel tự cấp chứng chỉ bảo mật (SSL).

**5. Nhóm Vercel:** `ceo-2818s-projects` (`team_vL3Xc2PCbVCNftEo0fVBRifH`), gói **Hobby**. Băng thông là rủi ro thật — xem bộ nhớ `project-rj-vercel-bandwidth-risk` trước khi deploy trang nặng.
