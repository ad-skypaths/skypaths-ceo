#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sky-tao-ma-giam-gia — tạo MÃ GIẢM GIÁ qua API admin.racejungle.com (POST /api/v1/agencies/discounts).
Dùng lại Session + create_agency_discount trong skill sky-lay-du-lieu-he-quan-tri (một nguồn chuẩn duy nhất cho xác thực).
Chạy trên máy Mac hoặc máy ảo đám mây. Khoá lấy qua sky_khoa.py (Keychain → Sky's SEC). Cần quyền quản trị.

⚠️ TẠO MÃ = HÀNH ĐỘNG GHI (tạo mã trên Haravan + lưu cơ sở dữ liệu) → mặc định chỉ IN BẢN XEM TRƯỚC; phải thêm --yes mới thực thi.

Mẫu cài sẵn 'birthday' = cấu hình mã sinh nhật RJ đã chốt: 20% (percentage), KHÔNG giới hạn số lần,
áp cho 2 giải UTCB2026 + CPJP2026 (ứng với đúng 2 sản phẩm Haravan), gắn vào ĐẠI LÝ NHÀ (không hoa hồng).
"""
import os, sys, json, argparse, datetime

# 1.1.10: lấy script dùng chung từ skill anh em trong CÙNG plugin (trước đây ghi cứng đường dẫn máy Mac cũ, cài plugin là gãy)
GRD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sky-lay-du-lieu-he-quan-tri", "scripts")
sys.path.insert(0, GRD)
import get_race_data as g  # Session, load_creds, resolve_id, create_agency_discount, resolve_agency

# Đại lý NHÀ để gắn mã marketing/sinh nhật (không phải đại lý bán lại → không hoa hồng). Đổi bằng --agency nếu cần.
HOUSE_AGENCY_DEFAULT = "Platform (Web)"   # mã PLATFORM (a1a24853-…)
# Giải áp mã sinh nhật (cập nhật khi mở/đóng bán giải). 26/07: chỉ UTCB2026 + CPJP2026 (FSP đã đóng đăng ký).
BIRTHDAY_RACE_CODES = ["UTCB2026", "CPJP2026"]

def resolve_race_ids(s, codes):
    ids=[]
    for c in codes:
        rid,_=g.resolve_id(s, c); ids.append(rid)
    return ids

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--preset", choices=["birthday"], help="Cấu hình sẵn (birthday=20%% UTCB+CPJP, đại lý nhà)")
    ap.add_argument("--agency", help="Đại lý: UUID | code (AG…/PLATFORM) | tên. Mặc định preset birthday = đại lý nhà.")
    ap.add_argument("--code", help="Mã (HOA). Trống=hệ thống tự sinh.")
    ap.add_argument("--value", type=float, help="Số tiền VNĐ hoặc %% tuỳ discount-type")
    ap.add_argument("--discount-type", choices=["fixed_amount","percentage"])
    ap.add_argument("--race-codes", help="CODE giải, phân tách phẩy (vd UTCB2026,CPJP2026). Trống=mọi giải.")
    ap.add_argument("--usage-limit", type=int, help="Số lần tối đa. Bỏ trống = KHÔNG giới hạn.")
    ap.add_argument("--min-order", type=float)
    ap.add_argument("--starts-at"); ap.add_argument("--ends-at")   # ISO 8601, ví dụ 2026-07-27T00:00:00Z
    ap.add_argument("--note")
    ap.add_argument("--yes", action="store_true", help="XÁC NHẬN thực thi (GHI Haravan+DB). Bỏ = chỉ preview.")
    a=ap.parse_args()

    s=g.Session(*g.load_creds())

    # ---- Áp mẫu cài sẵn ----
    agency = a.agency
    dtype  = a.discount_type
    value  = a.value
    rcodes = [x.strip() for x in a.race_codes.split(",")] if a.race_codes else None
    if a.preset=="birthday":
        agency = agency or HOUSE_AGENCY_DEFAULT
        dtype  = dtype or "percentage"
        value  = 20.0 if value is None else value
        rcodes = rcodes or list(BIRTHDAY_RACE_CODES)
        # usage-limit để trống = không giới hạn (đúng cấu hình đã chốt)
    if not agency or value is None or not dtype:
        raise SystemExit("Cần --agency, --value, --discount-type (hoặc dùng --preset birthday).")

    ag = g.resolve_agency(s, agency)
    race_ids = resolve_race_ids(s, rcodes) if rcodes else None

    preview={"agency":ag.get("name"),"agencyId":ag["id"],"code":a.code or "(auto)","discountType":dtype,
             "value":value,"raceCodes":rcodes or "MỌI GIẢI","raceIds":race_ids,"usageLimit":a.usage_limit,
             "minOrderAmount":a.min_order,"startsAt":a.starts_at,"endsAt":a.ends_at,"note":a.note}
    sys.stderr.write("[create-discount] SẼ TẠO:\n"+json.dumps(preview,ensure_ascii=False,indent=1)+"\n")

    if not a.yes:
        raise SystemExit("⚠️ HÀNH ĐỘNG GHI (tạo mã Haravan+DB). Thêm --yes để thực thi. (Đang chỉ preview.)")

    res=g.create_agency_discount(
        s, ag["id"], value, discount_type=dtype, code=a.code, race_ids=race_ids,
        usage_limit=a.usage_limit, min_order=a.min_order, starts_at=a.starts_at,
        ends_at=a.ends_at, note=a.note)
    out={k:res.get(k) for k in ["id","code","haravanDiscountId","agencyId","discountType","value","usageLimit","raceIds","status","startsAt","endsAt"]}
    print(json.dumps(out, ensure_ascii=False, default=str))

if __name__=="__main__":
    main()
