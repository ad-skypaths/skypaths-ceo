---
name: rj-deploy
description: 'CỔNG GOLIVE DUY NHẤT của Race Jungle — đưa MỘT BẢN BUILD lên production qua Git. Dùng skill này BẤT CỨ KHI NÀO muốn deploy / golive / đưa lên web / cập nhật trang đang chạy / phát hành bản mới: landing page bán vé (ultratrail.vn, junglepaths.com, skypaths.vn, kizunaekiden.com), proposal tài trợ (partner.racejungle.com), app & dashboard (work.racejungle.com), chatbot & webhook (chat.racejungle.com), hoặc bất kỳ HTML/app/API nào của RJ. Trigger cả khi người dùng chỉ nói "deploy đi", "cho lên web", "golive", "đẩy bản mới", "cập nhật trang X", "publish", "up lên git", "phát hành version mới", "rollback về bản cũ". Skill này KHÔNG dựng nội dung — nội dung do các skill build tạo ra (create-race-homepage, rj-sponsor-proposal…); skill này lo REVIEW LOCAL → CHỐT VERSION → GIT → DEPLOY → VERIFY, và là nơi duy nhất được phép chạm production.'
---

# rj-deploy — Cổng golive Race Jungle (v1.0)

Mọi bản golive của RJ — product, app, web, HTML, landing page, chatbot — đều đi qua skill này. Các skill build chỉ **dựng ra bản build**; đưa lên production là việc của rj-deploy.

## 3 CỔNG BẮT BUỘC — không được nhảy bước

```
BẢN BUILD  →  ① CEO REVIEW LOCAL  →  ② CEO CHỐT VERSION vN.M  →  ③ DEPLOY
                    (xem trên máy)        (nói rõ số version)       (Git → Vercel)
```

**LUẬT CỨNG:**
1. **Chưa CEO review local → KHÔNG deploy.** Không có ngoại lệ "trang nhỏ", "sửa 1 chữ".
2. **Chưa chốt version → KHÔNG deploy.** Kể cả khi CEO đã nói "deploy đi": nếu chưa có số version mới thì **chỉ được push lên Git**, dừng lại, hỏi số version. Câu chuẩn để hỏi: *"Bản này em đặt v1.3 hay v2.0? Chốt số rồi em deploy."*
3. **Không xoá version cũ.** Bản local cũ chuyển vào `Old <chủ đề>/`. Dung lượng ổ đĩa/Drive tăng là chấp nhận được — CEO đã đồng ý.
4. **Git là kênh deploy duy nhất.** Push `main` → Vercel auto-build. Không `vercel deploy --prod` bằng CLI nữa, trừ hotfix (xem mục Hotfix).

---

## Bước 0 — Xác định đích deploy
Đọc `references/targets.md` để lấy đúng: folder local nguồn ↔ repo GitHub ↔ Vercel project ↔ domain. Nếu artifact chưa có trong bảng → **hỏi CEO** và bổ sung vào bảng, đừng đoán.

Kiểm tra trước khi làm gì:
```bash
cd "<folder local>" && git status --short && git log --oneline -3 && git remote -v
```
Nếu folder **chưa có `.git`** hoặc chưa có remote → xem `references/git-deploy.md` mục "Nối folder mới".
Nếu `git status` cho thấy có thay đổi **không phải do mình vừa tạo** → dừng, hỏi CEO (có thể CEO hoặc đồng nghiệp đã sửa tay).

## Bước 1 — CỔNG ①: CEO review LOCAL
Theo `references/review-local.md`. Cốt lõi:
1. Mở bản build **trên máy CEO** bằng Chrome (`file://…` với HTML tự chứa; `npm run dev` với app Next.js).
2. Chụp **desktop + mobile** (resize 390×844) đưa vào chat.
3. Nêu rõ **những gì thay đổi so với bản đang chạy** — dạng danh sách ngắn, không bắt CEO tự dò.
4. Chờ CEO xác nhận. Nếu CEO yêu cầu sửa → sửa → review lại từ đầu bước này.

## Bước 2 — CỔNG ②: Chốt version vN.M
Theo `references/versioning.md`. Cốt lõi:
- Format **`vN.M`**: **M+1** khi sửa nội dung/chữ/giá/ảnh; **N+1** khi làm lại layout, đổi cấu trúc, thêm/bỏ trang, đổi công nghệ.
- Claude **đề xuất** số version kèm lý do; **CEO chốt**. Không tự quyết.
- Ghi vào `CHANGELOG.md` ở gốc repo: `## vN.M — YYYY-MM-DD` + các dòng thay đổi + ai duyệt.
- Bản local cũ → `Old <chủ đề>/` (tạo folder nếu chưa có), giữ nguyên tên + hậu tố version cũ.

## Bước 3 — CỔNG ③: Git → Deploy
Theo `references/git-deploy.md`. Cốt lõi:
```bash
cd "<folder local>"
git add -A
git commit -m "vN.M: <mô tả ngắn>"
git tag -a vN.M -m "<mô tả>"          # tag = dấu golive, tra lại được bản nào đang chạy
git push origin main --follow-tags
```
Vercel git-connected sẽ tự build. **Nếu chưa nối Vercel↔repo** → nối trước (xem `git-deploy.md`), đừng CLI.

## Bước 4 — Verify sau deploy (bắt buộc)
1. Chờ Vercel `READY`, rồi mở domain production bằng Chrome **tab MỚI**, chụp lại.
2. Đối chiếu với bản CEO đã duyệt ở Cổng ① — phải giống.
3. Với landing: verify tracking `fetch('/_vercel/insights/script.js')` = 200 và `typeof fbq==='function'`.
4. **Đo dung lượng trang** (`curl -s -o /dev/null -w "%{size_download}" -L <url>`) và báo CEO nếu > 3 MB — liên quan trực tiếp rủi ro băng thông Vercel Hobby (memory `project-rj-vercel-bandwidth-risk`).
5. Báo lại: version, commit SHA, URL, dung lượng.

## Hotfix (ngoại lệ duy nhất)
Chỉ khi production đang **sai nghiêm trọng** (sai giá, sai ngày, lộ thông tin) và CEO yêu cầu gấp:
- Được deploy nhanh, nhưng **vẫn phải commit + tag ngay sau đó** (`vN.M+1` với ghi chú `hotfix`).
- Bài học: repo `skypaths` lạc hậu vì 3 lần CLI-deploy liên tiếp không commit bù → không ai biết production sinh từ source nào.

## Rollback
Vercel → project → Deployments → chọn deployment của version cũ → **Promote to Production**. Sau đó `git revert` hoặc tạo commit mới ghi rõ đã rollback về vN.M, để Git khớp với production.

## Bẫy đã gặp — đọc `references/troubleshooting.md`
Tóm: 1 domain chỉ thuộc 1 Vercel project · Web Analytics phải Enable TRƯỚC redeploy · repo trống không upload được (tạo README trước) · ảnh base64 chống lỗi cache nhưng ngốn băng thông · Preview macOS cache PDF trong RAM.

## Điều kiện máy
`gh` đã login sẵn account `racejungle` (keyring, scope `repo`) + `git` + Chrome đã đăng nhập GitHub/Vercel/PA Vietnam. Claude **không bao giờ nhập mật khẩu hay dán token** — dùng `gh` sẵn có trên máy host.
