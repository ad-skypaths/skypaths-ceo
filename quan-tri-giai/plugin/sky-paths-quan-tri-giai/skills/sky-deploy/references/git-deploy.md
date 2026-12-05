# Cổng ③ — Git → deploy lên Vercel

Chạy trên **MÁY CHẠY LỆNH** (Desktop Commander `start_process`, vỏ lệnh zsh). `gh` đã đăng nhập sẵn tài khoản `racejungle` — không cần token, không nhập mật khẩu.

## Kiểm tra 0 — email git (nếu sai, Vercel CHẶN bản deploy)
```bash
git config --global user.email          # phải là ceo@racejungle.com
```
Nếu rỗng hoặc khác → đặt lại trước khi lưu (commit):
```bash
git config --global user.email "ceo@racejungle.com"
git config --global user.name  "Race Jungle"
```
Đã gặp thật 03/08/2026: lưu với email theo tên máy (`dangduc@Dangs-MacBook-Pro-2.local`) → bản deploy **BỊ CHẶN**. Xem `troubleshooting.md` mục 0.

## Kiểm tra 0b — CÓ PHIÊN LÀM VIỆC KHÁC ĐANG LÀM CÙNG KHO? (BẮT BUỘC, CEO chốt 03/08/2026)
Nhiều phiên Cowork chạy song song trên cùng máy, cùng kho. **Luôn `git fetch` và soi lần lưu lạ trước khi lưu/deploy:**
```bash
git fetch -q origin
git log --oneline -5 origin/main        # có commit nào không phải của mình?
git log --oneline main..origin/main     # remote đi trước local?
git status --short                      # có file thay đổi mình không tạo?
```
**Thấy lần lưu hoặc thay đổi không phải của mình → DỪNG, báo CEO, hỏi trước khi đụng.** Đã gặp thật 03/08/2026: một phiên khác dựng hồ sơ mời tài trợ TEELA + tự nối Vercel↔Git cho `partner`, task này không biết → suýt ghi đè.

Nếu kho trên mạng đi trước: `git pull --rebase origin main` rồi soát lại, đừng đẩy đè (force push).

## Deploy một bản đã chốt phiên bản
```bash
cd "/Users/dangduc/Documents/Claude/Projects/<folder>"
git status --short                      # soát trước: chỉ có thay đổi mình biết
git add -A
git commit -m "v1.3: cập nhật giá Early Bird + 3 ảnh gallery"
git tag -a v1.3 -m "Cập nhật giá Early Bird + 3 ảnh gallery"
git push origin main --follow-tags
```
Vercel đã nối Git tự dựng bản. Theo dõi: `gh api repos/racejungle/<repo>/commits/main --jq .sha` rồi kiểm danh sách bản deploy trên Vercel.

**Nhớ lưu (commit) CẢ kho nguồn** nếu artifact có cặp nguồn/bản dựng (ultratrail, junglepaths, skypaths) — xem `targets.md` ghi chú 2.

## Soát trước khi lưu (commit) — BẮT BUỘC
```bash
git diff --cached --name-only | grep -iE "secret|token|\.env|_sa\.json|sa-key|\.pem$|\.key$" | grep -v "\.example$"
```
Có kết quả → **DỪNG**, thêm vào `.gitignore`, `git reset`, làm lại. `.gitignore` chuẩn mọi kho Race Jungle:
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

## Nối Vercel ↔ kho (làm 1 lần cho mỗi dự án)
Qua Chrome (giao diện Vercel): dự án → **Settings → Git → Connect Git Repository** → GitHub → chọn kho → **Connect**. Nhánh chạy thật (Production branch) = `main`.
- Sau khi nối, lần deploy đầu tiên cần **1 lần lưu (commit)** để kích chạy (hoặc Deployments → Redeploy).
- **Kiểm ngay sau khi nối:** tên miền bản chạy thật vẫn trỏ đúng, trang vẫn đúng nội dung. Nối Git có thể tạo bản deploy mới ghi đè bản đang chạy (bản deploy bằng dòng lệnh) → nếu kho lạc hậu so với bản chạy thật thì **đẩy bản đang chạy thật lên kho TRƯỚC khi nối**.
- Đang chờ CEO duyệt nối cho: `rj-chatbot`, `partner`, `work`, `kizunaekiden`.

## Nối thư mục mới (chưa có .git)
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
Kho **luôn để riêng tư (private)** (CEO chốt). Sau đó bổ sung dòng mới vào `targets.md`.

## Kiểm sau deploy
```bash
curl -s -o /dev/null -w "code=%{http_code} size=%{size_download}\n" -L -m 40 "https://<domain>/"
```
+ mở Chrome tab MỚI, chụp, đối chiếu bản CEO đã duyệt. Landing page thì kiểm đo lường (Pixel + đường dẫn API của Vercel Web Analytics trả 200).

## Quay về bản trước
Vercel → dự án → Deployments → chọn bản deploy của phiên bản cũ → **⋯ → Promote to Production**. Rồi làm Git khớp lại:
```bash
git revert <sha-bản-lỗi>      # hoặc commit mới ghi rõ đã rollback về vN.M
git push origin main
```
Ghi vào `CHANGELOG.md`: đã quay từ vN.M về vX.Y, lý do.

## Sửa gấp (ngoại lệ)
Chỉ khi bản chạy thật sai nghiêm trọng + CEO yêu cầu gấp. Được deploy nhanh, **nhưng phải lưu (commit) + gắn thẻ bù ngay sau đó** với ghi chú `hotfix`. Bài học: kho `skypaths` lạc hậu vì 3 lần deploy bằng dòng lệnh tháng 7/2026 không lưu bù → mất dấu mã nguồn của bản chạy thật.
