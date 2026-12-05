# Phiên bản plugin mới nhất: sky-paths-quan-tri-giai

| Mục | Giá trị |
|---|---|
| Số bản | **1.1.3** |
| Ngày giờ phát hành (giờ Việt Nam) | 06/12/2026 03:30 |
| Tệp plugin | `sky-paths-quan-tri-giai_20261206_v1.1.3.plugin` |
| Nơi lấy tệp | GitHub `ad-skypaths/skypaths-ceo`, nhánh `main`, thư mục `quan-tri-giai/plugin/` |
| Phiên giữ plugin | [DẠY AI] HỆ THỐNG (bản 1.1.3 do [DẠY AI] QUẢN TRỊ GIẢI ghép theo lệnh chủ kho) |
| Số skill | 57 |

## Thay đổi của bản 1.1.3
- Ghép luật Key Visual (bản 1.0.1) vào nền 1.1.2: `sky-luat-lam-viec` mục 13.
- Luật mới `sky-luat-lam-viec` mục 14: luôn ghi bản mới nhất ở hai tệp này (trên máy và trên GitHub), hai tệp phải khớp, mất mạng thì theo tệp trên máy; Race Director, Business Director, mọi o kiểm số bản đang cài trước khi dùng.
- Không in dòng "chưa có bộ nhận diện chính thức" hay ghi chú nội bộ lên sản phẩm.

## Cách kiểm (sky-luat-lam-viec mục 14)
1. Đọc số bản đang cài (`.claude-plugin/plugin.json`).
2. Đọc tệp này ở hai nơi: `~/Documents/Claude/Projects/Race Jungle/PHIEN BAN PLUGIN MOI NHAT.md` và bản trên GitHub.
3. Hai tệp lệch nhau: dừng, báo chủ giải. Mất mạng: theo tệp trên máy. Bản đang cài cũ hơn: dừng, báo chủ giải cài bản mới.

## Lịch sử
| Bản | Ngày | Phiên làm | Nội dung chính |
|---|---|---|---|
| 1.1.3 | 06/12/2026 | QUẢN TRỊ GIẢI | Ghép Key Visual, luật kiểm bản plugin |
| 1.1.2 | 05/12/2026 | HỆ THỐNG | Chữ ký "Bộ phận hỗ trợ Sky Paths" |
| 1.1.1 | 05/12/2026 | HỆ THỐNG | Người gửi Sky Paths <support@skypaths.vn> |
| 1.1.0 | 05/12/2026 | HỆ THỐNG | Bỏ Brevo, thư hàng loạt qua Resend, luật tab Chrome |
| 1.0.1 | 05/12/2026 | QUẢN TRỊ GIẢI | Luật Key Visual (nhánh song song, đã ghép vào 1.1.3) |
| 1.0.0 | 05/12/2026 | QUẢN TRỊ GIẢI | Tiếng Việt toàn bộ, tên skill tiền tố sky- |
