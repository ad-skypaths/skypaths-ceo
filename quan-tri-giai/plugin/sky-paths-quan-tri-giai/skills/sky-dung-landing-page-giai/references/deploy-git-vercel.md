# ⚠️ ĐÃ CHUYỂN — deploy không còn thuộc skill này

Từ **03/08/2026** (chuẩn v7), toàn bộ việc deploy tách khỏi `sky-dung-landing-page-giai` và chuyển sang skill **`deploy-git-to-vercel`** — cổng đưa lên chạy thật duy nhất của Race Jungle.

## Đọc ở đâu
| Cần gì | Đọc |
|---|---|
| Quy trình đưa lên chạy thật 3 cổng | `deploy-git-to-vercel/SKILL.md` |
| Kho / dự án Vercel / tên miền của từng giải | `deploy-git-to-vercel/references/targets.md` |
| Luật phiên bản `vN.M`, nhật ký thay đổi (CHANGELOG), cất vào Old | `deploy-git-to-vercel/references/versioning.md` |
| Cách trình bày bản dựng cho CEO soát | `deploy-git-to-vercel/references/review-local.md` |
| Lệnh git, nối Vercel↔kho, kiểm, quay về bản trước | `deploy-git-to-vercel/references/git-deploy.md` |
| Bẫy đã gặp (bộ nhớ đệm ảnh, Web Analytics 404, tên miền 1 dự án…) | `deploy-git-to-vercel/references/troubleshooting.md` |

## Vì sao tách
CEO chốt 03/08/2026: **mọi bản đưa lên chạy thật — sản phẩm, ứng dụng, web, HTML, landing, chatbot — phải qua một cổng duy nhất**, với 3 cửa bắt buộc: CEO soát trên máy → CEO chốt phiên bản `vN.M` → deploy. Trước đây mỗi skill dựng xong tự deploy theo cách riêng (skill này qua tải lên GitHub bản web, `create-sponsor-proposal` qua Vercel CLI) → không kiểm soát được bản nào đang chạy, và kho `skypaths` đã lạc hậu vì 3 lần deploy bằng CLI không lưu bù.

**Luật quan trọng nhất:** đã đồng ý deploy nhưng **chưa chốt số phiên bản thì vẫn chưa được deploy** — chỉ được đẩy lên Git.

> Bản gốc của tệp này (nội dung deploy cũ) lưu tại `Old skill/pre-rj-deploy-20260803/create-race-homepage_references_deploy-git-vercel.md`.
