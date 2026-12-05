# ⚠️ ĐÃ CHUYỂN — deploy không còn thuộc skill này

Từ **03/08/2026** (chuẩn v7), toàn bộ việc deploy tách khỏi `create-race-homepage` và chuyển sang skill **`deploy-git-to-vercel`** — cổng golive duy nhất của Race Jungle.

## Đọc ở đâu
| Cần gì | Đọc |
|---|---|
| Quy trình golive 3 cổng | `deploy-git-to-vercel/SKILL.md` |
| Repo / Vercel project / domain của từng giải | `deploy-git-to-vercel/references/targets.md` |
| Luật version `vN.M`, CHANGELOG, archive Old | `deploy-git-to-vercel/references/versioning.md` |
| Cách trình bày bản build cho CEO review | `deploy-git-to-vercel/references/review-local.md` |
| Lệnh git, nối Vercel↔repo, verify, rollback | `deploy-git-to-vercel/references/git-deploy.md` |
| Bẫy đã gặp (cache ảnh, Web Analytics 404, domain 1 project…) | `deploy-git-to-vercel/references/troubleshooting.md` |

## Vì sao tách
CEO chốt 03/08/2026: **mọi bản golive — product, app, web, HTML, landing, chatbot — phải qua một cổng duy nhất**, với 3 cửa bắt buộc: CEO review local → CEO chốt version `vN.M` → deploy. Trước đây mỗi skill build tự deploy theo cách riêng (skill này qua GitHub web upload, `create-sponsor-proposal` qua Vercel CLI) → không kiểm soát được bản nào đang chạy, và repo `skypaths` đã lạc hậu vì 3 lần CLI-deploy không commit bù.

**Luật quan trọng nhất:** đã đồng ý deploy nhưng **chưa chốt số version thì vẫn chưa được deploy** — chỉ được push lên Git.

> Bản gốc của file này (nội dung deploy cũ) lưu tại `Old skill/pre-rj-deploy-20260803/create-race-homepage_references_deploy-git-vercel.md`.
