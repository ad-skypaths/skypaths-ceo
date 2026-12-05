# -*- coding: utf-8 -*-
"""
RJ PHOTO INDEX — công cụ phụ thao tác tệp chỉ mục (chạy trong môi trường cách ly).
KHÔNG đọc ảnh (việc gán thẻ do khả năng nhìn ảnh của agent làm). Script chỉ lo:
- gộp bản ghi mới vào master.jsonl (chạy lại không trùng, theo file_id)
- cập nhật ledger.json
- xuất CSV để cập nhật bảng Google Sheet bản sao

Dùng:
  python3 index_lib.py merge  new_records.jsonl master.jsonl ledger.json TAXV
  python3 index_lib.py tocsv  master.jsonl out.csv
"""
import json, sys, csv, datetime

def load_jsonl(p):
    out={}
    try:
        for line in open(p, encoding="utf-8"):
            line=line.strip()
            if line:
                r=json.loads(line); out[r["file_id"]]=r
    except FileNotFoundError:
        pass
    return out

def save_jsonl(recs, p):
    with open(p,"w",encoding="utf-8") as f:
        for r in recs.values():
            f.write(json.dumps(r, ensure_ascii=False)+"\n")

def merge(new_p, master_p, ledger_p, taxv):
    master=load_jsonl(master_p)
    new=load_jsonl(new_p)
    now=datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    try: ledger=json.load(open(ledger_p,encoding="utf-8"))
    except FileNotFoundError: ledger={"taxonomy_version_current":taxv,"scanned":{},"folders":{}}
    ledger["taxonomy_version_current"]=taxv
    for fid,r in new.items():
        r.setdefault("taxonomy_version",taxv); r.setdefault("indexed_at",now)
        master[fid]=r  # ghi đè theo file_id → chạy lại không trùng
        ledger["scanned"][fid]={"taxonomy_version":r["taxonomy_version"],"indexed_at":r["indexed_at"]}
        fol=r.get("folder_id")
        if fol:
            ledger["folders"].setdefault(fol,{"count":0})
            ledger["folders"][fol]["last_scan"]=now
            ledger["folders"][fol]["count"]=sum(1 for x in master.values() if x.get("folder_id")==fol)
    save_jsonl(master, master_p)
    json.dump(ledger, open(ledger_p,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"merged {len(new)} → total {len(master)} | taxv {taxv}")

FLAT=["file_id","file_name","race","place_name","setting","brightness","time_of_day",
      "people_count","hero_score","category","scenery","action","flags","caption",
      "web_view_link","capture_time","taxonomy_version","confidence"]
def tocsv(master_p, out_p):
    master=load_jsonl(master_p)
    with open(out_p,"w",encoding="utf-8",newline="") as f:
        w=csv.writer(f); w.writerow(FLAT+["subjects_json"])
        for r in master.values():
            row=[]
            for k in FLAT:
                v=r.get(k,"")
                row.append("|".join(map(str,v)) if isinstance(v,list) else v)
            row.append(json.dumps(r.get("subjects",[]),ensure_ascii=False))
            w.writerow(row)
    print(f"csv → {out_p} ({len(master)} rows)")

if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="merge": merge(sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5])
    elif cmd=="tocsv": tocsv(sys.argv[2],sys.argv[3])
    else: print("cmd: merge | tocsv")
