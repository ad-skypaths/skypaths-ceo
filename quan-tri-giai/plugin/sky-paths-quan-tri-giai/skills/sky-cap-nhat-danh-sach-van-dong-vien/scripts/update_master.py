# -*- coding: utf-8 -*-
"""
Update-master-race-data — lõi so sánh/thêm/lưu phiên bản/báo cáo.

Cách dùng:
  python3 update_master.py --weekly <DIR_json> --master <latest_master.xlsx> \
      --out <new_master.xlsx> --state <state.json> --report <report.json>

- <DIR_json>: thư mục chứa <CODE>.json tải từ admin.racejungle.com tuần này
  (mỗi tệp = mảng đối tượng bản đăng ký của /api/v1/registrations). load_json đã khớp cấu trúc dữ liệu trang quản trị,
  chỉ giữ status==CONFIRMED. Số BIB để trống (trang quản trị chưa trả bib).
- Chỉ THÊM người mới vào trang tính tương ứng; giải mới -> trang tính mới. Không sửa dòng cũ.
- Xuất report.json (bảng so sánh) + cập nhật state.json (tổng mỗi giải).
"""
import os,re,json,argparse,unicodedata,datetime
import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter

# ---------- hàm phụ ----------
def s(v):
    return "" if v is None else str(v).strip()
def clean_id(v): return s(v).lstrip("'`").strip()
def phone_key(v):
    d=re.sub(r"\D","",s(v))
    if not d: return ""
    if d.startswith("84"): d="0"+d[2:]
    return d[-9:] if len(d)>=9 else d
def norm_phone(v):
    t=clean_id(v); d=re.sub(r"\D","",t)
    if not d: return ""
    if d.startswith("0084"): d=d[4:]
    if d.startswith("84") and len(d)>=10: d="0"+d[2:]
    d=re.sub(r"^00+","0",d)
    if len(d)==9 and not d.startswith("0"): d="0"+d
    return d
def titlecase_vn(name):
    name=re.sub(r"\s+"," ",s(name)).strip()
    return " ".join((t[0].upper()+t[1:].lower()) for t in name.split(" ") if t) if name else ""
def split_name(full):
    full=re.sub(r"\s+"," ",s(full)).strip()
    if not full: return "",""
    toks=full.split(" ")
    if len(toks)==1: return "",titlecase_vn(toks[0])
    return titlecase_vn(toks[0]), titlecase_vn(" ".join(toks[1:]))
def norm_gender(v):
    t=s(v).lower()
    if not t: return ""
    if t.startswith("f") or "nữ" in t or t=="nu": return "Nữ"
    if t.startswith("m") or "nam" in t: return "Nam"
    return ""
def norm_nat(v):
    t=s(v); low=t.lower().replace(" ","").replace(".","")
    if low in ("vietnam","vietnamese","vn","việtnam","vietnamcm"): return "Vietnam"
    return t
def norm_dob(v):
    if not s(v): return ""
    t=s(v).lstrip("'`")
    m=re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})",t)
    if m: y,mo,d=m.groups(); return f"{int(d):02d}/{int(mo):02d}/{y}"
    m=re.match(r"^(\d{1,2})[/-](\d{1,2})[/-](\d{4})",t)
    if m: d,mo,y=m.groups(); return f"{int(d):02d}/{int(mo):02d}/{y}"
    return t
def _snap(n):
    if abs(n-round(n))<0.5: return str(int(round(n)))
    if n>=10: return str(int(round(n)))
    return str(int(n)) if float(n).is_integer() else str(n)
def norm_dist(v):
    t=s(v)
    if not t: return ""
    m=re.search(r"(\d+(?:[.,]\d+)?)\s*k",t,re.I)
    if m: return f"{_snap(float(m.group(1).replace(',','.')))}KM"
    m=re.search(r"(\d{3,5})\s*m\b",t,re.I)
    if m: return f"{_snap(float(m.group(1))/1000)}KM"
    m=re.match(r"^(\d+(?:\.\d+)?)$",t)
    if m: return f"{_snap(float(m.group(1)))}KM"
    return t
def namekey(full):
    t=s(full).lower().replace("đ","d")
    t="".join(c for c in unicodedata.normalize("NFD",t) if unicodedata.category(c)!="Mn")
    toks=[x for x in re.split(r"[^a-z0-9]+",t) if x]
    return "".join(sorted(toks))

def _sky_sec():
    """Đọc tệp khoá sky_sec.json trong thư mục Sky's SEC (đổi chỗ bằng biến môi trường SKY_SEC_DIR)."""
    import os, json, sys
    p = os.path.join(os.path.expanduser(os.environ.get("SKY_SEC_DIR", "~/Documents/Sky Paths/[DẠY AI]/Sky's SEC")), "sky_sec.json")
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        print("CẢNH BÁO: không đọc được " + p + " - các giá trị lấy từ Sky's SEC sẽ để trống", file=sys.stderr)
        return {}
_S=_sky_sec()
ND_EXCLUDE={(a,b) for a,b in _S.get("DS_LOAI_TRU_TEN_NGAY_SINH",[])}
EMAIL_EXCLUDE={e.lower() for e in [_S.get("EMAIL_LOAI_TRU_1")] if e}; PHONE_EXCLUDE={re.sub(r"\D","",p)[-9:] for p in [_S.get("SDT_LOAI_TRU_1"),_S.get("SDT_LOAI_TRU_2")] if p}
def excluded(r):
    em=s(r["email"]).lower()
    if em.endswith("@racejungle.com") or em.endswith("@5bib.com"): return True
    if phone_key(r["phone"]) in PHONE_EXCLUDE or phone_key(r["sos_phone"]) in PHONE_EXCLUDE: return True
    if (namekey(r["fullname"]),s(r["dob"])) in ND_EXCLUDE: return True
    if em in EMAIL_EXCLUDE: return True
    return False

def load_json(path):
    """Đọc các đối tượng bản đăng ký của admin.racejungle.com (GET /api/v1/registrations).
    Chỉ giữ status==CONFIRMED (đăng ký thành công)."""
    data=json.load(open(path,encoding="utf-8")); out=[]
    for r in data:
        if s(r.get("status")).upper()!="CONFIRMED": continue
        ru=r.get("runner") or {}
        out.append(dict(
            fullname=s(r.get("runnerName") or ru.get("name")),
            email=(s(r.get("email") or ru.get("email"))).lower(),
            phone=norm_phone(r.get("runnerPhone") or ru.get("phone")),
            cccd=clean_id(r.get("runnerCccd") or ru.get("cccd")),
            dob=norm_dob(r.get("runnerDob") or ru.get("dob")),
            gender=norm_gender(r.get("runnerGender") or ru.get("gender")),
            nationality=norm_nat(r.get("runnerNationality") or ru.get("nationality")),
            address=s(r.get("runnerAddress") or ru.get("address")), city="",
            bib="",  # trang quản trị chưa trả Số BIB (mô-đun bibs trống) — để trống cho người mới
            distance=norm_dist(r.get("distance")),
            club=s(r.get("club") or ru.get("club")),
            tshirt=s(r.get("racekit")),
            blood=s(r.get("runnerBloodType") or ru.get("bloodType")),
            sos_name=s(r.get("sosName") or ru.get("sosName")),
            sos_phone=norm_phone(r.get("sosPhone") or ru.get("sosPhone")),
            name_on_bib=s(r.get("nameOnBib")),
            medical=s(r.get("healthStatus") or ru.get("healthStatus")),
            medication=s(ru.get("medicalInfo")),
            status_vdv=s(r.get("athleteStatus")),
            result=s(r.get("completionTime")), register=s(r.get("createdAt"))[:10],
            # Nguồn đơn / đại lý / mã khuyến mại (chỉ có khi get_race_data chạy --with-order)
            order_source=s(r.get("order_source")),
            order_agency=s(r.get("order_agency")),
            order_code=s(r.get("order_discount_code")),
            order_disc=s(r.get("order_discount_amount"))))
    return out

COLS=["STT","Họ","Tên","Họ và tên","Số BIB","Cự ly","Giới tính","Ngày sinh (DD/MM/YYYY)",
 "Email","Số điện thoại","CCCD/Passport","Quốc tịch","Địa chỉ","Thành phố","CLB/nhóm",
 "Size áo","Nhóm máu","Người liên hệ khẩn cấp","SĐT khẩn cấp","Tên trên BIB",
 "Tình trạng sức khoẻ","Thuốc đang dùng","Trạng thái VĐV","Kết quả","Thời gian đăng ký",
 "Nguồn đơn","Đại lý","Mã khuyến mại","Số tiền giảm"]
WID=[5,12,16,22,8,9,7,13,26,14,16,11,30,16,20,8,8,20,14,16,16,14,16,12,13,14,20,18,12]
ORDER_COLS=["Nguồn đơn","Đại lý","Mã khuyến mại","Số tiền giảm"]  # 4 cột thêm ở cuối

def rec_row(rec,stt):
    ho,ten=split_name(rec["fullname"])
    full=(ho+" "+ten).strip() or titlecase_vn(rec["fullname"])
    return [stt,ho,ten,full,rec["bib"],rec["distance"],rec["gender"],rec["dob"],rec["email"],
        rec["phone"],rec["cccd"],rec["nationality"],rec["address"],rec["city"],rec["club"],
        rec["tshirt"],rec["blood"],rec["sos_name"],rec["sos_phone"],rec["name_on_bib"],
        rec["medical"],rec["medication"],rec["status_vdv"],rec["result"],rec["register"],
        rec.get("order_source",""),rec.get("order_agency",""),rec.get("order_code",""),rec.get("order_disc","")]

def rec_keys(rec):
    ks=set()
    if rec["cccd"]: ks.add("c:"+rec["cccd"])
    nk=namekey(rec["fullname"])
    if nk and rec["dob"]: ks.add("nd:"+nk+"|"+rec["dob"])
    if rec["bib"]: ks.add("b:"+rec["bib"])
    return ks

def race_year(code):
    """Năm của giải từ mã cột (vd UTCB2026→2026). KIDSRUN/không năm → None."""
    m=re.search(r"(20\d{2})", str(code)); return int(m.group(1)) if m else None

def loyalty_level(recent, total):
    """Cấp độ thân thiết theo số GIẢI đã tham gia (mua bib = tham gia).
    recent = số giải trong '2 năm gần nhất' (năm >= nay-1); total = tổng số giải mọi thời.
    L5 ≥3 recent | L4 ≥2 recent | L3 ≥2 total & ≥1 recent | L2 ≥1 recent (chỉ 1 giải) | L1 còn lại.
    MẶC ĐỊNH 'Cấp 1' cho mọi người (kể cả chưa/không rõ lịch sử tham gia).
    Trả chuỗi 'Cấp N' (1..5)."""
    if recent>=3: n=5
    elif recent>=2: n=4
    elif recent>=1: n=3 if total>=2 else 2
    else: n=1  # 0 recent (gồm cả total==0 / không rõ) → Cấp 1
    return "Cấp %d"%n

def build_mix(allpath, subcsv, mixout, report):
    """Tệp email tiếp thị 'RJ Marketing Mix' = gộp email khách RJ từ:
    (A) data-ALL đã cập nhật (mọi giải trong ALL đều là RJ) + (B) tệp xuất người đăng ký nhận tin của 5bib, phần RJ.
    GIỮ bí danh +xyz (không gộp), GIỮ ngày sinh (cho công cụ chúc mừng sinh nhật).
    Chỉ khử email trùng y hệt chuỗi (ưu tiên dòng có ngày sinh)."""
    import csv as _csv
    def cn(x):
        x=s(x).lower()
        if "@" not in x: return ""
        l,d=x.rsplit("@",1); return l.split("+",1)[0]+"@"+d
    import datetime as _dt
    RECENT_MIN=_dt.date.today().year-1   # "2 năm gần nhất" = năm nay & năm trước (vd 2026 → >=2025)
    rows=[]; crm_emails=set()
    wb=openpyxl.load_workbook(allpath,read_only=True); ws=wb.active
    hdr=[c.value for c in ws[1]]; NP=23; ev=hdr[NP:]
    ev_recent=[(race_year(h) is not None and race_year(h)>=RECENT_MIN) for h in ev]  # cột giải nào là "gần đây"
    for r in ws.iter_rows(min_row=2,values_only=True):
        em=s(r[4]); ce=cn(em)
        if ce: crm_emails.add(ce)
        if not em: continue
        filled=[j for j in range(len(ev)) if r[NP+j] not in (None,"") and s(r[NP+j])]
        giai="; ".join([ev[j] for j in filled])
        total=len(filled); recent=sum(1 for j in filled if ev_recent[j])
        lvl=loyalty_level(recent,total)
        rows.append((em,(s(r[0])+" "+s(r[1])).strip(),norm_dob(r[6]),norm_gender(r[5]),s(r[3]),"CRM-RJ",giai,lvl,total,recent))
    wb.close()
    RJ_TAGS=["UTCB","BVJP","CTJP","QBDM","MSMP","CPJP","HADM","HNUT","LUT","HGDM","Fastest Series","FMP","ATGT","VF","Happy Ekiden"]
    if subcsv and os.path.exists(subcsv):
        with open(subcsv,encoding="utf-8") as f:
            rd=_csv.DictReader(f)
            tags=[t for t in RJ_TAGS if t in (rd.fieldnames or [])]
            for row in rd:
                em=s(row.get("Email Address"))
                if not em: continue
                isrj=any(s(row.get(t)) for t in tags) or (cn(em) in crm_emails)
                if not isrj: continue
                rows.append((em,s(row.get("Full Name")),norm_dob(row.get("Date of birth")),norm_gender(row.get("Giới tính")),s(row.get("Số điện thoại")),"5bib-RJ","","Cấp 1",0,0))  # mặc định Cấp 1 (chưa rõ lịch sử tham gia giải)
    # gộp, giữ bí danh, khử email trùng y hệt; GỘP thông tin (điền ngày sinh/giới tính/số điện thoại thiếu; giữ cấp thân thiết từ bản CRM)
    seen={}; order=[]
    for rec in rows:
        rec=list(rec); k=rec[0].lower()
        if k not in seen: seen[k]=rec; order.append(k)
        else:
            cur=seen[k]
            for idx in (2,3,4):  # ngày sinh / giới tính / số điện thoại: điền nếu bản đang giữ còn trống
                if not s(cur[idx]) and s(rec[idx]): cur[idx]=rec[idx]
            def _n(x):
                try: return int(x)
                except Exception: return 0
            if _n(rec[8])>_n(cur[8]):  # bản kia có nhiều giải hơn → lấy cấp thân thiết + giải + số đếm từ bản đó
                cur[6],cur[7],cur[8],cur[9]=rec[6],rec[7],rec[8],rec[9]
    final=[seen[k] for k in order]
    from openpyxl.cell import WriteOnlyCell
    cols=["Email","Họ tên","Ngày sinh","Giới tính","Số điện thoại","Nguồn","Giải (RJ)",
          "loyalty_level","Số race (tổng)","Số race (2 năm gần)"]
    wb=openpyxl.Workbook(write_only=True); wsx=wb.create_sheet("RJ Marketing Mix"); wsx.freeze_panes="A2"
    hf=Font(name="Calibri",bold=True,color="FFFFFF",size=11); fl=PatternFill("solid",fgColor="1F7A3D")
    for i,w in enumerate([32,24,13,9,15,10,26,13,13,16],1): wsx.column_dimensions[get_column_letter(i)].width=w
    hh=[]
    for h in cols:
        c=WriteOnlyCell(wsx,value=h); c.font=hf; c.fill=fl; c.alignment=Alignment(horizontal="center",vertical="center"); hh.append(c)
    wsx.append(hh)
    ic=__import__("openpyxl.cell.cell",fromlist=["ILLEGAL_CHARACTERS_RE"]).ILLEGAL_CHARACTERS_RE
    for rec in final: wsx.append([ic.sub("",str(v)) for v in rec])
    wb.save(mixout)
    withdob=sum(1 for r in final if r[2]); plus=sum(1 for r in final if "+" in r[0].split("@")[0])
    lvl_dist=dict(collections_count(str(r[7]) if s(r[7])!="" else "(none)" for r in final))
    report["mix"]={"total":len(final),"with_dob":withdob,"alias_kept":plus,
        "by_source":dict(collections_count(r[5] for r in final)),"loyalty":lvl_dist}

def collections_count(it):
    import collections as _c; return _c.Counter(it)

def update_all(weekly, allin, allout, report):
    """Cập nhật data-all (1 dòng/người): khớp bản đăng ký mới; có thì điền ô giải + trường trống,
    chưa có thì thêm dòng người mới. Thêm cột giải mới nếu ALL chưa có."""
    wb=openpyxl.load_workbook(allin); ws=wb.active
    hdr=[c.value for c in ws[1]]; H={h:i for i,h in enumerate(hdr)}
    NP=23
    C={'ho':0,'ten':1,'nat':2,'phone':3,'email':4,'gender':5,'dob':6,'addr':7,'cccd':8,
       'size':9,'sosname':10,'sosphone':11,'blood':15,'health':16,'club':17}
    evi={h:i for i,h in enumerate(hdr) if i>=NP}   # mã giải -> vị trí cột
    rows=[list(r) for r in ws.iter_rows(min_row=2,values_only=True)]
    def cv(rr,i): return s(rr[i]) if i<len(rr) and rr[i] is not None else ""
    idx_cccd={};idx_nmdob={};idx_emnm={};idx_phnm={}
    for i,r in enumerate(rows):
        nk=namekey(cv(r,0)+" "+cv(r,1)); dob=cv(r,6); cc=cv(r,8).lstrip("'")
        em=cv(r,4).lower(); ph=phone_key(cv(r,3))
        if cc: idx_cccd.setdefault(cc,i)
        if nk and dob: idx_nmdob.setdefault((nk,dob),i)
        if em and nk: idx_emnm.setdefault((em,nk),i)
        if ph and nk: idx_phnm.setdefault((ph,nk),i)
    def match(rec):
        nk=namekey(rec['fullname']);dob=s(rec['dob']);cc=s(rec['cccd']).lstrip("'")
        em=s(rec['email']).lower();ph=phone_key(rec['phone'])
        if cc and cc in idx_cccd: return idx_cccd[cc]
        if nk and dob and (nk,dob) in idx_nmdob: return idx_nmdob[(nk,dob)]
        if em and nk and (em,nk) in idx_emnm: return idx_emnm[(em,nk)]
        if ph and nk and (ph,nk) in idx_phnm: return idx_phnm[(ph,nk)]
        return None
    ncols=len(hdr); appended=0; filled=0; newcols=[]
    import os as _os
    for fn in sorted(f for f in _os.listdir(weekly) if f.endswith(".json")):
        code=fn[:-5]
        recs=[r for r in load_json(_os.path.join(weekly,fn)) if not excluded(r)]
        if code not in evi:   # thêm cột giải mới vào ALL
            ws.cell(row=1,column=ncols+1).value=code; evi[code]=ncols; ncols+=1; newcols.append(code)
        ci=evi[code]
        for rec in recs:
            mi=match(rec)
            if mi is None:
                nr=[""]*ncols
                ho,ten=split_name(rec['fullname'])
                nr[0]=ho;nr[1]=ten;nr[C['nat']]=rec['nationality'];nr[C['phone']]=rec['phone']
                nr[C['email']]=rec['email'];nr[C['gender']]=rec['gender'];nr[C['dob']]=rec['dob']
                nr[C['addr']]=rec['address'];nr[C['cccd']]=rec['cccd'];nr[C['size']]=rec['tshirt']
                nr[C['sosname']]=rec['sos_name'];nr[C['sosphone']]=rec['sos_phone']
                nr[C['blood']]=rec['blood'];nr[C['health']]=rec['medical'];nr[C['club']]=rec['club']
                nr[ci]=rec['distance']
                rows.append(nr); ni=len(rows)-1
                nk=namekey(rec['fullname']);dob=s(rec['dob']);cc=s(rec['cccd']).lstrip("'")
                em=s(rec['email']).lower();ph=phone_key(rec['phone'])
                if cc: idx_cccd.setdefault(cc,ni)
                if nk and dob: idx_nmdob.setdefault((nk,dob),ni)
                if em and nk: idx_emnm.setdefault((em,nk),ni)
                if ph and nk: idx_phnm.setdefault((ph,nk),ni)
                appended+=1
            else:
                r=rows[mi]
                while len(r)<ncols: r.append("")
                if not cv(r,ci) and rec['distance']: r[ci]=rec['distance']; filled+=1
                for col,fld in [('nat','nationality'),('phone','phone'),('email','email'),('gender','gender'),('dob','dob'),('addr','address'),('cccd','cccd'),('size','tshirt'),('blood','blood'),('club','club'),('sosname','sos_name'),('sosphone','sos_phone'),('health','medical')]:
                    if not cv(r,C[col]) and s(rec.get(fld)): r[C[col]]=s(rec[fld])
    # ghi ra tệp mới: dòng tiêu đề + các dòng
    wb2=openpyxl.Workbook(); o=wb2.active; o.title=ws.title
    head=[ws.cell(row=1,column=j+1).value for j in range(ncols)]
    o.append(head)
    for r in rows:
        o.append([ (r[j] if j<len(r) else "") for j in range(ncols)])
    for cell in o[1]: cell.font=Font(bold=True)
    o.freeze_panes="A2"
    wb2.save(allout)
    report["all"]={"appended_people":appended,"filled_cells":filled,"new_cols":newcols,"total_people":len(rows)}

def ensure_order_header(ws, hf, fill):
    """Đảm bảo trang tính (cũ) có 4 cột đơn hàng ở cuối dòng tiêu đề. Không đụng dữ liệu cũ (để trống ô mới)."""
    hdr=[c.value for c in ws[1]]
    for name in ORDER_COLS:
        if name in hdr: continue
        col=len(hdr)+1
        c=ws.cell(row=1,column=col,value=name)
        c.fill=fill; c.font=hf; c.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center")
        ws.column_dimensions[get_column_letter(col)].width=WID[COLS.index(name)]
        hdr.append(name)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--weekly",required=True); ap.add_argument("--master",required=True)
    ap.add_argument("--out",required=True); ap.add_argument("--state",required=True)
    ap.add_argument("--report",required=True)
    ap.add_argument("--allin"); ap.add_argument("--allout")  # cập nhật cả data-all (tuỳ chọn)
    ap.add_argument("--mixout"); ap.add_argument("--subcsv")  # dựng tệp RJ Marketing Mix (tuỳ chọn)
    a=ap.parse_args()
    state=json.load(open(a.state)) if os.path.exists(a.state) else {}
    # chỉ tiêu KPI theo cự ly từng giải (references/kpi_targets.json cạnh scripts/)
    kpi_path=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","references","kpi_targets.json")
    KPI=json.load(open(kpi_path,encoding="utf-8")) if os.path.exists(kpi_path) else {}
    wb=openpyxl.load_workbook(a.master)
    # vị trí cột trong các trang tính đang có
    CI={"cccd":10,"bib":4,"ho":1,"ten":2,"dob":7}  # đếm từ 0 trong COLS
    report={"generated":datetime.datetime.now().isoformat(timespec="seconds"),"races":[],"new_races":[]}
    files=sorted(f for f in os.listdir(a.weekly) if f.endswith(".json"))
    hf=Font(color="FFFFFF",bold=True,size=10); fill=PatternFill("solid",fgColor="1F7A3D")
    for fn in files:
        code=fn[:-5]
        recs=[r for r in load_json(os.path.join(a.weekly,fn)) if not excluded(r)]
        if code in wb.sheetnames:
            ws=wb[code]
            ensure_order_header(ws, hf, fill)  # thêm 4 cột Nguồn đơn/Đại lý/Mã khuyến mại/Số tiền giảm nếu trang tính cũ chưa có
            rows=list(ws.iter_rows(min_row=2,values_only=True))
            have=set()
            for row in rows:
                def g(i): return s(row[i]) if i<len(row) and row[i] is not None else ""
                if g(CI["cccd"]): have.add("c:"+g(CI["cccd"]))
                nk=namekey(g(CI["ho"])+" "+g(CI["ten"]))
                if nk and g(CI["dob"]): have.add("nd:"+nk+"|"+g(CI["dob"]))
                if g(CI["bib"]): have.add("b:"+g(CI["bib"]))
            prev_total=len(rows); stt=prev_total; added=0
            for rec in recs:
                if rec_keys(rec) & have: continue
                stt+=1; added+=1
                ws.append(rec_row(rec,stt))
                have|=rec_keys(rec)
            new_total=prev_total+added
            report["races"].append({"code":code,"prev":state.get(code,prev_total),
                "before_run":prev_total,"added":added,"now":new_total})
        else:
            # giải mới -> trang tính mới
            ws=wb.create_sheet(code[:31]); ws.append(COLS)
            for c in ws[1]:
                c.fill=fill; c.font=hf; c.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center")
            ws.freeze_panes="A2"
            for i,w in enumerate(WID,1): ws.column_dimensions[get_column_letter(i)].width=w
            n=0
            for rec in recs:
                n+=1; ws.append(rec_row(rec,n))
            report["new_races"].append(code)
            report["races"].append({"code":code,"prev":0,"before_run":0,"added":n,"now":n})
    # ---- tách theo cự ly (CONFIRMED) + KPI cho từng giải trong báo cáo ----
    DIST_I=COLS.index("Cự ly")  # đếm từ 0; số cột = +1
    import collections as _col
    for r in report["races"]:
        ws=wb[r["code"][:31]]
        cnt=_col.Counter()
        for row in ws.iter_rows(min_row=2,values_only=True):
            d=s(row[DIST_I]) if DIST_I<len(row) else ""
            if d: cnt[d]+=1
        tgt=KPI.get(r["code"],{})
        dists=list(dict.fromkeys(list(cnt.keys())+list(tgt.keys())))
        def _kmnum(x):
            m=re.match(r"(\d+)",x); return int(m.group(1)) if m else 9999
        dists=sorted(dists,key=_kmnum)
        r["byDistance"]=[{"dist":d,"confirmed":cnt.get(d,0),"kpi":tgt.get(d),
            "pct":(round(cnt.get(d,0)*100.0/tgt[d],1) if tgt.get(d) else None)} for d in dists]
        r["kpiTotal"]=sum(tgt.values()) if tgt else None
        r["pctTotal"]=(round(r["now"]*100.0/sum(tgt.values()),1) if tgt else None)
        r["race_day"]=KPI.get("_race_day",{}).get(r["code"],"")
    wb.save(a.out)
    # trạng thái = tổng mỗi giải lần này
    newstate={r["code"]:r["now"] for r in report["races"]}
    # giữ các mã giải không có trong lần chạy này (không đổi)
    for k,v in state.items():
        newstate.setdefault(k,v)
    json.dump(newstate,open(a.state,"w"),ensure_ascii=False,indent=1)
    report["total_now"]=sum(r["now"] for r in report["races"])
    report["total_added"]=sum(r["added"] for r in report["races"])
    if a.allin and a.allout:
        update_all(a.weekly, a.allin, a.allout, report)
    if a.mixout:
        build_mix(a.allout or a.allin, a.subcsv, a.mixout, report)
    json.dump(report,open(a.report,"w"),ensure_ascii=False,indent=1)
    print("added_total=%d total_now=%d new_races=%s"%(report["total_added"],report["total_now"],report["new_races"]))
    if report.get("all"): print("ALL: +people=%d filled=%d newcols=%s total_people=%d"%(report["all"]["appended_people"],report["all"]["filled_cells"],report["all"]["new_cols"],report["all"]["total_people"]))

if __name__=="__main__":
    main()
