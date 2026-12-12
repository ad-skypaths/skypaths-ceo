#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
haravan_api.py — gọi thẳng API Haravan (cửa hàng sky-paths.myharavan.com) bằng token ứng dụng riêng "Admin Skypaths".
Chỉ dùng thư viện chuẩn. Chạy được trên máy Mac và máy ảo đám mây.

Khoá: sky-luat-lam-viec/scripts/sky_khoa.py → biến HARAVAN_TOKEN → Keychain mục 'haravan-token'
      → tệp {{SKY_SEC_DIR}}/haravan_token.txt. KHÔNG in token.

ĐỌC (an toàn, chạy ngay):
  python3 haravan_api.py kiem                          # thử token: đếm sản phẩm, đơn, mã
  python3 haravan_api.py san-pham [--id ID]            # danh sách / một sản phẩm (kèm các cự ly = variants)
  python3 haravan_api.py ma-giam-gia [--code MA]       # danh sách / tìm một mã
  python3 haravan_api.py don [--tu 2026-12-01] [--thanh-toan paid] [--trang-thai any]
  python3 haravan_api.py khach --tim "tu khoa"
  python3 haravan_api.py goi GET /com/products/count.json   # gọi tự do, chỉ GET

GHI (mặc định CHỈ IN BẢN XEM TRƯỚC; thêm --yes mới gửi):
  python3 haravan_api.py tao-ma --code SINHNHAT15 --loai percentage --gia-tri 15 \
      --bat-dau 2026-12-08T00:00:00+07:00 --ket-thuc 2026-12-11T00:00:00+07:00 [--so-lan 1] [--san-pham ID,ID] [--yes]
  python3 haravan_api.py bat-ma --id ID [--yes]  |  tat-ma --id ID [--yes]  |  xoa-ma --id ID [--yes]
  python3 haravan_api.py sua-san-pham --id ID --json tep.json [--yes]   # tep.json = {"product": {...}}

Giới hạn Haravan: thùng 80 lượt, rò 4 lượt/giây; hết lượt trả 429 + Retry-After → script tự chờ rồi thử lại.
"""
import argparse, json, os, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # bản tự đủ: sky_khoa.py cùng thư mục
import sky_khoa  # noqa: E402

BASE = os.environ.get("HARAVAN_API_BASE", "https://apis.haravan.com")
_TOKEN = None


def goi(method, path, body=None, params=None, lan=0):
    global _TOKEN
    if _TOKEN is None:
        _TOKEN = sky_khoa.khoa("haravan")
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + _TOKEN)
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode()
            muc = r.headers.get("X-Haravan-Api-Call-Limit")
            if muc:
                da, tran = (int(x) for x in muc.split("/"))
                if da >= tran - 5:
                    time.sleep(2)
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        if e.code == 429 and lan < 5:
            time.sleep(float(e.headers.get("Retry-After") or 2))
            return goi(method, path, body, params, lan + 1)
        noi_dung = e.read().decode(errors="replace")[:500]
        if e.code == 401:
            sys.exit("401: token Haravan sai hoặc đã bị thu hồi. Lấy lại token ở ứng dụng riêng 'Admin Skypaths' rồi lưu lại bằng luu-key.sh.")
        if e.code == 403:
            sys.exit(f"403: token thiếu quyền cho {path}. Cần thêm quyền (scope) tương ứng cho ứng dụng riêng. Chi tiết: {noi_dung}")
        sys.exit(f"{method} {path} -> {e.code}: {noi_dung}")


def lay_het(path, khoa_ds, params=None, limit=50):
    """Lật hết các trang (page=1,2,...) tới khi trang trả ít hơn limit."""
    p = dict(params or {}); p["limit"] = limit; ra = []; trang = 1
    while True:
        p["page"] = trang
        ds = goi("GET", path, params=p).get(khoa_ds, [])
        ra += ds
        if len(ds) < limit:
            return ra
        trang += 1


def in_json(x):
    print(json.dumps(x, ensure_ascii=False, indent=1, default=str))


def ghi(method, path, body, yes):
    sys.stderr.write(f"[haravan] SẼ GỬI: {method} {path}\n" + (json.dumps(body, ensure_ascii=False, indent=1) + "\n" if body else ""))
    if not yes:
        sys.exit("⚠️ HÀNH ĐỘNG GHI lên cửa hàng thật. Đang chỉ xem trước; thêm --yes để gửi.")
    in_json(goi(method, path, body))


def main():
    ap = argparse.ArgumentParser(description="API Haravan cho Sky Paths")
    ap.add_argument("viec")
    ap.add_argument("thua", nargs="*")
    ap.add_argument("--id"); ap.add_argument("--code"); ap.add_argument("--tim")
    ap.add_argument("--tu", help="ngày bắt đầu lọc đơn, ví dụ 2026-12-01")
    ap.add_argument("--thanh-toan", help="pending|paid|partially_paid|refunded|voided|partially_refunded")
    ap.add_argument("--trang-thai", default="any", help="open|closed|cancelled|any")
    ap.add_argument("--loai", choices=["fixed_amount", "percentage"])
    ap.add_argument("--gia-tri", type=float)
    ap.add_argument("--bat-dau"); ap.add_argument("--ket-thuc")
    ap.add_argument("--so-lan", type=int, help="số lần dùng tối đa; bỏ trống = không giới hạn")
    ap.add_argument("--san-pham", help="mã sản phẩm áp dụng, cách nhau dấu phẩy; bỏ trống = cả cửa hàng")
    ap.add_argument("--json", help="tệp JSON thân yêu cầu")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    v = a.viec

    if v == "kiem":
        in_json({"san_pham": goi("GET", "/com/products/count.json").get("count"),
                 "don": goi("GET", "/com/orders/count.json", params={"status": "any"}).get("count"),
                 "ma_giam_gia_trang_1": len(goi("GET", "/com/discounts.json", params={"limit": 50}).get("discounts", []))})
    elif v == "san-pham":
        in_json(goi("GET", f"/com/products/{a.id}.json") if a.id else
                [{"id": p["id"], "title": p.get("title"), "published": p.get("published_at") is not None,
                  "variants": [{"id": x["id"], "title": x.get("title"), "price": x.get("price"),
                                "ton_kho": x.get("inventory_quantity")} for x in p.get("variants", [])]}
                 for p in lay_het("/com/products.json", "products")])
    elif v == "ma-giam-gia":
        in_json(goi("GET", "/com/discounts.json", params={"code": a.code}) if a.code else lay_het("/com/discounts.json", "discounts"))
    elif v == "don":
        p = {"status": a.trang_thai}
        if a.tu: p["created_at_min"] = a.tu
        if a.thanh_toan: p["financial_status"] = a.thanh_toan
        in_json(lay_het("/com/orders.json", "orders", p))
    elif v == "khach":
        in_json(goi("GET", "/com/customers/search.json", params={"query": a.tim or "", "limit": 50}))
    elif v == "goi":
        if len(a.thua) != 2 or a.thua[0].upper() != "GET":
            sys.exit("Lệnh 'goi' chỉ cho GET: goi GET /com/<đường>.json")
        in_json(goi("GET", a.thua[1]))
    elif v == "tao-ma":
        if not (a.code and a.loai and a.gia_tri is not None):
            sys.exit("Cần --code, --loai, --gia-tri")
        d = {"code": a.code.upper(), "discount_type": a.loai, "value": a.gia_tri}
        if a.bat_dau: d["starts_at"] = a.bat_dau
        if a.ket_thuc: d["ends_at"] = a.ket_thuc
        if a.so_lan: d["usage_limit"] = a.so_lan
        if a.san_pham:
            d["applies_to_resource"] = "product"
            d["entitled_product_ids"] = [int(x) for x in a.san_pham.split(",")]
        ghi("POST", "/com/discounts.json", {"discount": d}, a.yes)
    elif v in ("bat-ma", "tat-ma"):
        ghi("PUT", f"/com/discounts/{a.id}/{'enable' if v == 'bat-ma' else 'disable'}.json", None, a.yes)
    elif v == "xoa-ma":
        ghi("DELETE", f"/com/discounts/{a.id}.json", None, a.yes)
    elif v == "sua-san-pham":
        ghi("PUT", f"/com/products/{a.id}.json", json.load(open(a.json, encoding="utf-8")), a.yes)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
