---
name: create-discount-code
description: Tạo MÃ GIẢM GIÁ Race Jungle qua API backend admin.racejungle.com (POST /api/v1/agencies/discounts — mã tạo trên Haravan rồi lưu DB), REST thuần, KHÔNG cần Chrome. Dùng khi cần "tạo mã giảm giá", "tạo mã khuyến mại", "tạo mã sinh nhật", "tạo voucher/discount cho giải/đại lý". Có preset 'birthday' (20% UTCB+CPJP, không giới hạn, gắn đại lý nhà) để thay việc tạo mã qua Haravan UI trong task RJ Birthday Mail. TẠO MÃ = HÀNH ĐỘNG GHI → mặc định chỉ preview, phải xác nhận (--yes) mới thực thi; KHÔNG tự tạo hàng loạt mà chưa được duyệt. Cần role Admin. Dùng lại auth của skill get-race-data.
---

# create-discount-code — Tạo mã giảm giá qua API (thay Haravan UI)

Tạo mã giảm giá bằng **API backend** thay vì thao tác Haravan UI thủ công (nhiều bẫy). Endpoint tạo mã **trên Haravan trước** rồi lưu về DB RJ → mã dùng được ngay ở checkout Haravan.

## ⚠️ An toàn (BẮT BUỘC)
- **TẠO MÃ = HÀNH ĐỘNG GHI** (tạo discount thật trên Haravan, khách dùng được ngay). Script `make_discount.py` mặc định **chỉ IN PREVIEW**; phải thêm `--yes` mới thực thi.
- Agent/skill khác gọi phải **hỏi xác nhận trước** khi tạo. Trong scheduled task: chỉ tạo mã theo cấu hình đã được CEO duyệt (preset), KHÔNG tự phát sinh mã ngoài phạm vi.
- **Chạy trên MÁY HOST** (Desktop Commander) — sandbox bị proxy chặn admin (403). Cần **role Admin** (403=không đủ quyền → dừng, không retry).
- Auth/creds dùng chung skill get-race-data (`get-race-data/references/secret.local.json` hoặc env). KHÔNG in token đầy đủ, KHÔNG lưu mật khẩu.

## Endpoint (chi tiết: get-race-data/references/api.md mục 2c)
`POST /api/v1/agencies/discounts` — body chính: `agencyId`✅, `discountType`✅(fixed_amount|percentage), `value`✅, `code`(trống=tự sinh, HOA), `raceIds`[](trống=mọi giải), `usageLimit`(trống=không giới hạn), `minOrderAmount`, `variantIds`[](chỉ khi raceIds đúng 1 giải), `buyerIds`[], `startsAt`/`endsAt`(ISO), `note`. → 201 `{id, code, haravanDiscountId, status:"active", …}`.
- Lỗi: 400 mã trùng | 400 variantIds mà raceIds≠1 giải | 400 giải chưa đồng bộ Haravan | 404 race | 403 không Admin.

## Đại lý gắn mã
- Mã **marketing/sinh nhật** (mã chung, không thuộc reseller) → gắn **đại lý NHÀ** để tránh phát sinh hoa hồng: `Platform (Web)` (code PLATFORM) hoặc `Official Website (RJ.com)-Haravan` (AG42C6DA75). Mặc định preset birthday = `Platform (Web)`; đổi bằng `--agency`.
- Mã **của đại lý reseller** (vd HOÀ RJ) → gắn đúng đại lý đó (họ được hoa hồng theo mã).

## Preset 'birthday' (cấu hình mã sinh nhật RJ đã chốt)
`--preset birthday` = **20%** (percentage), **KHÔNG giới hạn số lần** (bỏ usage-limit), áp **UTCB2026 + CPJP2026** (raceIds → đúng 2 Haravan product 1067775552 + 1065288603), gắn **đại lý nhà**. Chỉ cần thêm `--code HPBD-DDMM-XXXX --starts-at … --ends-at …`.
> Cập nhật `BIRTHDAY_RACE_CODES` trong `scripts/make_discount.py` khi mở/đóng bán giải (26/07: FSP đã đóng ĐK → chỉ còn UTCB+CPJP).

## Dùng script (host)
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
Kết quả (JSON) gồm `code` + `haravanDiscountId` + `id` → dùng để ghi lại (vd cập nhật `birthday_codes.csv` status `CREATED:<haravanDiscountId>`).

## Áp dụng cho task RJ Birthday Mail
Thay Bước tạo mã Haravan-UI trong [[project-rj-birthday-mail]] bằng lệnh preset trên: mỗi ngày lấy dòng mã hôm nay (và buffer ngày mai) trong `birthday_codes.csv`, gọi `make_discount.py --preset birthday --code <HPBD-DDMM-XXXX> --starts-at <0h ngày SN> --ends-at <+3 ngày> --yes`, rồi ghi `haravanDiscountId` trả về vào CSV. Bỏ toàn bộ playbook Chrome UI (đỡ bẫy SPA/hết phiên). ⚠️ Trước khi chuyển hẳn, tạo **1 mã kiểm thử** và soát trên Haravan (đúng 20%/2 sản phẩm/không giới hạn) — vì preset chưa từng chạy thật qua API.

## Liên quan
`get-race-data` (auth + create_agency_discount), [[reference-rj-get-race-data-skill]], [[project-rj-birthday-mail]], [[reference-rj-admin-crm]]. KHÔNG lưu mật khẩu vào memory.
