---
name: sky-tao-ma-giam-gia
description: Tạo MÃ GIẢM GIÁ Race Jungle qua API máy chủ admin.racejungle.com (POST /api/v1/agencies/discounts — mã tạo trên Haravan rồi lưu cơ sở dữ liệu), gọi API trực tiếp, KHÔNG cần Chrome. Dùng khi cần "tạo mã giảm giá", "tạo mã khuyến mại", "tạo mã sinh nhật", "tạo voucher/discount cho giải/đại lý". Có mẫu cài sẵn 'birthday' (20% UTCB+CPJP, không giới hạn, gắn đại lý nhà) để thay việc tạo mã trên giao diện Haravan trong task RJ Birthday Mail. TẠO MÃ = HÀNH ĐỘNG GHI → mặc định chỉ xem trước, phải xác nhận (--yes) mới thực thi; KHÔNG tự tạo hàng loạt mà chưa được duyệt. Cần quyền quản trị. Dùng lại phần xác thực của skill sky-lay-du-lieu-he-quan-tri.
---

# sky-tao-ma-giam-gia — Tạo mã giảm giá qua API (thay giao diện Haravan)

Tạo mã giảm giá bằng **API máy chủ** thay vì thao tác thủ công trên giao diện Haravan (nhiều bẫy). Đường dẫn API tạo mã **trên Haravan trước** rồi lưu về cơ sở dữ liệu RJ → mã dùng được ngay ở trang thanh toán Haravan.

## ⚠️ An toàn (BẮT BUỘC)
- **TẠO MÃ = HÀNH ĐỘNG GHI** (tạo mã giảm giá thật trên Haravan, khách dùng được ngay). Script `make_discount.py` mặc định **chỉ IN BẢN XEM TRƯỚC**; phải thêm `--yes` mới thực thi.
- Agent/skill khác gọi phải **hỏi xác nhận trước** khi tạo. Trong tác vụ hẹn giờ: chỉ tạo mã theo cấu hình đã được Tổng giám đốc duyệt (mẫu cài sẵn), KHÔNG tự phát sinh mã ngoài phạm vi.
- **Chạy ở đâu:** Máy Mac hoặc máy ảo đám mây đều được (07/12/2026 đã thử: máy chủ trả lời từ đám mây, không còn bị chặn 403 Tunnel; trước đó phải chạy trên máy Tổng giám đốc). Trên máy ảo đám mây không có Keychain: cần biến môi trường hoặc tệp khoá. Cần **quyền quản trị** (403 = không đủ quyền → dừng, không thử lại).
- Xác thực và thông tin đăng nhập dùng chung skill sky-lay-du-lieu-he-quan-tri (khoá lấy qua `sky-luat-lam-viec/scripts/sky_khoa.py`: biến môi trường `RJ_ADMIN_EMAIL` / `RJ_ADMIN_PASSWORD` → Keychain máy Mac → tệp `{{SKY_SEC_DIR}}/rj_admin_crm_secret.json` `{ "email": "...", "password": "..." }` → tệp cũ `references/secret.local.json` (vẫn đọc để máy đang chạy không gãy)). KHÔNG in token đầy đủ, KHÔNG lưu mật khẩu.

## Đường dẫn API (chi tiết: sky-lay-du-lieu-he-quan-tri/references/api.md mục 2c)
`POST /api/v1/agencies/discounts` — thân yêu cầu chính: `agencyId`✅, `discountType`✅(fixed_amount|percentage), `value`✅, `code`(trống=tự sinh, HOA), `raceIds`[](trống=mọi giải), `usageLimit`(trống=không giới hạn), `minOrderAmount`, `variantIds`[](chỉ khi raceIds đúng 1 giải), `buyerIds`[], `startsAt`/`endsAt`(ISO), `note`. → 201 `{id, code, haravanDiscountId, status:"active", …}`.
- Lỗi: 400 mã trùng | 400 variantIds mà raceIds≠1 giải | 400 giải chưa đồng bộ Haravan | 404 không thấy giải | 403 không có quyền quản trị.

## Đại lý gắn mã
- Mã **marketing/sinh nhật** (mã chung, không thuộc đại lý bán lại) → gắn **đại lý NHÀ** để tránh phát sinh hoa hồng: `Platform (Web)` (mã PLATFORM) hoặc `Official Website (RJ.com)-Haravan` (AG42C6DA75). Mặc định mẫu cài sẵn birthday = `Platform (Web)`; đổi bằng `--agency`.
- Mã **của đại lý bán lại** (ví dụ HOÀ RJ) → gắn đúng đại lý đó (họ được hoa hồng theo mã).

## Mẫu cài sẵn 'birthday' (cấu hình mã sinh nhật RJ đã chốt)
`--preset birthday` = **20%** (percentage), **KHÔNG giới hạn số lần** (bỏ trống usage-limit), áp **UTCB2026 + CPJP2026** (raceIds → đúng 2 sản phẩm Haravan 1067775552 + 1065288603), gắn **đại lý nhà**. Chỉ cần thêm `--code HPBD-DDMM-XXXX --starts-at … --ends-at …`.
> Cập nhật `BIRTHDAY_RACE_CODES` trong `scripts/make_discount.py` khi mở/đóng bán giải (26/07: FSP đã đóng đăng ký → chỉ còn UTCB+CPJP).

## Dùng script (trên máy thật)
```
# PREVIEW (không ghi) — luôn chạy trước để soát:
python3 scripts/make_discount.py --preset birthday --code HPBD-2707-7LL1 \
  --starts-at 2026-07-27T00:00:00Z --ends-at 2026-07-30T00:00:00Z --note "Mã sinh nhật 27/07"
# THỰC THI (ghi Haravan+DB) — thêm --yes:
python3 scripts/make_discount.py --preset birthday --code HPBD-2707-7LL1 \
  --starts-at 2026-07-27T00:00:00Z --ends-at 2026-07-30T00:00:00Z --yes

# Mã tuỳ biến cho 1 đại lý reseller:
python3 scripts/make_discount.py --agency "HOÀ RJ" --discount-type percentage --value 15 \
  --race-codes UTCB2026 --code CARERJ-UTCB26B --yes
```
Kết quả (JSON) gồm `code` + `haravanDiscountId` + `id` → dùng để ghi lại (ví dụ cập nhật `birthday_codes.csv` trạng thái `CREATED:<haravanDiscountId>`).

## Áp dụng cho task RJ Birthday Mail
Thay bước tạo mã trên giao diện Haravan trong [[project-rj-birthday-mail]] bằng lệnh mẫu cài sẵn ở trên: mỗi ngày lấy dòng mã hôm nay (và dự phòng ngày mai) trong `birthday_codes.csv`, gọi `make_discount.py --preset birthday --code <HPBD-DDMM-XXXX> --starts-at <0h ngày SN> --ends-at <+3 ngày> --yes`, rồi ghi `haravanDiscountId` trả về vào CSV. Bỏ toàn bộ sổ hướng dẫn bấm giao diện trên Chrome (đỡ bẫy trang tải động/hết phiên). ⚠️ Trước khi chuyển hẳn, tạo **1 mã kiểm thử** và soát trên Haravan (đúng 20%/2 sản phẩm/không giới hạn) — vì mẫu cài sẵn chưa từng chạy thật qua API.

## Liên quan
`sky-lay-du-lieu-he-quan-tri` (xác thực + create_agency_discount), [[reference-rj-get-race-data-skill]], [[project-rj-birthday-mail]], [[reference-rj-admin-crm]]. KHÔNG lưu mật khẩu vào bộ nhớ.
