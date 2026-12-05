# ⚠️ ĐÃ TÁCH — tệp này chia làm hai

Từ **03/08/2026**, nội dung cũ của `deploy.md` được tách:

| Nội dung | Chuyển đến |
|---|---|
| **Xuất PDF in ấn** (Chrome chạy ngầm → pdftoppm → img2pdf, lỗi Preview lật ảnh, ảnh dự phòng cho khung nhúng YouTube) | `references/print-pdf.md` — **vẫn thuộc skill này** |
| **Deploy web** lên partner.racejungle.com (trước đây `npx vercel deploy --prod`) | skill **`deploy-git-to-vercel`** |

## Deploy giờ làm thế nào
Skill này chỉ **đặt HTML đã dựng vào mã đường dẫn** rồi bàn giao:
```
…/RJ Sponsor/_Partner Web (partner.racejungle.com)/public/rj-<năm>-<nhãn>-<6số>/index.html
```
Rồi gọi `deploy-git-to-vercel` với: đường dẫn thư mục · kho `racejungle/rj-partner-web` · dự án Vercel `partner` · danh sách thay đổi · dung lượng tệp · đề xuất phiên bản `vN.M`.

`deploy-git-to-vercel` lo 3 cổng: **Tổng giám đốc soát trên máy → Tổng giám đốc chốt phiên bản → đẩy lên Git → kiểm**.

## Vì sao bỏ dòng lệnh Vercel
Tổng giám đốc chốt 03/08/2026: mọi bản đưa lên chạy thật (sản phẩm, ứng dụng, trang web, HTML, landing page, trợ lý trò chuyện) phải qua một cổng duy nhất, có soát trên máy và chốt phiên bản trước. Deploy thẳng bằng dòng lệnh đã làm kho `skypaths` lạc hậu so với bản chạy thật — không ai biết bản đang chạy sinh từ mã nguồn nào.

**Luật quan trọng nhất:** đã đồng ý deploy nhưng **chưa chốt số phiên bản thì vẫn chưa được deploy** — chỉ được đẩy lên Git.

## Vẫn giữ nguyên (không đổi)
- Mã đường dẫn bí mật `rj-<năm>-<nhãn>-<6 số>`, **chặn máy tìm kiếm** (`<meta name="robots" content="noindex, nofollow">`).
- HTML tự chứa đủ: ảnh sự kiện base64, ảnh sản phẩm qua đường dẫn không gửi nguồn giới thiệu (no-referrer), phông chữ Google qua `<link>`.
- Kiểm sau deploy: mở đường dẫn bằng Chrome **thẻ MỚI** (trang nặng base64 làm thẻ cũ đơ) + chụp màn hình trang đầu và trang báo giá; kiểm logo không vỡ/méo, ảnh tải được, báo giá đúng, không sót tên nhãn hàng mẫu. → `deploy-git-to-vercel` thực hiện.

> Bản gốc tệp này lưu tại `Old skill/pre-rj-deploy-20260803/rj-sponsor-proposal_references_deploy.md`.
