---
name: sky-haravan-api
description: Làm việc với cửa hàng Haravan của Sky Paths (sky-paths.myharavan.com) bằng API, không qua Chrome. Đọc sản phẩm và cự ly, mã giảm giá, đơn hàng, khách; tạo, bật, tắt, xoá mã giảm giá; sửa sản phẩm. Dùng khi nghe "Haravan", "sản phẩm trên web bán vé", "mã giảm giá Haravan", "đơn Haravan", "tồn vé". Việc ghi mặc định chỉ xem trước.
---

# sky-haravan-api — Haravan qua API (bản 1.0, 07/12/2026)

## Vì sao có skill này
Trước bản 1.1.10, các ô làm Haravan bằng Chrome vì chưa lưu token. Làm tay trên trang quản trị hay vấp: khuyến mại không lưu, trang treo, kéo thả ảnh lệch thứ tự. **Từ nay đi đường API trước, Chrome chỉ là đường dự phòng** (khi API chưa làm được việc đó, ví dụ thay ảnh sản phẩm, hoặc token chưa có).

## Khoá
- Token ứng dụng riêng **"Admin Skypaths"** trên Haravan.
- Script tự tìm theo thứ tự: biến `HARAVAN_TOKEN` → Keychain máy Mac mục `haravan-token` (lưu bằng `luu-key.sh` trong Sky's SEC) → tệp `{{SKY_SEC_DIR}}/haravan_token.txt`.
- Kiểm có khoá chưa (không in giá trị): `python3 ../sky-luat-lam-viec/scripts/sky_khoa.py kiem`.
- Thiếu khoá: dừng, báo chủ giải lưu token. **Không tự mở Haravan để xem hay tạo token**; chủ giải tự làm.
- Không bao giờ in, chép, dán token vào chat, tài liệu, git.

## Chạy ở đâu
Máy Mac hoặc máy ảo đám mây đều được (07/12/2026 đã thử: `apis.haravan.com` trả lời từ đám mây). Trên máy ảo đám mây không có Keychain, phải có biến `HARAVAN_TOKEN` hoặc tệp khoá.

## Lệnh
Script: `scripts/haravan_api.py` (chỉ dùng thư viện chuẩn Python).

| Việc | Lệnh | Loại |
|---|---|---|
| Thử token | `kiem` | đọc |
| Sản phẩm, cự ly, tồn | `san-pham [--id ID]` | đọc |
| Mã giảm giá | `ma-giam-gia [--code MA]` | đọc |
| Đơn hàng | `don [--tu 2026-12-01] [--thanh-toan paid] [--trang-thai any]` | đọc |
| Khách | `khach --tim "từ khoá"` | đọc |
| Gọi tự do | `goi GET /com/<đường>.json` | đọc |
| Tạo mã | `tao-ma --code --loai percentage/fixed_amount --gia-tri [--bat-dau --ket-thuc --so-lan --san-pham ID,ID] --yes` | **ghi** |
| Bật, tắt, xoá mã | `bat-ma / tat-ma / xoa-ma --id ID --yes` | **ghi** |
| Sửa sản phẩm | `sua-san-pham --id ID --json tep.json --yes` | **ghi** |

Mọi lệnh ghi không có `--yes` chỉ in bản xem trước. Chỉ thêm `--yes` khi chủ giải đã duyệt đúng nội dung bản xem trước.

## Mã giảm giá: Haravan hay hệ quản trị?
- **Mã gắn đại lý, mã sinh nhật, mã cần theo dõi hoa hồng:** tạo qua `sky-tao-ma-giam-gia` (hệ quản trị tạo trên Haravan rồi lưu cơ sở dữ liệu). Tạo thẳng trên Haravan thì hệ quản trị không biết mã đó.
- **Mã chỉ sống trên Haravan** (khuyến mại web chung, chủ giải nói rõ): dùng `tao-ma` của skill này.
- Haravan **không có lệnh sửa** nội dung mã: muốn đổi thì tắt mã cũ, tạo mã mới.

## Bẫy đã biết
- Haravan không có ngày kết thúc bán cho từng sản phẩm. Đóng đợt bán phải làm đúng ngày (tắt mã, ẩn cự ly, hoặc sửa tồn) và nên đặt lịch nhắc.
- Giới hạn: 80 lượt, rò 4 lượt mỗi giây. Hết lượt trả 429; script tự chờ.
- Danh sách đơn tối đa 50 mỗi trang; script tự lật trang.
- Giờ trên Haravan có múi giờ; ghi rõ `+07:00` khi tạo mã.
- Token thiếu quyền (403): cần thêm quyền cho ứng dụng riêng (`com.read_products`, `com.write_products`, `com.read_orders`, `com.read_customers`, `com.read_discounts`, `com.write_discounts`). Chủ giải tự thêm.

## Nguồn
Tài liệu Haravan: https://docs.haravan.com/docs/omni-apis/ (mã giảm giá, sản phẩm, đơn, khách, giới hạn gọi). Lệnh `kiem` và các lệnh ghi chưa chạy với token thật (07/12/2026); lần đầu có token phải chạy `kiem` và báo kết quả.
