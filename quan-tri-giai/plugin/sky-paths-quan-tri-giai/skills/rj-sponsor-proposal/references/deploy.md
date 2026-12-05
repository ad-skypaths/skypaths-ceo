# ⚠️ ĐÃ TÁCH — file này chia làm hai

Từ **03/08/2026**, nội dung cũ của `deploy.md` được tách:

| Nội dung | Chuyển đến |
|---|---|
| **Xuất PDF in ấn** (Chrome headless → pdftoppm → img2pdf, lỗi Preview lật ảnh, fallback iframe YouTube) | `references/print-pdf.md` — **vẫn thuộc skill này** |
| **Deploy web** lên partner.racejungle.com (trước đây `npx vercel deploy --prod`) | skill **`deploy-git-to-vercel`** |

## Deploy giờ làm thế nào
Skill này chỉ **đặt HTML build vào slug** rồi bàn giao:
```
…/RJ Sponsor/_Partner Web (partner.racejungle.com)/public/rj-<năm>-<nhãn>-<6số>/index.html
```
Rồi gọi `deploy-git-to-vercel` với: đường dẫn slug · repo `racejungle/rj-partner-web` · Vercel project `partner` · danh sách thay đổi · dung lượng file · đề xuất version `vN.M`.

`deploy-git-to-vercel` lo 3 cổng: **CEO review local → CEO chốt version → Git push → verify**.

## Vì sao bỏ Vercel CLI
CEO chốt 03/08/2026: mọi bản golive (product, app, web, HTML, landing, chatbot) phải qua một cổng duy nhất, có review local và chốt version trước. CLI-deploy trực tiếp đã làm repo `skypaths` lạc hậu so với production — không ai biết bản đang chạy sinh từ source nào.

**Luật quan trọng nhất:** đã đồng ý deploy nhưng **chưa chốt số version thì vẫn chưa được deploy** — chỉ được push lên Git.

## Vẫn giữ nguyên (không đổi)
- Slug bí mật `rj-<năm>-<nhãn>-<6 số>`, **noindex** (`<meta name="robots" content="noindex, nofollow">`).
- HTML self-contained: ảnh sự kiện base64, ảnh sản phẩm URL no-referrer, fonts Google qua `<link>`.
- Verify sau deploy: mở slug bằng Chrome **tab MỚI** (trang nặng base64 làm tab cũ đơ) + screenshot hero và trang offer; kiểm logo không vỡ/méo, ảnh load, offer đúng, không sót tên brand mẫu. → `deploy-git-to-vercel` thực hiện.

> Bản gốc file này lưu tại `Old skill/pre-rj-deploy-20260803/rj-sponsor-proposal_references_deploy.md`.
