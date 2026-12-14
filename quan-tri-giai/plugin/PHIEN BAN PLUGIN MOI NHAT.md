# Phiên bản plugin mới nhất: sky-paths-quan-tri-giai

| Mục | Giá trị |
|---|---|
| Số bản | **1.2.3** |
| Ngày giờ phát hành (giờ Việt Nam) | 14/12/2026 |
| Tệp plugin | `sky-paths-quan-tri-giai_20261214_v1.2.3.plugin` |
| Nơi lấy tệp | GitHub `ad-skypaths/skypaths-ceo`, nhánh `main`, thư mục `quan-tri-giai/plugin/` |
| Phiên giữ plugin | [DẠY AI] HỆ THỐNG (bản 1.1.3 đến 1.1.9 do [DẠY AI] QUẢN TRỊ GIẢI làm theo lệnh chủ kho; 1.1.10 do HỆ THỐNG; 1.2.1 đến 1.2.3 do QUẢN TRỊ GIẢI theo lệnh chủ kho). Chỉ phiên [DẠY AI] được ra bản; luồng giải bị cấm (10/12/2026) |
| Số skill | 61 |

## Thay đổi của bản 1.2.3
- Mọi tệp và tài liệu của mọi giải lưu đúng chỗ trên Shared Drive của 1@ultratrail.vn: bảng `sky-luat-lam-viec/references/ban-do-shared-drive.md`; RD và BD kiểm các o làm đúng.

## Thay đổi của bản 1.2.2
- CẤM luồng giải tự sửa, đóng gói, phát hành plugin; chỉ phiên [DẠY AI] được làm (`sky-luat-lam-viec` mục 14 điểm 0, `sky-dong-goi-plugin`). Luồng giải ghi đề xuất.

## Thay đổi của bản 1.2.1
- Gộp ba bản vênh nhau: 1.1.9 nhánh chính; 1.1.10 của luồng UTHG2027 (đã cài trên claude.ai, dựng trên 1.1.8); 1.1.10 của HỆ THỐNG (dựng trên 1.1.9).
- Thêm từ luồng UTHG2027: `sky-dang-ban-bib-haravan`, `sky-sua-trang-ban-ve-haravan`, `sky-zalo` 1.2 (tài khoản Zalo cá nhân chủ giải, gửi PDF, thu hồi tin), gpx.studio mục 4B và 4C, Business Director gọi skill bán BIB, landing page mua vé ở skypaths.vn.
- Không sửa nội dung skill ngoài việc gộp.

## Thay đổi của bản 1.1.10 (HỆ THỐNG)
- Haravan và CRM Sky Paths (admin.skypaths.vn) đi qua API: hai skill mới `sky-haravan-api`, `sky-crm-skypaths`. Chrome chỉ còn là đường dự phòng.
- Một chỗ lấy khoá cho mọi script: `sky-luat-lam-viec/scripts/sky_khoa.py` (biến môi trường → Keychain máy Mac → tệp Sky's SEC).
- Sửa script hệ quản trị đọc sai chỗ mật khẩu và đường dẫn máy Mac cũ ghi cứng; chạy được cả trên máy ảo đám mây.

## Cách kiểm (sky-luat-lam-viec mục 14)
1. Đọc số bản đang cài (`.claude-plugin/plugin.json`).
2. Đọc tệp này ở hai nơi: `~/Documents/Claude/Projects/Race Jungle/PHIEN BAN PLUGIN MOI NHAT.md` và bản trên GitHub.
3. Hai tệp lệch nhau: dừng, báo chủ giải. Mất mạng: theo tệp trên máy. Bản đang cài cũ hơn: dừng, báo chủ giải cài bản mới.

## Lịch sử
| Bản | Ngày | Phiên làm | Nội dung chính |
|---|---|---|---|
| 1.2.3 | 14/12/2026 | QUẢN TRỊ GIẢI | Mọi tệp lưu đúng chỗ trên Shared Drive 1@ultratrail.vn |
| 1.2.2 | 10/12/2026 | QUẢN TRỊ GIẢI | Cấm luồng giải tự sửa plugin, chỉ phiên [DẠY AI] |
| 1.2.1 | 10/12/2026 | QUẢN TRỊ GIẢI | Gộp 1.1.9, 1.1.10 HỆ THỐNG và 1.1.10 luồng UTHG2027 (61 skill) |
| 1.1.10 luồng | 07/12/2026 | UTHG2027 (Đường đua, Giám đốc kinh doanh) | Đăng bán BIB, sửa trang vé Haravan, Zalo 1.2, gpx 4B 4C (dựng trên 1.1.8, đã gộp vào 1.2.1) |
| 1.1.10 | 07/12/2026 | HỆ THỐNG | Haravan và CRM Sky Paths qua API, một chỗ lấy khoá |
| 1.1.9 | 07/12/2026 | QUẢN TRỊ GIẢI | Số thẻ theo số leader thật, sổ tay 35–40 trang, bản đồ tương tác giữa các khối |
| 1.1.8 | 06/12/2026 | QUẢN TRỊ GIẢI | Sổ tay triển khai tối đa 40 trang, thẻ giao việc đủ kinh phí, chữ đỏ chờ điền |
| 1.1.7 | 06/12/2026 | QUẢN TRỊ GIẢI | Tên trạm đủ vị trí; biểu tượng My Maps có chữ CP (sửa 1.1.6) |
| 1.1.6 | 06/12/2026 | QUẢN TRỊ GIẢI | My Maps bắt buộc có checkpoint có tên (hiểu sai, đã thay) |
| 1.1.5 | 06/12/2026 | QUẢN TRỊ GIẢI | Sky's SEC chỗ mới, khung nhân sự tạm chốt |
| 1.1.4 | 06/12/2026 | QUẢN TRỊ GIẢI | Sổ tay triển khai, khung nhân sự (tạm duyệt) |
| 1.1.3 | 06/12/2026 | QUẢN TRỊ GIẢI | Ghép Key Visual, luật kiểm bản plugin |
| 1.1.2 | 05/12/2026 | HỆ THỐNG | Chữ ký "Bộ phận hỗ trợ Sky Paths" |
| 1.1.1 | 05/12/2026 | HỆ THỐNG | Người gửi Sky Paths <support@skypaths.vn> |
| 1.1.0 | 05/12/2026 | HỆ THỐNG | Bỏ Brevo, thư hàng loạt qua Resend, luật tab Chrome |
| 1.0.1 | 05/12/2026 | QUẢN TRỊ GIẢI | Luật Key Visual (nhánh song song, đã ghép vào 1.1.3) |
| 1.0.0 | 05/12/2026 | QUẢN TRỊ GIẢI | Tiếng Việt toàn bộ, tên skill tiền tố sky- |
