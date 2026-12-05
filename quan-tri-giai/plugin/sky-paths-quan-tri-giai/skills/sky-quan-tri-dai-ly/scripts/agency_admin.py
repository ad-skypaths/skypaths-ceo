#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Race Jungle — Quản trị ĐẠI LÝ qua API phía máy chủ admin.racejungle.com (gọi thẳng API, urllib).
Chạy TRÊN MÁY GỐC (môi trường cách ly bị bộ trung chuyển mạng chặn admin.racejungle.com).
Xác thực: đăng nhập + tự làm mới token (xoay vòng refreshToken). Thông tin đăng nhập: biến môi trường RJ_ADMIN_EMAIL/PASSWORD
hoặc references/secret.local.json {email,password} (KHÔNG ghi cứng trong mã, KHÔNG đưa vào .skill).
Hành động GHI (create/update/delete/discount/short-link) cần cờ --yes; không có --yes = chỉ xem trước.
"""
import argparse, json, os, sys, time, urllib.request, urllib.error, urllib.parse

BASE = os.environ.get("RJ_API_BASE", "https://admin.racejungle.com/api/v1")
PUBLIC_BASE = os.environ.get("RJ_PUBLIC_BASE", "https://runner.racejungle.com")
HERE = os.path.dirname(os.path.abspath(__file__))
SECRET = os.path.join(HERE, "..", "references", "secret.local.json")

_state = {"token": None, "refresh": None, "expires": 0}


def _creds():
    e, p = os.environ.get("RJ_ADMIN_EMAIL"), os.environ.get("RJ_ADMIN_PASSWORD")
    if e and p:
        return e, p
    try:
        d = json.load(open(SECRET, encoding="utf-8"))
        return d["email"], d["password"]
    except Exception:
        sys.exit("Thiếu credentials: set env RJ_ADMIN_EMAIL/RJ_ADMIN_PASSWORD hoặc tạo references/secret.local.json")


def _raw(method, path, token=None, body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(BASE + path, data=data, method=method)
    r.add_header("Content-Type", "application/json")
    if token:
        r.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(r, timeout=40) as resp:
            raw = resp.read().decode()
            return resp.status, (json.loads(raw) if raw else None)
    except urllib.error.HTTPError as e:
        raw = e.read().decode()
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, raw


def login():
    e, p = _creds()
    st, js = _raw("POST", "/auth/email/login", body={"email": e, "password": p})
    if st != 200:
        sys.exit(f"Login lỗi {st}: {js}")
    _state.update(token=js["token"], refresh=js["refreshToken"], expires=js.get("tokenExpires", 0))


def refresh():
    st, js = _raw("POST", "/auth/refresh", token=_state["refresh"])
    if st == 200 and js.get("token"):
        _state.update(token=js["token"], refresh=js["refreshToken"], expires=js.get("tokenExpires", 0))
        return True
    return False


def api(method, path, body=None):
    if not _state["token"]:
        login()
    elif _state["expires"] and time.time() * 1000 >= _state["expires"] - 60000:
        if not refresh():
            login()
    st, js = _raw(method, path, token=_state["token"], body=body)
    if st == 401:
        if not refresh():
            login()
        st, js = _raw(method, path, token=_state["token"], body=body)
    return st, js


def out(x):
    print(json.dumps(x, ensure_ascii=False, indent=2))


# ---------- ĐẠI LÝ ----------
def list_agencies(a):
    q = f"/agencies?page={a.page}&limit={a.limit}"
    if a.search:
        q += "&filters=" + urllib.parse.quote(json.dumps({"search": a.search}))
    q += "&sort=" + urllib.parse.quote(json.dumps([{"orderBy": "createdAt", "order": "DESC"}]))
    st, js = api("GET", q)
    if a.raw:
        return out({"status": st, "data": js})
    print(f"[agencies] status {st} · total {js.get('total') if isinstance(js,dict) else '?'}")
    for ag in (js.get("data", []) if isinstance(js, dict) else []):
        print(f"  {ag.get('code'):<12} {ag.get('id')}  {ag.get('name')}  | affiliate={ag.get('affiliateCode')} | login={ag.get('hasLoginAccount')}")


def get_agency(a):
    st, js = api("GET", f"/agencies/{a.id}")
    out({"status": st, "agency": js})


def create_agency(a):
    body = {"name": a.name}
    if a.description:
        body["description"] = a.description
    if a.contact_email:
        body["contactEmail"] = a.contact_email      # phải đúng định dạng email; KHÔNG gửi chuỗi rỗng
    if a.contact_phone:
        body["contactPhone"] = a.contact_phone
    if not a.yes:
        return out({"PREVIEW (chưa tạo, thêm --yes để ghi)": True, "POST /agencies": body})
    st, js = api("POST", "/agencies", body=body)
    out({"status": st, "created": js})


def update_agency(a):
    body = {}
    for k, v in [("name", a.name), ("description", a.description), ("affiliateCode", a.affiliate),
                 ("bankName", a.bank_name), ("bankAccountNumber", a.bank_account),
                 ("bankAccountName", a.bank_account_name), ("bankBranch", a.bank_branch),
                 ("bankQrImageUrl", a.bank_qr)]:
        if v is not None:
            body[k] = v
    # contactEmail/contactPhone: truyền "" để XOÁ (gửi null); có giá trị thì gửi thẳng.
    # KHÔNG gửi chuỗi rỗng lên (contactEmail rỗng => 400).
    for k, v in [("contactEmail", a.contact_email), ("contactPhone", a.contact_phone)]:
        if v is not None:
            body[k] = (None if v == "" else v)
    if not body:
        sys.exit("Không có field nào để cập nhật.")
    if not a.yes:
        return out({"PREVIEW (chưa sửa, thêm --yes)": True, f"PATCH /agencies/{a.id}": body})
    st, js = api("PATCH", f"/agencies/{a.id}", body=body)
    out({"status": st, "updated": js})


def delete_agency(a):
    if not a.yes:
        return out({"PREVIEW": True, "WARNING": "XOÁ đại lý = cascade xoá mã giảm giá + dữ liệu liên quan, KHÔNG undo. Thêm --yes để xoá.",
                    "DELETE /agencies/": a.id})
    st, js = api("DELETE", f"/agencies/{a.id}")
    out({"status": st, "deleted": a.id, "resp": js})


# ---------- MÃ GIẢM GIÁ ----------
def list_discounts(a):
    st, js = api("GET", f"/agencies/discounts?agencyId={a.agency}&page={a.page}&limit={a.limit}")
    out({"status": st, "discounts": js})


def create_discount(a):
    body = {"agencyId": a.agency, "discountType": a.type, "value": a.value}
    if a.code:
        body["code"] = a.code
    if a.race_ids:
        body["raceIds"] = a.race_ids
    if a.variant_ids:
        body["variantIds"] = a.variant_ids
    if a.usage_limit is not None:
        body["usageLimit"] = a.usage_limit
    if a.min_order is not None:
        body["minOrderAmount"] = a.min_order
    if a.starts:
        body["startsAt"] = a.starts
    if a.ends:
        body["endsAt"] = a.ends
    if a.note:
        body["note"] = a.note
    if not a.yes:
        return out({"PREVIEW (chưa tạo, thêm --yes)": True, "POST /agencies/discounts": body})
    st, js = api("POST", "/agencies/discounts", body=body)
    out({"status": st, "created": js})


# ---------- GIẢI / ĐƯỜNG DẪN / VẬN ĐỘNG VIÊN ----------
def list_races(a):
    st, js = api("GET", "/races?page=1&limit=100")
    rows = [{"code": r.get("code"), "id": r.get("id"), "name": r.get("name"), "status": r.get("status")}
            for r in (js.get("data", []) if isinstance(js, dict) else []) if r.get("code")]
    out({"status": st, "races": rows})


def reg_link(a):
    path = f"/registration-runner/{a.agency}/race/{a.race}"
    url = PUBLIC_BASE + path
    result = {"reg_link": url}
    if a.short:
        if not a.yes:
            result["short_link"] = "PREVIEW — thêm --yes để tạo short-link"
        else:
            st, js = api("POST", "/short-links", body={"targetPath": path})
            code = js.get("code") if isinstance(js, dict) else None
            result["short_link"] = (PUBLIC_BASE + "/s/" + code) if code else {"status": st, "resp": js}
    out(result)


def list_registrations(a):
    reg, page = [], 1
    while True:
        st, js = api("GET", f"/registrations?raceId={a.race}&page={page}&limit=100" + (f"&status={a.status}" if a.status else ""))
        if not isinstance(js, dict):
            return out({"status": st, "resp": js})
        reg += js.get("data", [])
        if not js.get("hasNextPage"):
            break
        page += 1
    out({"total": len(reg), "registrations": reg})


def main():
    # bộ đọc cha (parent) chứa cờ toàn cục để --yes/--raw chạy được cả TRƯỚC lẫn SAU lệnh con
    gp = argparse.ArgumentParser(add_help=False)
    gp.add_argument("--yes", action="store_true", help="Xác nhận thực thi hành động GHI")
    gp.add_argument("--raw", action="store_true")
    p = argparse.ArgumentParser(description="RJ quản trị đại lý qua API", parents=[gp])
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("list-agencies", parents=[gp]); s.add_argument("--search"); s.add_argument("--page", type=int, default=1); s.add_argument("--limit", type=int, default=50); s.set_defaults(fn=list_agencies)
    s = sub.add_parser("get-agency", parents=[gp]); s.add_argument("id"); s.set_defaults(fn=get_agency)
    s = sub.add_parser("create-agency", parents=[gp]); s.add_argument("--name", required=True); s.add_argument("--description"); s.add_argument("--contact-email"); s.add_argument("--contact-phone"); s.set_defaults(fn=create_agency)
    s = sub.add_parser("update-agency", parents=[gp]); s.add_argument("id"); s.add_argument("--name"); s.add_argument("--description"); s.add_argument("--affiliate"); s.add_argument("--contact-email"); s.add_argument("--contact-phone"); s.add_argument("--bank-name"); s.add_argument("--bank-account"); s.add_argument("--bank-account-name"); s.add_argument("--bank-branch"); s.add_argument("--bank-qr"); s.set_defaults(fn=update_agency)
    s = sub.add_parser("delete-agency", parents=[gp]); s.add_argument("id"); s.set_defaults(fn=delete_agency)
    s = sub.add_parser("list-discounts", parents=[gp]); s.add_argument("--agency", required=True); s.add_argument("--page", type=int, default=1); s.add_argument("--limit", type=int, default=50); s.set_defaults(fn=list_discounts)
    s = sub.add_parser("create-discount", parents=[gp]); s.add_argument("--agency", required=True); s.add_argument("--code"); s.add_argument("--type", required=True, choices=["fixed_amount", "percentage"]); s.add_argument("--value", required=True, type=float); s.add_argument("--race-ids", nargs="*", default=[]); s.add_argument("--variant-ids", nargs="*", default=[]); s.add_argument("--usage-limit", type=int); s.add_argument("--min-order", type=int); s.add_argument("--starts"); s.add_argument("--ends"); s.add_argument("--note"); s.set_defaults(fn=create_discount)
    s = sub.add_parser("list-races", parents=[gp]); s.set_defaults(fn=list_races)
    s = sub.add_parser("reg-link", parents=[gp]); s.add_argument("--agency", required=True, help="agencyCode (vd AG8F3K2QZ)"); s.add_argument("--race", required=True); s.add_argument("--short", action="store_true"); s.set_defaults(fn=reg_link)
    s = sub.add_parser("list-registrations", parents=[gp]); s.add_argument("--race", required=True); s.add_argument("--status"); s.set_defaults(fn=list_registrations)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
