# Loại trừ (exclusions) — chuẩn CRM RJ

Áp dụng khi ghi VĐV vào master (giống lúc dựng data-all).

- Email nội bộ: mọi địa chỉ kết thúc `@racejungle.com` hoặc `@5bib.com`.
- Email cụ thể: `(email cá nhân: xem tệp riêng)`.
- Số điện thoại (khoá 9 số cuối): `SDT_XEM_TEP_RIENG` (SDT_XEM_TEP_RIENG), `SDT_XEM_TEP_RIENG` (SDT_XEM_TEP_RIENG) — cả SĐT chính lẫn SĐT khẩn.
- Người theo (namekey không dấu, không phụ thuộc thứ tự) + ngày sinh:
  - Phạm Chi Mai — `chimaipham` / 30/06/1984
  - Nguyễn Bình Minh — `binhminhnguyen` / 09/08/1997
  - Nguyễn Công Khánh — `congkhanhnguyen` / 12/02/1999
  - Đào Văn Thoai — `daothoaivan` / 22/12/2001
  - Nguyễn Tiến Hùng — `hungnguyentien` / 20/03/1984

> namekey = ghép các token tên đã bỏ dấu, đổi đ→d, sort. Chỉ tính VĐV trạng thái ACTIVE/SENT.
