# Cổng ③ — Git → Vercel deploy

Chạy trên **MÁY HOST** (Desktop Commander `start_process`, shell zsh). `gh` đã login sẵn account `racejungle` — không cần token, không nhập mật khẩu.

## Kiểm tra 0 — email git (nếu sai, Vercel CHẶN deployment)
```bash
git config --global user.email          # phải là ceo@racejungle.com
```
Nếu rỗng hoặc khác → set lại trước khi commit:
```bash
git config --global user.email "ceo@racejungle.com"
git config --global user.name  "Race Jungle"
```
Đã gặp thật 03/08/2026: commit với email hostname (`dangduc@Dangs-MacBook-Pro-2.local`) → deployment **BLOCKED**. Xem `troubleshooting.md` mục 0.

## Kiểm tra 0b — CÓ SESSION KHÁC ĐANG LÀM CÙNG REPO? (BẮT BUỘC, CEO chốt 03/08/2026)
Nhiều session Cowork chạy song song trên cùng máy, cùng repo. **Luôn `git fetch` và soi commit lạ trước khi commit/deploy:**
```bash
git fetch -q origin
git log --oneline -5 origin/main        # có commit nào không phải của mình?
git log --oneline main..origin/main     # remote đi trước local?
git status --short                      # có file thay đổi mình không tạo?
```
**Thấy commit hoặc thay đổi không phải của mình → DỪNG, báo CEO, hỏi trước khi đụng.** Đã gặp thật 03/08/2026: một session khác dựng proposal TEELA + tự nối Vercel↔Git cho `partner`, task này không biết → suýt ghi đè.

Nếu remote đi trước: `git pull --rebase origin main` rồi soát lại, đừng force push.

## Deploy một bản đã chốt version
```bash
cd "/Users/dangduc/Documents/Claude/Projects/<folder>"
git status --short                      # soát trước: chỉ có thay đổi mình biết
git add -A
git commit -m "v1.3: cập nhật giá Early Bird + 3 ảnh gallery"
git tag -a v1.3 -m "Cập nhật giá Early Bird + 3 ảnh gallery"
git push origin main --follow-tags
```
Vercel git-connected tự build. Theo dõi: `gh api repos/racejungle/<repo>/commits/main --jq .sha` rồi kiểm Vercel deployments.

**Nhớ commit CẢ repo nguồn** nếu artifact có cặp nguồn/build (ultratrail, junglepaths, skypaths) — xem `targets.md` ghi chú 2.

## Soát trước khi commit — BẮT BUỘC
```bash
git diff --cached --name-only | grep -iE "secret|token|\.env|_sa\.json|sa-key|\.pem$|\.key$" | grep -v "\.example$"
```
Có kết quả → **DỪNG**, thêm vào `.gitignore`, `git reset`, làm lại. `.gitignore` chuẩn mọi repo RJ:
```
node_modules/
.next/
.vercel
.DS_Store
.env
.env.*
!.env.example
*secret*.json
*_sa.json
sa-key.json
*token_cache*.json
cron_secret*.txt
*.pem
*.key
*.zip
*.bak*
```

## Nối Vercel ↔ repo (làm 1 lần cho mỗi project)
Qua Chrome (Vercel UI): project → **Settings → Git → Connect Git Repository** → GitHub → chọn repo → **Connect**. Production branch = `main`.
- Sau khi nối, deploy đầu tiên cần **1 commit** để trigger (hoặc Deployments → Redeploy).
- **Kiểm ngay sau khi nối:** domain production vẫn trỏ đúng, trang vẫn đúng nội dung. Nối Git có thể tạo deployment mới ghi đè bản CLI đang chạy → nếu repo lạc hậu so với production thì **push bản production lên repo TRƯỚC khi nối**.
- Đang chờ CEO duyệt nối cho: `rj-chatbot`, `partner`, `work`, `kizunaekiden`.

## Nối folder mới (chưa có .git)
```bash
cd "/Users/dangduc/Documents/Claude/Projects/<folder>"
# 1. viết .gitignore theo mẫu trên TRƯỚC
git init -q -b main
git add -A
git diff --cached --name-only | grep -iE "secret|token|\.env|_sa\.json" | grep -v "\.example$"   # phải rỗng
git commit -q -m "Initial: <mô tả>"
gh repo create racejungle/<ten-repo> --private --source=. --remote=origin --push \
  --description "<mô tả> — <domain> (Vercel: <project>)"
```
Repo **luôn private** (CEO chốt). Sau đó bổ sung dòng mới vào `targets.md`.

## Verify sau deploy
```bash
curl -s -o /dev/null -w "code=%{http_code} size=%{size_download}\n" -L -m 40 "https://<domain>/"
```
+ mở Chrome tab MỚI, chụp, đối chiếu bản CEO đã duyệt. Landing thì kiểm tracking (Pixel + Vercel Web Analytics endpoint 200).

## Rollback
Vercel → project → Deployments → chọn deployment của version cũ → **⋯ → Promote to Production**. Rồi làm Git khớp lại:
```bash
git revert <sha-bản-lỗi>      # hoặc commit mới ghi rõ đã rollback về vN.M
git push origin main
```
Ghi vào `CHANGELOG.md`: đã rollback từ vN.M về vX.Y, lý do.

## Hotfix (ngoại lệ)
Chỉ khi production sai nghiêm trọng + CEO yêu cầu gấp. Được deploy nhanh, **nhưng phải commit + tag bù ngay sau đó** với ghi chú `hotfix`. Bài học: repo `skypaths` lạc hậu vì 3 lần CLI-deploy tháng 7/2026 không commit bù → mất dấu source của production.
