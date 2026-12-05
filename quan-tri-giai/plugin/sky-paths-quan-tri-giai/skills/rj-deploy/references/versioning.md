# Nguyên tắc đóng version RJ (vN.M)

## Format
**`vN.M`** — major.minor. Không dùng patch (vN.M.P) cho web/landing; chỉ dùng nếu sau này có app cần.

| Tăng | Khi nào | Ví dụ thật |
|---|---|---|
| **M+1** (minor) | Sửa nội dung, câu chữ, giá, mã ưu đãi, đổi/thêm ảnh, sửa lỗi hiển thị, thêm section nhỏ | v1.2 → v1.3: cập nhật giá Early Bird UTCB, đổi 3 ảnh gallery |
| **N+1** (major, M về 0) | Làm lại layout, đổi cấu trúc trang, thêm/bỏ hẳn một trang hay path, đổi công nghệ, đổi domain | v1.4 → v2.0: chuyển ultratrail.vn từ 1 trang sang hub + 2 path |

Bản golive đầu tiên của một artifact = **v1.0**. (Các bản đã live trước khi có skill này coi như v1.0, đánh version từ lần golive kế tiếp.)

## Ai quyết
Claude **đề xuất** số version kèm 1 dòng lý do. **CEO chốt.** Claude không tự quyết.

> Mẫu câu: *"Bản này em đề xuất **v1.3** (minor — chỉ đổi giá + 3 ảnh, layout giữ nguyên). Anh chốt v1.3 hay muốn v2.0?"*

**Nếu CEO nói "deploy đi" mà chưa có số version:** KHÔNG deploy. Được phép push Git (để không mất code), rồi dừng và hỏi số version. Đây là luật CEO đặt 03/08/2026.

## CHANGELOG.md — ghi ở gốc mỗi repo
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
Bắt buộc có: số version · ngày · các thay đổi · **dòng xác nhận CEO đã review + chốt** · commit SHA.

## Git tag = dấu golive
```bash
git tag -a v1.3 -m "Cập nhật giá Early Bird + 3 ảnh gallery"
git push origin main --follow-tags
```
Tag để **tra lại được bản nào đang chạy production**. Xem lịch sử golive: `git tag -l --sort=-v:refname` · Xem nội dung một bản: `git show v1.2`.

## Archive bản local — KHÔNG XOÁ
Trước khi ghi bản mới:
1. Tạo folder `Old <chủ đề>/` cùng cấp nếu chưa có (vd `Old Landing page/`, `Old RJ GIT/`).
2. Move bản cũ vào đó, **giữ nguyên tên + hậu tố version** (`index_v1.2.html`, `build_landing_v1.2.py`).
3. Không bao giờ ghi đè file cũ.

CEO đã chấp nhận **mọi mức tăng dung lượng ổ đĩa và Drive** để đổi lấy an toàn dữ liệu (chốt 03/08/2026). Không tự ý dọn/nén/xoá bản cũ để tiết kiệm chỗ.

## Đồng bộ Shared Drive
Mọi file version mới phải lên Shared Drive theo luật `feedback-rj-drive-sync-mandatory` — kể cả bản trong `Old …/`.
