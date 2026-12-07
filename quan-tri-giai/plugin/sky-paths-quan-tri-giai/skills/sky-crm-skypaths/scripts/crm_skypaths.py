#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
crm_skypaths.py — đọc CRM Sky Paths (admin.skypaths.vn). Cùng nền máy chủ với admin.racejungle.com,
nên dùng lại bộ đăng nhập của skill sky-lay-du-lieu-he-quan-tri (tự làm mới phiên, không in token).

Khoá: sky_khoa.py → biến SP_ADMIN_EMAIL/SP_ADMIN_PASSWORD → Keychain 'skypaths-crm-email' + 'skypaths-crm'
      → tệp {{SKY_SEC_DIR}}/sp_admin_crm_secret.json {"email","password"}.

Lệnh (chỉ ĐỌC):
  python3 crm_skypaths.py kiem                      # đăng nhập thử, đếm giải
  python3 crm_skypaths.py giai                      # danh sách giải (id, code, tên, trạng thái)
  python3 crm_skypaths.py dang-ky --giai UTHG2027 [--chi-thanh-cong]
  python3 crm_skypaths.py goi /api/v1/<đường>       # GET tự do, lật hết trang nếu có data/hasNextPage

Việc GHI (giá đợt, mã, đại lý...) dùng đường của sky-quan-tri-dai-ly / sky-tao-ma-giam-gia với RJ_ADMIN_BASE trỏ sang
admin.skypaths.vn — chỉ sau khi chủ giải duyệt từng lần.
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "sky-lay-du-lieu-he-quan-tri", "scripts"))
import get_race_data as g  # noqa: E402

g.dung_he("sp")


def in_json(x):
    print(json.dumps(x, ensure_ascii=False, indent=1, default=str))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("viec"); ap.add_argument("duong", nargs="?")
    ap.add_argument("--giai"); ap.add_argument("--chi-thanh-cong", action="store_true")
    a = ap.parse_args()
    s = g.Session(*g.load_creds("sp"))
    if a.viec == "kiem":
        rs = s.get_all("/api/v1/races", limit=50)
        in_json({"may_chu": g.BASE, "dang_nhap": "được", "so_giai": len(rs)})
    elif a.viec == "giai":
        in_json([{k: r.get(k) for k in ("id", "code", "name", "status", "startDate")} for r in s.get_all("/api/v1/races", limit=50)])
    elif a.viec == "dang-ky":
        rid, _ = g.resolve_id(s, a.giai)
        rows = s.get_all(f"/api/v1/registrations?raceId={rid}", limit=100)
        if a.chi_thanh_cong:
            rows = [r for r in rows if r.get("status") == "CONFIRMED"]
        in_json(rows)
    elif a.viec == "goi" and a.duong:
        in_json(s.get(a.duong))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
