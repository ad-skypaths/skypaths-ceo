# skypaths-ceo

Kho lưu trữ lâu dài các phiên [DẠY AI] của Sky Paths / Race Jungle. Luật làm việc nằm ở [CLAUDE.md](CLAUDE.md), mọi phiên tự đọc khi mở.

## Mục lục

- [BANG PHIEN DAY AI.md](BANG%20PHIEN%20DAY%20AI.md): phiên nào đang dạy gì, bản mới nhất, đang chờ gì
- [quan-tri-giai/](quan-tri-giai/): phiên [DẠY AI] QUẢN TRỊ GIẢI
  - `plugin/sky-paths-quan-tri-giai/`: mã nguồn plugin bản 0.4.2
  - `plugin/sky-paths-quan-tri-giai_20261205_v0.4.2.plugin`: tệp đóng gói để tải lên claude.ai; các bản cũ ở `plugin/Old Plugin/`
  - `quy-trinh/`: tài liệu luồng vận hành, các o và báo cáo Giám đốc (bản 3); bản cũ ở `Old Luong van hanh/`
  - `prompt-mo-luong/`: câu lệnh mở luồng cho giải (bản 2); bản cũ ở `Old Prompt mo luong/`
  - `loi-mo-luong/`: 50 lời mở luồng UTHG và CPJP (bản 1, đã cũ, dùng câu lệnh bản 2 thay)
  - `hop-trien-khai/05122026/`: bài dạy luồng Đường đua chuẩn Cao Bằng, lệnh Race Director
- [kinh-doanh/](kinh-doanh/): phiên [DẠY AI] KINH DOANH
- [chung/](chung/): tài liệu dùng chung
- `yeu-cau-lien-phien/`: yêu cầu phiên này gửi phiên kia

## Lưu ý về bản plugin trong kho (05/12/2026)

Bản plugin trong kho (cả mã nguồn lẫn các tệp `.plugin`) là **bản đã làm sạch**. Các số tài khoản, số điện thoại, email cá nhân và đường dẫn thư mục khoá đã được thay bằng chữ "xem tệp riêng". Trong mã chạy, số điện thoại được thay bằng `SDT_XEM_TEP_RIENG`.

Ảnh hưởng: ba skill sẽ thiếu số thật khi chạy từ bản trong kho, nên phải lấy số từ tệp riêng trên máy:
- `send-oa-zns`: số gửi thử;
- `update-master-race-data`: danh sách số loại trừ;
- `rj-sponsor-proposal`: số liên hệ in trên hồ sơ tài trợ.

Bản đầy đủ chỉ nằm trên máy của chủ giải.
