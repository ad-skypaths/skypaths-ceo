# skypaths-ceo

Kho lưu trữ lâu dài các phiên [DẠY AI] của Sky Paths / Race Jungle. Luật làm việc nằm ở [CLAUDE.md](CLAUDE.md), mọi phiên tự đọc khi mở.

## Mục lục

- [BANG PHIEN DAY AI.md](BANG%20PHIEN%20DAY%20AI.md): phiên nào đang dạy gì, bản mới nhất, đang chờ gì
- [quan-tri-giai/](quan-tri-giai/): phiên [DẠY AI] QUẢN TRỊ GIẢI
  - `plugin/sky-paths-quan-tri-giai/`: mã nguồn plugin bản 1.1.8 (phiên HỆ THỐNG giữ)
  - `plugin/PHIEN BAN PLUGIN MOI NHAT.md`: số bản mới nhất, mọi luồng kiểm trước khi dùng
  - `plugin/sky-paths-quan-tri-giai_20261206_v1.1.8.plugin`: tệp đóng gói để tải lên claude.ai; các bản cũ ở `plugin/Old Plugin/`
  - `quy-trinh/`: tài liệu luồng vận hành, các o và báo cáo Giám đốc (bản 5); bản cũ ở `Old Luong van hanh/`
  - `prompt-mo-luong/`: câu lệnh mở luồng cho giải (bản 4) và lệnh cập nhật plugin trên máy Mac (bản 8); bản cũ ở `Old Prompt mo luong/`
  - `loi-mo-luong/`: 50 lời mở luồng UTHG và CPJP (bản 2); bản cũ ở `Old Loi mo luong/`
  - `de-xuat/`: đề xuất chờ hoặc đã duyệt (khung nhân sự triển khai bản 2); bản cũ ở `Old De xuat/`
  - `hop-trien-khai/05122026/`: bài dạy luồng Đường đua chuẩn Cao Bằng (bản 4), lệnh Race Director; bản cũ ở `Old Bai day COURSE/`
  - `hop-trien-khai/06122026/`: lệnh tên trạm đủ vị trí và biểu tượng CP trên My Maps cho COURSE UTHG và CPJP (bản 2); bản cũ ở `Old Lenh My Maps/`
- [kinh-doanh/](kinh-doanh/): phiên [DẠY AI] KINH DOANH
- [chung/](chung/): tài liệu dùng chung
- `yeu-cau-lien-phien/`: yêu cầu phiên này gửi phiên kia

## Thông tin nhạy cảm (05/12/2026)

Kho không chứa số tài khoản, số điện thoại, email cá nhân, tên và ngày sinh người cụ thể hay tệp khoá. Các chỗ đó được ghi bằng biến trỏ tới thư mục **Sky's SEC** trên máy:
- `{{SKY_SEC:<TÊN BIẾN>}}`: giá trị trong tệp `sky_sec.json`;
- `{{SKY_SEC_DIR}}/<tên tệp>`: tệp khoá.

Mặc định thư mục là `~/Documents/Sky Paths/[DẠY AI]/Sky's SEC`; nếu đặt chỗ khác thì khai biến môi trường `SKY_SEC_DIR`. Plugin từ bản 0.4.3 trở đi đọc thẳng từ đó. Các bản cũ trong `Old Plugin/` cũng đã đổi sang dạng biến.
