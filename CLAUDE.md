# Luật chung cho mọi phiên [DẠY AI] trên kho skypaths-ceo

Kho này là nơi lưu lâu dài cho các phiên Claude Code có tên bắt đầu bằng **[DẠY AI]**. Máy của phiên là máy tạm và sẽ bị xoá khi phiên đóng. Việc nào chưa đẩy lên kho thì coi như mất.

## 1. Mỗi phiên một thư mục, chia theo nghiệp vụ

| Thư mục | Phiên giữ quyền ghi | Nội dung |
|---|---|---|
| `quan-tri-giai/plugin/` | [DẠY AI] HỆ THỐNG (chủ kho giao ngày 05/12/2026, từ bản 1.1.0) | Plugin sky-paths-quan-tri-giai: mã nguồn, tệp đóng gói, Old Plugin, Old Skill |
| `quan-tri-giai/` (trừ `plugin/`) | [DẠY AI] QUẢN TRỊ GIẢI | Quy trình luồng, câu lệnh mở luồng, lời mở luồng, bài dạy, lệnh Race Director |
| `he-thong/` | [DẠY AI] HỆ THỐNG | Bộ máy và luật chung, hệ thống công nghệ, các tài khoản online (chỉ tên và việc dùng, không mật khẩu) |
| `kinh-doanh/` | [DẠY AI] KINH DOANH | Việc của Business Director và 6 khối kinh doanh |
| `xuat-hoa-don/` | [DẠY AI] XUẤT HOÁ ĐƠN (mở 11/12/2026) | Quy trình xuất hoá đơn giá trị gia tăng của Sky Paths, bài dạy, mẫu bảng gửi kế toán |
| `chung/` | Chưa giao cho phiên nào, hỏi chủ kho trước khi ghi | Tài liệu dùng chung cho mọi nghiệp vụ |

Khi có phiên [DẠY AI] mới: tạo thư mục mới theo tên nghiệp vụ (chữ thường, không dấu, nối bằng gạch ngang), thêm một dòng vào bảng trên và vào `BANG PHIEN DAY AI.md`.

**Plugin `sky-paths-quan-tri-giai`: CẤM luồng của giải đụng vào (chủ kho chốt 10/12/2026).** Chỉ các phiên [DẠY AI] (QUẢN TRỊ GIẢI, HỆ THỐNG) được sửa skill, đóng gói, đặt số bản, phát hành. Luồng giải (Race Director, Business Director, các o của UTHG, CPJP, UTCB…) chỉ ghi đề xuất. Luật đầy đủ: skill `sky-luat-lam-viec` mục 14 điểm 0.

## 2. Đọc chéo: được đọc, không được sửa

- Mọi phiên được ĐỌC toàn bộ kho để hiểu công việc của phiên khác.
- Mỗi phiên chỉ GHI vào thư mục của mình.
- Thấy tệp của phiên khác sai hoặc cần sửa: không tự sửa. Ghi một tệp yêu cầu vào `yeu-cau-lien-phien/` với tên `YC <yyyymmdd> <giờ> - <PHIÊN GỬI> gui <PHIÊN NHẬN> - <việc>.md`.
- Mỗi phiên mở việc phải xem thư mục `yeu-cau-lien-phien/` trước.

## 3. Lấy về trước, đẩy lên ngay

- Trước khi làm: lấy bản mới nhất từ kho về.
- Xong một việc: lưu (commit) và đẩy lên ngay. Không để việc nằm trên máy tạm.
- Cập nhật dòng của phiên mình trong `BANG PHIEN DAY AI.md`.

## 4. Không ghi đè, giữ bản cũ

- Tệp mới mang số phiên bản ở cuối tên, ví dụ `... v3.md`, `..._v0.4.2.plugin`.
- Bản cũ chuyển vào thư mục `Old <tên chủ đề>` nằm cạnh tệp mới.

## 5. Bảo mật

- Không đưa lên kho: mật khẩu, khoá, mã thông hành, tệp phiên đăng nhập, số căn cước, số hộ chiếu, số tài khoản cá nhân.
- Tệp mẫu chỉ được mang đuôi `.example` và chứa giá trị giả.
- Thông tin nhạy cảm (số tài khoản, số điện thoại, email cá nhân, tên và ngày sinh người cụ thể, tệp khoá) chỉ nằm trong thư mục **Sky's SEC** trên máy (mặc định `~/Documents/Sky Paths/[DẠY AI]/Sky's SEC`). Trong kho chỉ ghi biến:
  - `{{SKY_SEC:<TÊN BIẾN>}}`: một giá trị trong tệp `sky_sec.json` của thư mục Sky's SEC;
  - `{{SKY_SEC_DIR}}/<tên tệp>`: một tệp khoá trong thư mục Sky's SEC.
  Danh sách biến và tệp mẫu: `quan-tri-giai/plugin/sky-paths-quan-tri-giai/skills/sky-luat-lam-viec/references/sky_sec.example.json`. Luật đầy đủ: skill `sky-luat-lam-viec` mục 12.
- Tệp `.gitignore` đã chặn `sky_sec.json`, thư mục Sky's SEC và các tệp khoá. Không gỡ các dòng chặn này.
- Trước mỗi lần đẩy, quét thay đổi tìm các chữ `secret`, `token`, `password`, `api-key`, `.env`, `.pem`, `.key`.

## 6. Cách làm việc với chủ kho (giờ Việt Nam)

- Không viết tắt. Hạn chế từ chuyên ngành khó hiểu. Luôn đưa đường dẫn bấm được hoặc mở tệp kết quả ở ô bên cạnh.
- Hỏi trước khi giả định. Báo ngay khi không chắc chắn.
- Chọn giải pháp đơn giản nhất nhưng đầy đủ.
- Không động vào phần không liên quan. Đánh giá tác động lên phiên khác trước khi sửa.
- Thay đổi ảnh hưởng tệp khác thì cập nhật luôn các tệp đó.
- Trình bày kết quả thành danh sách.
- **Tab Chrome: mở tab xong, dùng xong là đóng tab đó ngay** (chủ kho chốt 05/12/2026). Không để tab chờ việc sau. Mỗi lúc chỉ giữ một tab do mình mở. Gặp lỗi cũng đóng tab trước rồi mới báo. Không đóng tab người dùng tự mở. Luật đầy đủ: skill `sky-luat-lam-viec` mục 3.
