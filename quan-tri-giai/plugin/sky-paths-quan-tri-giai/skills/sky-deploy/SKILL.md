---
name: sky-deploy
description: 'CỔNG ĐƯA LÊN CHẠY THẬT DUY NHẤT của Race Jungle — đưa MỘT BẢN DỰNG lên bản chạy thật qua Git. Dùng skill này BẤT CỨ KHI NÀO muốn deploy / đưa lên chạy thật / đưa lên web / cập nhật trang đang chạy / phát hành bản mới: landing page bán vé (ultratrail.vn, junglepaths.com, skypaths.vn, kizunaekiden.com), hồ sơ mời tài trợ (partner.racejungle.com), ứng dụng và bảng theo dõi (work.racejungle.com), trợ lý trò chuyện tự động và đường nhận báo tự động (chat.racejungle.com), hoặc bất kỳ trang HTML, ứng dụng, API nào của Race Jungle. Gọi cả khi người dùng chỉ nói "deploy đi", "cho lên web", "golive", "đẩy bản mới", "cập nhật trang X", "publish", "up lên git", "phát hành version mới", "rollback về bản cũ". Skill này KHÔNG dựng nội dung — nội dung do các skill dựng trang tạo ra (sky-dung-landing-page-giai, sky-ho-so-tai-tro…); skill này lo SOÁT TRÊN MÁY → CHỐT PHIÊN BẢN → GIT → DEPLOY → KIỂM, và là nơi duy nhất được phép chạm bản chạy thật.'
---

# sky-deploy — Cổng đưa lên chạy thật của Race Jungle (bản 1.0)

Mọi bản đưa lên chạy thật của Race Jungle — sản phẩm, ứng dụng, trang web, HTML, landing page, trợ lý trò chuyện tự động — đều đi qua skill này. Các skill dựng trang chỉ **dựng ra bản dựng**; đưa lên bản chạy thật là việc của sky-deploy.

## 3 CỔNG BẮT BUỘC — không được nhảy bước

```
BẢN BUILD  →  ① CEO REVIEW LOCAL  →  ② CEO CHỐT VERSION vN.M  →  ③ DEPLOY
                    (xem trên máy)        (nói rõ số version)       (Git → Vercel)
```

**LUẬT CỨNG:**
1. **Chưa được CEO soát trên máy → KHÔNG deploy.** Không có ngoại lệ "trang nhỏ", "sửa 1 chữ".
2. **Chưa chốt phiên bản → KHÔNG deploy.** Kể cả khi CEO đã nói "deploy đi": nếu chưa có số phiên bản mới thì **chỉ được đẩy lên Git**, dừng lại, hỏi số phiên bản. Câu chuẩn để hỏi: *"Bản này em đặt v1.3 hay v2.0? Chốt số rồi em deploy."*
3. **Không xoá phiên bản cũ.** Bản cũ trên máy chuyển vào `Old <chủ đề>/`. Dung lượng ổ đĩa/Drive tăng là chấp nhận được — CEO đã đồng ý.
4. **Git là kênh deploy duy nhất.** Đẩy nhánh `main` lên → Vercel tự dựng bản. Không chạy `vercel deploy --prod` bằng dòng lệnh nữa, trừ khi sửa gấp (xem mục Sửa gấp).

---

## Bước 0 — Xác định đích deploy
Đọc `references/targets.md` để lấy đúng: thư mục nguồn trên máy ↔ kho GitHub ↔ dự án Vercel ↔ tên miền. Nếu artifact chưa có trong bảng → **hỏi CEO** và bổ sung vào bảng, đừng đoán.

Kiểm tra trước khi làm gì:
```bash
cd "<folder local>" && git status --short && git log --oneline -3 && git remote -v
```
Nếu thư mục **chưa có `.git`** hoặc chưa nối kho trên mạng (remote) → xem `references/git-deploy.md` mục "Nối thư mục mới".
Nếu `git status` cho thấy có thay đổi **không phải do mình vừa tạo** → dừng, hỏi CEO (có thể CEO hoặc đồng nghiệp đã sửa tay).

## Bước 1 — CỔNG ①: CEO soát TRÊN MÁY
Theo `references/review-local.md`. Cốt lõi:
1. Mở bản dựng **trên máy CEO** bằng Chrome (`file://…` với HTML tự chứa; `npm run dev` với ứng dụng Next.js).
2. Chụp **khổ máy tính + khổ điện thoại** (đổi cỡ cửa sổ 390×844) đưa vào cuộc trò chuyện.
3. Nêu rõ **những gì thay đổi so với bản đang chạy** — dạng danh sách ngắn, không bắt CEO tự dò.
4. Chờ CEO xác nhận. Nếu CEO yêu cầu sửa → sửa → soát lại từ đầu bước này.

## Bước 2 — CỔNG ②: Chốt phiên bản vN.M
Theo `references/versioning.md`. Cốt lõi:
- Dạng **`vN.M`**: **M+1** khi sửa nội dung/chữ/giá/ảnh; **N+1** khi làm lại layout, đổi cấu trúc, thêm/bỏ trang, đổi công nghệ.
- Claude **đề xuất** số phiên bản kèm lý do; **CEO chốt**. Không tự quyết.
- Ghi vào `CHANGELOG.md` ở gốc kho: `## vN.M — YYYY-MM-DD` + các dòng thay đổi + ai duyệt.
- Bản cũ trên máy → `Old <chủ đề>/` (tạo thư mục nếu chưa có), giữ nguyên tên + hậu tố phiên bản cũ.

## Bước 3 — CỔNG ③: Git → Deploy
Theo `references/git-deploy.md`. Cốt lõi:
```bash
cd "<folder local>"
git add -A
git commit -m "vN.M: <mô tả ngắn>"
git tag -a vN.M -m "<mô tả>"          # tag = dấu golive, tra lại được bản nào đang chạy
git push origin main --follow-tags
```
Vercel đã nối Git sẽ tự dựng bản. **Nếu chưa nối Vercel↔kho** → nối trước (xem `git-deploy.md`), đừng dùng dòng lệnh.

## Bước 4 — Kiểm sau deploy (bắt buộc)
1. Chờ Vercel báo `READY`, rồi mở tên miền bản chạy thật bằng Chrome **tab MỚI**, chụp lại.
2. Đối chiếu với bản CEO đã duyệt ở Cổng ① — phải giống.
3. Với landing page: kiểm đo lường `fetch('/_vercel/insights/script.js')` = 200 và `typeof fbq==='function'`.
4. **Đo dung lượng trang** (`curl -s -o /dev/null -w "%{size_download}" -L <url>`) và báo CEO nếu > 3 MB — liên quan trực tiếp rủi ro băng thông gói Vercel Hobby (bộ nhớ `project-rj-vercel-bandwidth-risk`).
5. Báo lại: phiên bản, mã lần lưu (commit SHA), đường dẫn, dung lượng.

## Sửa gấp (ngoại lệ duy nhất)
Chỉ khi bản chạy thật đang **sai nghiêm trọng** (sai giá, sai ngày, lộ thông tin) và CEO yêu cầu gấp:
- Được deploy nhanh, nhưng **vẫn phải lưu (commit) + gắn thẻ ngay sau đó** (`vN.M+1` với ghi chú `hotfix`).
- Bài học: kho `skypaths` lạc hậu vì 3 lần deploy bằng dòng lệnh liên tiếp không lưu bù → không ai biết bản chạy thật sinh từ mã nguồn nào.

## Quay về bản trước
Vercel → dự án → Deployments → chọn bản deploy của phiên bản cũ → bấm **Promote to Production**. Sau đó `git revert` hoặc tạo lần lưu mới ghi rõ đã quay về vN.M, để Git khớp với bản chạy thật.

## Bẫy đã gặp — đọc `references/troubleshooting.md`
Tóm: 1 tên miền chỉ thuộc 1 dự án Vercel · Web Analytics phải bật (Enable) TRƯỚC khi deploy lại · kho trống không tải lên được (tạo README trước) · ảnh base64 chống lỗi bộ nhớ đệm nhưng ngốn băng thông · ứng dụng Preview của macOS giữ PDF cũ trong bộ nhớ RAM.

## Điều kiện máy
`gh` đã đăng nhập sẵn tài khoản `racejungle` (lưu trong chùm khoá của máy, phạm vi `repo`) + `git` + Chrome đã đăng nhập GitHub/Vercel/PA Vietnam. Claude **không bao giờ nhập mật khẩu hay dán token** — dùng `gh` sẵn có trên máy chạy lệnh.
