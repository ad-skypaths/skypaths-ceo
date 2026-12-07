#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sky-lay-du-lieu-he-quan-tri — lấy đăng ký giải qua API admin.racejungle.com (gọi thẳng kiểu REST, chạy trên MÁY THẬT).
Chỉ dùng thư viện chuẩn (urllib). Xuất xlsx cần openpyxl (chỉ khi --out *.xlsx).

Thông tin đăng nhập (bản 1.1.10): lấy qua sky-luat-lam-viec/scripts/sky_khoa.py theo thứ tự
biến môi trường RJ_ADMIN_EMAIL/RJ_ADMIN_PASSWORD → Keychain máy Mac → {{SKY_SEC_DIR}}/rj_admin_crm_secret.json
→ tệp cũ references/secret.local.json. Chạy được cả trên máy Mac lẫn máy ảo đám mây (đã thử 07/12/2026: máy chủ trả lời, không còn bị chặn).
KHÔNG in token/refreshToken đầy đủ.
"""
import os, sys, json, time, argparse, urllib.request, urllib.error
BASE = os.environ.get("RJ_ADMIN_BASE", "https://admin.racejungle.com")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sky-luat-lam-viec", "scripts"))
import sky_khoa  # một chỗ lấy khoá cho cả plugin

class Session:
    def __init__(self, email, password):
        self.email=email; self.password=password
        self.token=None; self.refreshToken=None; self.tokenExpires=0
    def _raw(self, path, method="GET", body=None, auth=None):
        data=json.dumps(body).encode() if body is not None else None
        req=urllib.request.Request(BASE+path, data=data, method=method)
        req.add_header("Content-Type","application/json")
        if auth: req.add_header("Authorization","Bearer "+auth)
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            try: b=json.loads(e.read().decode())
            except Exception: b=None
            return e.code, b
    def login(self):
        st,j=self._raw("/api/v1/auth/email/login","POST",{"email":self.email,"password":self.password})
        if st!=200 or not j or "token" not in j:
            raise SystemExit(f"LOGIN FAIL status={st}")
        self._store(j); sys.stderr.write("[auth] login ok, token %s...\n"%self.token[:6])
    def refresh(self):
        st,j=self._raw("/api/v1/auth/refresh","POST",None,auth=self.refreshToken)
        if st!=200 or not j or "token" not in j:
            sys.stderr.write("[auth] refresh failed status=%s -> re-login\n"%st); self.login(); return
        self._store(j); sys.stderr.write("[auth] refreshed\n")
    def _store(self,j):
        self.token=j["token"]; self.refreshToken=j.get("refreshToken",self.refreshToken)
        self.tokenExpires=j.get("tokenExpires",0)
    def _ensure(self):
        if not self.token: self.login(); return
        if self.tokenExpires and time.time()*1000 >= self.tokenExpires-60000: self.refresh()
    def get(self, path):
        self._ensure()
        st,j=self._raw(path, auth=self.token)
        if st==401:
            self.refresh(); st,j=self._raw(path, auth=self.token)
            if st==401:
                self.login(); st,j=self._raw(path, auth=self.token)
        if st==403: raise SystemExit(f"GET {path} -> 403 Forbidden: cần role Admin (vd /agencies).")
        if st!=200: raise SystemExit(f"GET {path} -> {st}")
        return j
    def get_all(self, base_path, limit=100):
        out=[]; page=1
        while True:
            sep="&" if "?" in base_path else "?"
            j=self.get(f"{base_path}{sep}page={page}&limit={limit}")
            out+=j.get("data",[])
            if not j.get("hasNextPage") or not j.get("data"): break
            page+=1
        return out
    def post(self, path, body):
        self._ensure()
        st,j=self._raw(path,"POST",body,auth=self.token)
        if st==401:
            self.refresh(); st,j=self._raw(path,"POST",body,auth=self.token)
            if st==401:
                self.login(); st,j=self._raw(path,"POST",body,auth=self.token)
        if st==403: raise SystemExit(f"POST {path} -> 403 Forbidden: tài khoản KHÔNG phải role Admin (agencies/discounts cần Admin).")
        if st not in (200,201): raise SystemExit(f"POST {path} -> {st}: {j}")
        return j

def load_creds(he=None):
    """he='rj' = admin.racejungle.com; he='sp' = CRM Sky Paths admin.skypaths.vn.
    Bỏ trống: tự theo máy chủ đang trỏ (BASE có 'skypaths' → tài khoản Sky Paths), tránh gửi nhầm mật khẩu hệ này sang hệ kia."""
    return sky_khoa.tai_khoan(he or ("sp" if "skypaths" in BASE else "rj"))

def dung_he(he):
    """Đổi máy chủ đích cho cả mô-đun: 'rj' (Race Jungle) hoặc 'sp' (CRM Sky Paths). Hai hệ cùng nền, cùng đường API."""
    global BASE
    BASE = sky_khoa.HE_QUAN_TRI[he]["base"]
    return BASE

def races_map(s):
    rs=s.get_all("/api/v1/races",limit=50)
    return rs

def resolve_id(s, code):
    for r in races_map(s):
        if str(r.get("code")).upper()==code.upper(): return r.get("id"), r
    raise SystemExit(f"Không thấy giải code={code}")

# ---- Bổ sung thông tin đơn hàng: NGUỒN ĐƠN HÀNG + thông tin khuyến mại ----
# /api/v1/orders là danh sách TOÀN CỤC (bỏ qua raceId) → tải 1 lần, ánh xạ theo id, nối qua registration.orderId.
ORDER_FIELDS = ["order_source","order_agency","order_agency_id","order_discount_code",
                "order_discount_amount","order_channel","order_payment_method",
                "order_external_no","order_reference_id","order_landing_site","order_status"]

def orders_map(s):
    m={}
    for o in s.get_all("/api/v1/orders", limit=100):
        if o.get("id"): m[o["id"]]=o
    return m

def discount_code_map(s):
    """{(agencyId, raceId) -> 'CODE'} từ toàn bộ mã giảm giá đại lý (để suy MÃ KHUYẾN MẠI nào dùng cho đơn).
    Cần quyền quản trị; 403 → trả {} (bỏ qua, chỉ mất cột mã)."""
    m={}
    try:
        ds=s.get_all("/api/v1/agencies/discounts", limit=100)
    except SystemExit as e:
        sys.stderr.write("[discount] bỏ qua map mã (%s)\n"%e); return m
    for d in ds:
        code=d.get("code"); aid=d.get("agencyId"); active=(d.get("status")=="active")
        for rid in (d.get("raceIds") or [None]):
            k=(aid,rid);
            if code and (k not in m or active): m[k]=code
    sys.stderr.write("[discount] map %d mã\n"%len(ds)); return m

def attach_orders(s, rows):
    """Gắn trường order_* vào mỗi bản ghi đăng ký theo orderId + suy MÃ KHUYẾN MẠI (order_discount_code)
    khi đơn CÓ giảm giá (discountAmount) và có đại lý: tra (agencyId, raceId) trong danh mục mã.
    LƯU Ý: API quản trị không lưu trực tiếp CHUỖI mã đã nhập trên từng đơn — order_discount_code là
    SUY LUẬN từ đại lý+giải (mỗi đại lý thường 1 mã/giải); nếu cần chính xác 100% phải nối với Haravan."""
    om=orders_map(s); sys.stderr.write("[orders] map %d đơn\n"%len(om))
    dm=discount_code_map(s)
    for r in rows:
        o=om.get(r.get("orderId")) or {}
        ag=o.get("agency") or {}
        aid=o.get("agencyId"); disc=o.get("discountAmount")
        r["order_source"]=o.get("source")
        r["order_agency"]=ag.get("name")
        r["order_agency_id"]=aid
        r["order_discount_amount"]=disc
        # MÃ KHUYẾN MẠI: chỉ gán khi đơn thực sự có giảm giá + tra được mã của đại lý cho giải này
        r["order_discount_code"]=(dm.get((aid, r.get("raceId"))) if (disc and aid) else None)
        r["order_channel"]=o.get("channel")
        r["order_payment_method"]=o.get("paymentMethod")
        r["order_external_no"]=o.get("externalOrderNumber")
        r["order_reference_id"]=o.get("referenceId")
        r["order_landing_site"]=o.get("landingSite")
        r["order_status"]=o.get("status")
    return rows

# ---- Đại lý (agencies) + mã giảm giá đại lý (yêu cầu quyền quản trị) ----
def list_agencies(s, search=None, limit=50):
    import urllib.parse
    q=""
    if search: q="&filters="+urllib.parse.quote(json.dumps({"search":search}))
    return s.get_all(f"/api/v1/agencies?{q.lstrip('&')}" if q else "/api/v1/agencies", limit=limit)

def resolve_agency(s, key):
    """khoá = UUID | code (AG…) | tên (khớp gần đúng)."""
    ags=list_agencies(s)
    for a in ags:
        if str(a.get("id"))==key: return a
    for a in ags:
        if str(a.get("code","")).upper()==key.upper(): return a
    k=key.lower()
    for a in ags:
        if k in str(a.get("name","")).lower(): return a
    raise SystemExit(f"Không thấy đại lý '{key}' (thử UUID/code/tên).")

def list_agency_discounts(s, agency_id, limit=50):
    return s.get_all(f"/api/v1/agencies/discounts?agencyId={agency_id}", limit=limit)

def create_agency_discount(s, agency_id, value, discount_type="fixed_amount", code=None,
                           race_ids=None, usage_limit=None, min_order=None, variant_ids=None,
                           buyer_ids=None, starts_at=None, ends_at=None, phase_id=None, note=None):
    """⚠️ HÀNH ĐỘNG GHI: tạo mã trên Haravan + lưu cơ sở dữ liệu. Chỉ gọi khi đã được xác nhận.
    variant_ids chỉ hợp lệ khi race_ids có ĐÚNG 1 phần tử."""
    body={"agencyId":agency_id,"discountType":discount_type,"value":value}
    if code: body["code"]=code.upper()
    if race_ids: body["raceIds"]=race_ids
    if usage_limit is not None: body["usageLimit"]=usage_limit
    if min_order is not None: body["minOrderAmount"]=min_order
    if variant_ids: body["variantIds"]=variant_ids
    if buyer_ids: body["buyerIds"]=buyer_ids
    if starts_at: body["startsAt"]=starts_at
    if ends_at: body["endsAt"]=ends_at
    if phase_id: body["phaseId"]=phase_id
    if note: body["note"]=note
    if variant_ids and (not race_ids or len(race_ids)!=1):
        raise SystemExit("variantIds chỉ dùng khi raceIds có ĐÚNG 1 giải.")
    return s.post("/api/v1/agencies/discounts", body)

def write_rowsjson(rows, path):
    """Ghi danh sách dict dùng chung ra JSON (dùng cho agencies / discounts)."""
    json.dump(rows, open(path,"w"), ensure_ascii=False, indent=1, default=str)
    sys.stderr.write("[out] %d rows -> %s\n"%(len(rows),path))

def write_out(rows, path):
    if not path:
        print(json.dumps(rows, ensure_ascii=False)); return
    if path.lower().endswith(".xlsx"):
        import openpyxl
        from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
        cols=["status","distance","runnerName","email","runnerPhone","runnerCccd","runnerDob","runnerGender","runnerNationality","club","nameOnBib","createdAt","raceId","id"]
        if rows and any(k in rows[0] for k in ORDER_FIELDS): cols+=ORDER_FIELDS
        def g(r,k):
            v=r.get(k)
            if (v in (None,"")) and isinstance(r.get("runner"),dict):
                m={"runnerName":"name","email":"email","runnerPhone":"phone","runnerCccd":"cccd","runnerDob":"dob","runnerGender":"gender","runnerNationality":"nationality"}
                if k in m: v=r["runner"].get(m[k])
            return "" if v is None else ILLEGAL_CHARACTERS_RE.sub("",str(v))
        wb=openpyxl.Workbook(); ws=wb.active; ws.title="registrations"; ws.append(cols)
        for r in rows: ws.append([g(r,c) for c in cols])
        wb.save(path)
    else:
        json.dump(rows, open(path,"w"), ensure_ascii=False, indent=1)
    sys.stderr.write("[out] %d rows -> %s\n"%(len(rows),path))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--race"); ap.add_argument("--race-id"); ap.add_argument("--open-all",action="store_true")
    ap.add_argument("--status"); ap.add_argument("--distance"); ap.add_argument("--search")
    ap.add_argument("--out"); ap.add_argument("--list-races",action="store_true")
    ap.add_argument("--with-order",action="store_true",help="Gắn nguồn đơn hàng + discount (order_source, order_agency, order_payment_method, order_discount_amount…) qua orderId")
    # --- Đại lý + mã giảm giá (quyền quản trị) ---
    ap.add_argument("--list-agencies",action="store_true",help="Liệt kê đại lý")
    ap.add_argument("--list-discounts",action="store_true",help="Liệt kê mã giảm giá của 1 đại lý (cần --agency)")
    ap.add_argument("--create-discount",action="store_true",help="TẠO mã giảm giá cho đại lý (GHI Haravan+DB) — cần --yes")
    ap.add_argument("--agency",help="Đại lý: UUID | code (AG…) | tên")
    ap.add_argument("--code",help="Mã giảm giá (trống=hệ thống tự sinh)")
    ap.add_argument("--race-ids",help="UUID giải, phân tách bằng dấu phẩy (trống=mọi giải)")
    ap.add_argument("--discount-type",default="fixed_amount",choices=["fixed_amount","percentage"])
    ap.add_argument("--value",type=float,help="Số tiền VNĐ hoặc % tuỳ discount-type")
    ap.add_argument("--usage-limit",type=int); ap.add_argument("--min-order",type=float)
    ap.add_argument("--variant-ids",help="UUID cự ly (chỉ khi --race-ids đúng 1 giải)")
    ap.add_argument("--buyer-ids"); ap.add_argument("--starts-at"); ap.add_argument("--ends-at")
    ap.add_argument("--phase-id"); ap.add_argument("--note")
    ap.add_argument("--yes",action="store_true",help="Xác nhận thực thi tạo mã (bắt buộc cho --create-discount)")
    a=ap.parse_args()
    em,pw=load_creds(); s=Session(em,pw)
    if a.list_races:
        rs=[r for r in races_map(s) if r.get("code")]
        for r in rs: print(f"{str(r.get('code')):10} {r.get('status',''):7} {r.get('id')}  {r.get('name')}")
        return
    if a.list_agencies:
        ags=list_agencies(s, search=a.search)
        if a.out: write_rowsjson(ags, a.out)
        else:
            for x in ags: print(f"{str(x.get('code')):12} {str(x.get('id'))}  {x.get('name')}")
        return
    if a.list_discounts:
        if not a.agency: raise SystemExit("Cần --agency (UUID/code/tên).")
        ag=resolve_agency(s,a.agency); ds=list_agency_discounts(s,ag["id"])
        sys.stderr.write("[agency] %s (%s) %d mã\n"%(ag.get("name"),ag.get("code"),len(ds)))
        write_rowsjson(ds, a.out) if a.out else print(json.dumps(ds,ensure_ascii=False,default=str))
        return
    if a.create_discount:
        if not a.agency or a.value is None:
            raise SystemExit("Cần --agency và --value.")
        ag=resolve_agency(s,a.agency)
        rids=[x.strip() for x in a.race_ids.split(",")] if a.race_ids else None
        vids=[x.strip() for x in a.variant_ids.split(",")] if a.variant_ids else None
        bids=[x.strip() for x in a.buyer_ids.split(",")] if a.buyer_ids else None
        preview={"agency":ag.get("name"),"agencyId":ag["id"],"code":a.code or "(auto)","discountType":a.discount_type,
                 "value":a.value,"raceIds":rids or "MỌI GIẢI","usageLimit":a.usage_limit,"minOrderAmount":a.min_order,
                 "startsAt":a.starts_at,"endsAt":a.ends_at,"note":a.note}
        sys.stderr.write("[create-discount] SẼ TẠO: %s\n"%json.dumps(preview,ensure_ascii=False))
        if not a.yes:
            raise SystemExit("⚠️ Đây là HÀNH ĐỘNG GHI (tạo mã Haravan+DB). Thêm --yes để thực thi.")
        res=create_agency_discount(s, ag["id"], a.value, discount_type=a.discount_type, code=a.code,
                                   race_ids=rids, usage_limit=a.usage_limit, min_order=a.min_order,
                                   variant_ids=vids, buyer_ids=bids, starts_at=a.starts_at,
                                   ends_at=a.ends_at, phase_id=a.phase_id, note=a.note)
        print(json.dumps({k:res.get(k) for k in ["id","code","haravanDiscountId","agencyId","discountType","value","usageLimit","raceIds","status","startsAt","endsAt"]},ensure_ascii=False,default=str))
        return
    targets=[]  # (code,id)
    if a.open_all:
        targets=[(r.get("code"),r.get("id")) for r in races_map(s) if r.get("status")=="OPEN" and r.get("code")]
    elif a.race_id:
        targets=[(a.race_id,a.race_id)]
    elif a.race:
        rid,_=resolve_id(s,a.race); targets=[(a.race,rid)]
    else:
        raise SystemExit("Cần --race <CODE> | --race-id <UUID> | --open-all | --list-races")
    allrows=[]
    q=""
    if a.status: q+=f"&status={a.status}"
    if a.distance: q+=f"&distance={urllib.parse.quote(a.distance)}"
    if a.search: q+=f"&search={urllib.parse.quote(a.search)}"
    for code,rid in targets:
        rows=s.get_all(f"/api/v1/registrations?raceId={rid}{q}",limit=100)
        for r in rows: r["_code"]=code
        sys.stderr.write("[race] %s: %d rows\n"%(code,len(rows)))
        allrows+=rows
    if a.with_order: attach_orders(s, allrows)
    write_out(allrows, a.out)

if __name__=="__main__":
    import urllib.parse
    main()
