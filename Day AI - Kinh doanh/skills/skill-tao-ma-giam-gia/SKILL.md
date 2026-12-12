---
name: skill-tao-ma-giam-gia
description: "[skill] tao ma giam gia — Tạo, kiểm thử, bật, tắt mã giảm giá cho giải chạy Race Jungle / Sky Paths theo phiếu khuyến mại đã duyệt, bằng API (không qua Chrome): trên hệ quản trị admin.racejungle.com hoặc admin.skypaths.vn (mã gắn đại lý, mã sinh nhật, cần theo dõi hoa hồng) hoặc thẳng trên Haravan (mã chỉ dùng ở web bán vé). Dùng khi nghe 'tạo mã giảm giá', 'tạo voucher', 'bật mã', 'tắt mã', 'mã sinh nhật', 'mã đại lý'. Mọi lệnh ghi mặc định chỉ xem trước."
---

# [skill] tao ma giam gia — phiên bản 1.0 (12/12/2026)

Luồng 2 trong nhóm "tạo khuyến mại". Bản tự đủ: bốn script nằm trong `scripts/` của kỹ năng này.

## 0. Hợp đồng và an toàn

**LÀM:** đọc mã đang có, tạo mã đúng phiếu, kiểm thử, bật, tắt, xoá mã.
**KHÔNG LÀM:** không tự nghĩ mức giảm, không tạo mã khi chưa có phiếu khuyến mại đã duyệt, không tạo hàng loạt ngoài phiếu.

🔴 **Tạo mã là hành động ghi thật**: khách dùng được ngay. Mọi lệnh ghi **không có `--yes` chỉ in bản xem trước**. Chỉ thêm `--yes` sau khi chủ giải đã duyệt đúng bản xem trước đó.

🔴 Không in, chép, dán mật khẩu hay token vào trò chuyện, tài liệu, kho mã. Không ghi số tài khoản ngân hàng.

### Đầu vào — thiếu thì DỪNG và hỏi
Phiếu khuyến mại đã duyệt (từ `[skill] thiet ke khuyen mai`): mã · loại (`percentage` hoặc `fixed_amount`) · mức · giải và cự ly · bắt đầu, kết thúc (giờ Việt Nam) · số lượt · đơn tối thiểu · đại lý gắn · nơi tạo.

## 1. Chọn nơi tạo mã

| Loại mã | Nơi tạo | Script |
|---|---|---|
| Mã gắn đại lý bán lại, mã sinh nhật, mã cần theo dõi hoa hồng, mã marketing chung muốn thấy trên hệ quản trị | **Hệ quản trị** (tạo trên Haravan rồi lưu cơ sở dữ liệu) | `scripts/make_discount.py` |
| Mã chỉ sống trên web bán vé Haravan, chủ giải nói rõ | **Haravan** | `scripts/haravan_api.py tao-ma` |

Tạo thẳng trên Haravan thì hệ quản trị không biết mã đó, không tính được hoa hồng.

Hai hệ quản trị:
- Race Jungle: `https://admin.racejungle.com` (mặc định).
- Sky Paths: đặt biến `RJ_ADMIN_BASE=https://admin.skypaths.vn` trước khi chạy. Hai hệ là hai cơ sở dữ liệu riêng; giải nằm hệ nào tạo ở hệ đó.

Đại lý gắn mã:
- Mã marketing, sinh nhật (không thuộc đại lý bán lại) → **đại lý nhà** `Platform (Web)` (mã PLATFORM) hoặc `Official Website (RJ.com)-Haravan`, để không phát sinh hoa hồng.
- Mã của đại lý bán lại → đúng đại lý đó.

## 2. Khoá (chỉ kiểm có hay không, không in giá trị)
`scripts/sky_khoa.py` tìm theo thứ tự: biến môi trường → Keychain máy Mac → tệp trong thư mục Sky's SEC (`SKY_SEC_DIR`, mặc định `~/Documents/Sky Paths/[DẠY AI]/Sky's SEC`).

| Khoá | Biến môi trường | Tệp |
|---|---|---|
| Hệ quản trị Race Jungle | `RJ_ADMIN_EMAIL`, `RJ_ADMIN_PASSWORD` | `rj_admin_crm_secret.json` |
| Hệ quản trị Sky Paths | `SP_ADMIN_EMAIL`, `SP_ADMIN_PASSWORD` | `sp_admin_crm_secret.json` |
| Haravan | `HARAVAN_TOKEN` | `haravan_token.txt` |

Kiểm: `python3 scripts/sky_khoa.py kiem`. Thiếu khoá → dừng, báo chủ giải tự lưu. Không tự đăng nhập trang để lấy khoá.

Chạy được trên máy Mac hoặc máy ảo đám mây (đã thử 07/12/2026). Trên máy ảo đám mây không có Keychain, cần biến môi trường hoặc tệp.

## 3. Các bước

1. **Đọc mã đang có**, chắc chắn mã mới chưa tồn tại:
   ```
   python3 scripts/haravan_api.py ma-giam-gia --code <MÃ>
   python3 scripts/get_race_data.py --help      # xem lệnh đọc mã và giải của hệ quản trị
   ```
2. **Chạy bản xem trước** (không có `--yes`):
   ```
   # Hệ quản trị — mã đại lý hoặc marketing
   python3 scripts/make_discount.py --agency "Platform (Web)" --discount-type percentage --value 15 \
     --race-codes UTHG2027 --code TET27UTHG --usage-limit 200 \
     --starts-at 2027-01-24T17:00:00Z --ends-at 2027-01-27T17:00:00Z --note "Tết 2027"

   # Mã sinh nhật (mẫu cài sẵn: 20%, không giới hạn lượt, gắn đại lý nhà)
   python3 scripts/make_discount.py --preset birthday --code HPBD-2707-7LL1 \
     --starts-at 2026-07-27T00:00:00Z --ends-at 2026-07-30T00:00:00Z

   # Chỉ Haravan
   python3 scripts/haravan_api.py tao-ma --code WEB10 --loai percentage --gia-tri 10 \
     --bat-dau 2027-01-25T00:00:00+07:00 --ket-thuc 2027-01-28T00:00:00+07:00 --so-lan 100
   ```
   Giờ: hệ quản trị dùng giờ quốc tế (giờ Việt Nam trừ 7 tiếng, đuôi `Z`); Haravan ghi rõ `+07:00`.
3. **Đối chiếu bản xem trước với phiếu** từng dòng: mã, mức, giải, giờ, lượt, đại lý. Gửi bản xem trước cho chủ giải.
4. **Có câu duyệt** → chạy lại đúng lệnh, thêm `--yes`.
5. **Đọc lại sau khi ghi**: `haravan_api.py ma-giam-gia --code <MÃ>` phải thấy đúng mức, đúng giờ, đúng sản phẩm.
6. **Kiểm thử thật** một lần cho mỗi loại mã mới: vào trang thanh toán, nhập mã, xem giá giảm đúng, **không thanh toán**. Ghi ảnh chụp hoặc mô tả kết quả.
7. **Ghi sổ mã**: mã · id hệ quản trị · id Haravan · giải · mức · thời gian · đại lý · người duyệt · giờ tạo. Lưu vào tệp phiếu khuyến mại (phiên bản mới).

## 4. Bật, tắt, xoá
```
python3 scripts/haravan_api.py tat-ma --id <ID HARAVAN>          # xem trước
python3 scripts/haravan_api.py tat-ma --id <ID HARAVAN> --yes    # làm thật
```
- Haravan **không có lệnh sửa** nội dung mã: muốn đổi thì tắt mã cũ, tạo mã mới.
- Đóng đợt giá phải làm đúng ngày (Haravan không tự đóng theo sản phẩm). Đặt lịch nhắc.
- Xoá chỉ khi chủ giải yêu cầu rõ; thường chỉ tắt để giữ lịch sử.

## 5. Lỗi và bẫy đã biết
| Mã lỗi | Nghĩa | Làm gì |
|---|---|---|
| 400 mã trùng | mã đã có | đổi tên mã, hỏi lại |
| 400 variantIds khi nhiều giải | chọn cự ly chỉ được khi đúng 1 giải | tách mã theo giải |
| 400 giải chưa đồng bộ Haravan | giải chưa nối Haravan | báo chủ giải |
| 403 | thiếu quyền quản trị hoặc token Haravan thiếu quyền | dừng, không thử lại |
| 429 | quá giới hạn gọi Haravan | script tự chờ |

- Mã quá hạn vẫn giữ trạng thái "active" trên hệ quản trị → kiểm Haravan mới biết thật.
- Danh sách giải của mẫu sinh nhật nằm ở hằng `BIRTHDAY_RACE_CODES` trong `make_discount.py`; mở hay đóng giải thì sửa (lưu phiên bản mới, không ghi đè) và báo người quản lý mẫu Zalo sinh nhật đổi theo.

## 6. Nguồn của bản tự đủ
Bốn script chép từ bộ công cụ `sky-paths-quan-tri-giai` bản 1.1.10 (ngày 12/12/2026): `sky-haravan-api`, `sky-tao-ma-giam-gia`, `sky-lay-du-lieu-he-quan-tri`, `sky-luat-lam-viec`; chỉ đổi dòng nạp thư viện để chạy được trong cùng thư mục. Khi bộ công cụ gốc cập nhật thì chép lại.
