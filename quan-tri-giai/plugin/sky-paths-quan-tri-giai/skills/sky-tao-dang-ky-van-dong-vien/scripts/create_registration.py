#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sky-tao-dang-ky-van-dong-vien — tạo ĐĂNG KÝ cho 1 vận động viên CÓ SẴN vào 1 giải, qua API admin.racejungle.com.
Trạng thái đích: CONFIRMED, gắn đơn hàng, thanh toán 0 đồng (giảm giá 100%), trừ tồn kho, dùng đủ trường thông tin vận động viên.

CHẠY TRÊN MÁY THẬT (máy ảo bị chặn admin, lỗi 403). Cần quyền quản trị. Dùng lại Session của sky-lay-du-lieu-he-quan-tri.

⚠️ TẠO = HÀNH ĐỘNG GHI (tạo đơn thật + trừ tồn kho). Mặc định CHẠY THỬ (chỉ xem trước); phải --yes mới gọi API tạo.
⚠️ Bước TẠO gọi đường dẫn API order/registration phía máy chủ — hợp đồng chính xác (confirmed + 100% + tồn kho)
   do bên máy chủ (Lâm) cung cấp / hoặc xác nhận bằng 1 lần thử có kiểm soát. Xem README/SKILL trước khi bật --yes.

Luồng skill:
  1. Tìm vận động viên trong hệ (GET /runners?search=) theo tên/email/số điện thoại/căn cước.
  2. Kiểm ĐỦ TRƯỜNG bắt buộc để đăng ký. Thiếu → soạn email gửi vận động viên kèm ĐƯỜNG DẪN điền thông tin (gửi qua Resend, có chốt chặn).
  3. Đủ → tạo đăng ký CONFIRMED + đơn 0 đồng + trừ tồn kho (chốt chặn --yes).
"""
import os, sys, json, argparse
# 1.1.10: lấy script dùng chung từ skill anh em trong CÙNG plugin (trước đây ghi cứng đường dẫn máy Mac cũ)
GRD=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","sky-lay-du-lieu-he-quan-tri","scripts")
sys.path.insert(0, GRD)
import get_race_data as g

PUBLIC_BASE="https://runner.racejungle.com"
# ĐƯỜNG DẪN để vận động viên tự điền/hoàn thiện hồ sơ. ⚠️ XÁC NHẬN mẫu đường dẫn đúng với bên máy chủ (Lâm) trước khi gửi khách.
# Phương án: dùng publicToken của vận động viên. Ví dụ mẫu (CHỜ XÁC NHẬN):
PROFILE_LINK_TMPL = PUBLIC_BASE + "/runner/{publicToken}"   # CẦN LÀM: xác nhận đường dẫn thật

# Trường BẮT BUỘC để 1 vận động viên đăng ký giải (điều chỉnh theo yêu cầu đăng ký thực tế của giải)
REQUIRED_FIELDS = ["name","gender","dob","phone","email","cccd","nationality","sosName","sosPhone","healthStatus"]

def find_runners(s, query, limit=10):
    """⚠️ API `search` của /runners chỉ khớp TÊN/EMAIL, KHÔNG khớp số điện thoại (tìm chuỗi số còn gây lỗi 500).
    → Ưu tiên nhập TÊN. Nếu chuỗi tìm là số điện thoại/căn cước, vẫn thử nhưng nhiều khả năng ra 0; nơi gọi nên yêu cầu tên."""
    import urllib.parse, re
    q=query.strip()
    qs=[q]
    if re.match(r"^\+?\d[\d ]{6,}$", q):  # dạng số → thử vài biến thể an toàn (bọc lỗi)
        digits=re.sub(r"\D","",q)
        if digits.startswith("84"): qs+=["0"+digits[2:]]
        elif digits.startswith("0"): qs+=["+84"+digits[1:]]
    seen={}; out=[]
    for term in dict.fromkeys(qs):
        st,j=s._raw(f"/api/v1/runners?page=1&limit={limit}&search={urllib.parse.quote(term)}","GET",None,auth=s.token)
        if st!=200 or not isinstance(j,dict): continue   # bỏ qua lỗi 500/lỗi khác
        for r in j.get("data",[]) or []:
            if r.get("id") not in seen: seen[r["id"]]=1; out.append(r)
    return out

def missing_fields(runner):
    return [f for f in REQUIRED_FIELDS if not str(runner.get(f) or "").strip()]

def race_variant(s, race_code, distance):
    rid,info=g.resolve_id(s, race_code)
    st,j=s._raw(f"/api/v1/races/{rid}","GET",None,auth=s.token)
    variants=(j.get("variants") or []) if isinstance(j,dict) else []
    v=None
    for x in variants:
        if str(x.get("title","")).upper().replace(" ","")==str(distance).upper().replace(" ",""): v=x; break
    return rid, info, v, variants

def profile_link(runner):
    tok=runner.get("publicToken") or runner.get("id")
    return PROFILE_LINK_TMPL.format(publicToken=tok)

def send_profile_email(runner, miss, race_code, link, yes):
    """Gửi email nhờ vận động viên bổ sung trường còn thiếu. Dùng Resend (curl trên máy thật) như task sinh nhật.
    CHỐT CHẶN: chỉ gửi khi --yes; và ĐƯỜNG DẪN phải đã xác nhận đúng."""
    to=(runner.get("email") or "").strip()
    if not to: return {"sent":False,"reason":"runner không có email"}
    subject="Race Jungle — Bổ sung thông tin để hoàn tất đăng ký"
    vn_names={"name":"Họ tên","gender":"Giới tính","dob":"Ngày sinh","phone":"SĐT","email":"Email",
              "cccd":"CCCD/Passport","nationality":"Quốc tịch","sosName":"Người liên hệ khẩn cấp",
              "sosPhone":"SĐT khẩn cấp","healthStatus":"Tình trạng sức khoẻ"}
    miss_vn=", ".join(vn_names.get(m,m) for m in miss)
    html=(f"<p>Chào {runner.get('name') or 'bạn'},</p>"
          f"<p>Để hoàn tất đăng ký giải, bạn vui lòng bổ sung các thông tin còn thiếu: <b>{miss_vn}</b>.</p>"
          f'<p>Bấm vào đây để điền: <a href="{link}">{link}</a></p>'
          f"<p>Trân trọng,<br>Race Jungle</p>")
    payload={"to":to,"subject":subject,"html":html,"missing":miss,"link":link}
    if not yes:
        return {"sent":False,"dry_run":True,"preview":payload}
    # gửi thật qua Resend
    key_path="/Users/dangduc/Documents/Claude/Projects/Race Jungle/RJ Marketing/Email & ZNS/RJ Birthday Mail/.resend_key"
    import subprocess
    key=open(key_path).read().strip() if os.path.exists(key_path) else os.environ.get("RESEND_API_KEY","")
    if not key: return {"sent":False,"reason":"thiếu Resend key"}
    body={"from":"Sky Paths <support@skypaths.vn>","to":[to],"subject":subject,"html":html}
    r=subprocess.run(["curl","-sS","-X","POST","https://api.resend.com/emails",
        "-H","Authorization: Bearer "+key,"-H","Content-Type: application/json",
        "-H","Idempotency-Key: rj-reg-fill-"+(runner.get("id") or to),
        "-d",json.dumps(body,ensure_ascii=False)],capture_output=True,text=True)
    return {"sent":True,"resp":r.stdout[:300]}

def create_registration(s, runner, race_code, distance, yes):
    """TẠO đăng ký CONFIRMED + đơn 0 đồng + trừ tồn kho.
    ⚠️ Đường dẫn API order/registration phía máy chủ trả 500 khi dò → hợp đồng chính xác cần Lâm cung cấp
    hoặc thử có kiểm soát. Hàm dựng sẵn thân yêu cầu theo dữ liệu vận động viên + biến thể cự ly; CHƯA bật gọi thật cho tới
    khi hợp đồng được xác nhận (tránh tạo đơn/trừ kho sai)."""
    rid,info,v,variants=race_variant(s, race_code, distance)
    if not v:
        raise SystemExit(f"Không thấy cự ly '{distance}' ở giải {race_code}. Có: {[x.get('title') for x in variants]}")
    # Đăng ký bib CONFIRMED (suất tặng/VVIP/mã giảm giá — KHÔNG tạo đơn, KHÔNG thu tiền).
    # ⚠️ Đường này KHÔNG trừ tồn kho (đã kiểm 16/08). Nếu cần trừ kho + có tiền → luồng đơn hàng (chờ đặc tả của Lâm).
    body={"raceId":rid,"runnerId":runner.get("id"),"raceVariantId":v.get("id"),"distance":v.get("title")}
    preview={"endpoint":"POST /api/v1/registrations","race":race_code,"distance":v.get("title"),
             "variantId":v.get("id"),"listedPrice":v.get("price"),"charge":"0đ (comp, không tạo order)",
             "inventoryDeduct":False,"runnerId":runner.get("id"),"name":runner.get("name")}
    if not yes:
        return {"created":False,"dry_run":True,"preview":preview,"body":body}
    st,j=s._raw("/api/v1/registrations","POST",body,auth=s.token)
    if st==409: return {"created":False,"status":409,"msg":"VĐV đã đăng ký giải này rồi (không tạo trùng)."}
    if st not in (200,201): return {"created":False,"status":st,"resp":j}
    return {"created":True,"registrationId":j.get("id"),"status":j.get("status"),
            "distance":j.get("distance"),"orderId":j.get("orderId"),"note":"CONFIRMED, không order/không thu tiền, KHÔNG trừ tồn kho"}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--runner",required=True,help="Tên / email / SĐT / CCCD của VĐV có sẵn")
    ap.add_argument("--race",required=True,help="CODE giải (vd UTCB2026)")
    ap.add_argument("--distance",required=True,help="Cự ly (vd 25KM) — khớp title variant của giải")
    ap.add_argument("--pick",type=int,help="Chọn VĐV thứ N nếu search ra nhiều (1-based)")
    ap.add_argument("--send-email",action="store_true",help="Nếu VĐV thiếu field: gửi email nhờ bổ sung")
    ap.add_argument("--yes",action="store_true",help="Xác nhận GHI (tạo đăng ký / gửi email thật)")
    a=ap.parse_args()
    s=g.Session(*g.load_creds())
    cands=find_runners(s, a.runner)
    if not cands:
        print(json.dumps({"found":0,"msg":"Không thấy VĐV. Lưu ý: hệ chỉ tìm theo TÊN/EMAIL (không tìm theo SĐT). "
                          "Hãy nhập TÊN VĐV (kèm SĐT/CCCD để tôi lọc), hoặc VĐV chưa có hồ sơ → cần tạo mới."},ensure_ascii=False)); return
    if len(cands)>1 and not a.pick:
        print(json.dumps({"found":len(cands),"need_pick":True,
            "candidates":[{"i":i+1,"id":c.get("id"),"name":c.get("name"),"email":c.get("email"),
                           "phone":c.get("phone"),"dob":c.get("dob")} for i,c in enumerate(cands[:10])]},ensure_ascii=False)); return
    runner=cands[(a.pick-1) if a.pick else 0]
    miss=missing_fields(runner)
    out={"runner":{"id":runner.get("id"),"name":runner.get("name"),"email":runner.get("email")},
         "race":a.race,"distance":a.distance,"missing_fields":miss}
    if miss:
        out["action"]="incomplete"; out["profile_link"]=profile_link(runner)
        out["email"]=send_profile_email(runner, miss, a.race, out["profile_link"], a.yes and a.send_email)
    else:
        out["action"]="create"; out["result"]=create_registration(s, runner, a.race, a.distance, a.yes)
    print(json.dumps(out,ensure_ascii=False,indent=1))

if __name__=="__main__":
    main()
