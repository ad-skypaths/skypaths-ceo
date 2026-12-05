# Nguyên tắc đánh số phiên bản Race Jungle (vN.M)

## Dạng số
**`vN.M`** — số lớn.số nhỏ. Không dùng số vá (vN.M.P) cho trang web/landing page; chỉ dùng nếu sau này có ứng dụng cần.

| Tăng | Khi nào | Ví dụ thật |
|---|---|---|
| **M+1** (số nhỏ) | Sửa nội dung, câu chữ, giá, mã ưu đãi, đổi/thêm ảnh, sửa lỗi hiển thị, thêm mục nhỏ | v1.2 → v1.3: cập nhật giá Early Bird UTCB, đổi 3 ảnh thư viện ảnh |
| **N+1** (số lớn, M về 0) | Làm lại layout, đổi cấu trúc trang, thêm/bỏ hẳn một trang hay đường dẫn con, đổi công nghệ, đổi tên miền | v1.4 → v2.0: chuyển ultratrail.vn từ 1 trang sang trang tổng + 2 đường dẫn con |

Bản đưa lên chạy thật đầu tiên của một artifact = **v1.0**. (Các bản đã chạy trước khi có skill này coi như v1.0, đánh số phiên bản từ lần đưa lên kế tiếp.)

## Ai quyết
Claude **đề xuất** số phiên bản kèm 1 dòng lý do. **CEO chốt.** Claude không tự quyết.

> Mẫu câu: *"Bản này em đề xuất **v1.3** (số nhỏ — chỉ đổi giá + 3 ảnh, layout giữ nguyên). Anh chốt v1.3 hay muốn v2.0?"*

**Nếu CEO nói "deploy đi" mà chưa có số phiên bản:** KHÔNG deploy. Được phép đẩy lên Git (để không mất mã), rồi dừng và hỏi số phiên bản. Đây là luật CEO đặt 03/08/2026.

## CHANGELOG.md — ghi ở gốc mỗi kho
```markdown
# CHANGELOG

## v1.3 — 2026-08-05
- Cập nhật giá Early Bird UTCB theo khung Đại lý (giai đoạn 3)
- Đổi 3 ảnh gallery sang bộ flycam Nho Quế
- CEO review local + chốt version: 05/08/2026
- Commit: a1b2c3d · Deploy: https://ultratrail.vn

## v1.2 — 2026-07-21
...
```
Bắt buộc có: số phiên bản · ngày · các thay đổi · **dòng xác nhận CEO đã soát + chốt** · mã lần lưu (commit SHA).

## Thẻ Git = dấu đưa lên chạy thật
```bash
git tag -a v1.3 -m "Cập nhật giá Early Bird + 3 ảnh gallery"
git push origin main --follow-tags
```
Thẻ để **tra lại được bản nào đang chạy thật**. Xem lịch sử các lần đưa lên: `git tag -l --sort=-v:refname` · Xem nội dung một bản: `git show v1.2`.

## Cất bản cũ trên máy — KHÔNG XOÁ
Trước khi ghi bản mới:
1. Tạo thư mục `Old <chủ đề>/` cùng cấp nếu chưa có (ví dụ `Old Landing page/`, `Old RJ GIT/`).
2. Chuyển bản cũ vào đó, **giữ nguyên tên + hậu tố phiên bản** (`index_v1.2.html`, `build_landing_v1.2.py`).
3. Không bao giờ ghi đè tệp cũ.

CEO đã chấp nhận **mọi mức tăng dung lượng ổ đĩa và Drive** để đổi lấy an toàn dữ liệu (chốt 03/08/2026). Không tự ý dọn/nén/xoá bản cũ để tiết kiệm chỗ.

## Đồng bộ Shared Drive
Mọi tệp phiên bản mới phải lên Shared Drive theo luật `feedback-rj-drive-sync-mandatory` — kể cả bản trong `Old …/`.
