#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
send-mass-mail-brevo — engine GỬI MAIL HÀNG LOẠT qua BREVO Transactional API
(POST https://api.brevo.com/v3/smtp/email, curl trên MÁY HOST).

GENERIC: không dính nội dung chiến dịch nào. TASK tự render sẵn từng mail
(subject/html/text) rồi truyền vào đây qua 1 file JSON messages; engine chỉ lo
GỬI + chống trùng (ledger) + delay + report.

Đây là chế độ "mỗi người 1 nội dung" (personalized / birthday-style). Nếu gửi
CÙNG 1 nội dung cho cả list lớn (bản tin 40k) → NÊN dùng Brevo CAMPAIGN (tạo list
+ import + create campaign + send) qua Brevo MCP / dashboard, xem SKILL.md mục B.

Input JSON (--messages):
{
  "from": "Race Jungle <product@racejungle.com>",     # tuỳ chọn, override bằng --from
  "campaign": "rj-newsletter-2026-07",                 # tuỳ chọn → tag
  "idempotency_prefix": "rj-nl-20260728",              # tuỳ chọn → khoá ledger, override bằng --idempotency-prefix
  "messages": [ {"email":"a@x.com","subject":"...","html":"<...>","text":"..."}, ... ]
}

Key Brevo (v3 API key): --key-file | env BREVO_KEY | references/.brevo_key |
            (fallback) RJ Marketing/RJ MKT EMAIL/.brevo_key — ĐỌC, không tạo key mới.

⚠️ GỬI = HÀNH ĐỘNG GHI + TÍNH QUOTA. Mặc định DRY-RUN. Phải --yes mới gửi thật.
Chống trùng: Brevo KHÔNG có Idempotency-Key → engine dùng LEDGER file (lưu email đã gửi
theo prefix). Chạy lại sẽ BỎ QUA email đã gửi → an toàn khi resume.
Brevo tự xử lý hard/soft bounce + blocklist + mở/click tracking (xem dashboard Transactional).
"""
import argparse, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECTS = os.path.expanduser("~/Documents/Claude/Projects")
KEY_CANDIDATES = [
    os.path.join(HERE, "..", "references", ".brevo_key"),
    os.path.join(PROJECTS, "RJ Marketing", "RJ MKT EMAIL", ".brevo_key"),
]
API_URL = "https://api.brevo.com/v3/smtp/email"

def load_key(key_file=None):
    if os.environ.get("BREVO_KEY"):
        return os.environ["BREVO_KEY"].strip()
    for p in ([key_file] if key_file else []) + KEY_CANDIDATES:
        if p and os.path.exists(p):
            return open(p, encoding="utf-8").read().strip()
    raise SystemExit("Không tìm thấy Brevo key (--key-file | env BREVO_KEY | references/.brevo_key).")

def parse_sender(s):
    m = re.match(r"^\s*(.*?)\s*<([^>]+)>\s*$", s or "")
    if m:
        return {"name": (m.group(1) or "Race Jungle").strip(), "email": m.group(2).strip()}
    return {"name": "Race Jungle", "email": (s or "").strip()}

def load_ledger(path):
    if path and os.path.exists(path):
        try:
            return set(x.lower() for x in json.load(open(path, encoding="utf-8")))
        except Exception:
            return set()
    return set()

def save_ledger(path, sent_set):
    if path:
        json.dump(sorted(sent_set), open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--messages", required=True, help="File JSON {from?,campaign?,idempotency_prefix?,messages:[...]}")
    ap.add_argument("--from", dest="sender", help="From (override). VD 'Race Jungle <product@racejungle.com>'")
    ap.add_argument("--campaign", help="Tag campaign (override)")
    ap.add_argument("--idempotency-prefix", help="Khoá ledger chống trùng (override). Nên gồm ngày, vd rj-nl-YYYYMMDD")
    ap.add_argument("--key-file")
    ap.add_argument("--ledger", help="File ledger email đã gửi (mặc định .sent_<prefix>.json cạnh file messages)")
    ap.add_argument("--reply-to", help="Reply-To email (tuỳ chọn)")
    ap.add_argument("--delay", type=float, default=0.5, help="Giây nghỉ giữa 2 mail (mặc định 0.5)")
    ap.add_argument("--report", help="Ghi kết quả JSON ra file")
    ap.add_argument("--yes", action="store_true", help="GỬI THẬT. Bỏ = DRY-RUN.")
    a = ap.parse_args()

    spec = json.load(open(a.messages, encoding="utf-8"))
    msgs = spec.get("messages") or []
    sender = parse_sender(a.sender or spec.get("from") or "Race Jungle <product@racejungle.com>")
    campaign = a.campaign or spec.get("campaign")
    prefix = a.idempotency_prefix or spec.get("idempotency_prefix") or ("mass-" + time.strftime("%Y%m%d"))
    ledger_path = a.ledger or os.path.join(os.path.dirname(os.path.abspath(a.messages)), ".sent_%s.json" % prefix)
    already = load_ledger(ledger_path)

    # khử trùng trong file + bỏ email đã có trong ledger
    seen, clean, skipped = set(), [], 0
    for m in msgs:
        e = (m.get("email") or "").strip()
        if not e or "@" not in e or e.lower() in seen:
            continue
        seen.add(e.lower())
        if e.lower() in already:
            skipped += 1
            continue
        clean.append(m)

    if not a.yes:
        out = {"dryrun": True, "to_send": len(clean), "skipped_already_sent": skipped,
               "from": sender, "campaign": campaign, "idempotency_prefix": prefix,
               "ledger": ledger_path, "sample": [m.get("email") for m in clean[:5]]}
        print(json.dumps(out, ensure_ascii=False)); return

    key = load_key(a.key_file)
    results = []; ok = 0
    for i, m in enumerate(clean):
        email = m["email"].strip()
        payload = {"sender": sender, "to": [{"email": email}],
                   "subject": m.get("subject", ""),
                   "htmlContent": m.get("html", "") or "<p></p>",
                   "textContent": m.get("text", "")}
        if a.reply_to:
            payload["replyTo"] = {"email": a.reply_to}
        if campaign:
            payload["tags"] = [campaign]
        body = json.dumps(payload).encode("utf-8")
        try:
            cp = subprocess.run(["curl", "-sS", "-m", "30", "-X", "POST", API_URL,
                                 "-H", "api-key: " + key,
                                 "-H", "accept: application/json",
                                 "-H", "content-type: application/json",
                                 "--data-binary", "@-"], input=body, capture_output=True)
            raw = cp.stdout.decode("utf-8", "replace").strip()
            try: j = json.loads(raw)
            except Exception: j = {}
            if j.get("messageId"):
                results.append({"email": email, "status": 201, "id": j["messageId"]}); ok += 1
                already.add(email.lower())
            else:
                results.append({"email": email, "status": "ERR", "err": (raw or cp.stderr.decode()[:200])[:200]})
        except Exception as e:
            results.append({"email": email, "status": "ERR", "err": str(e)[:200]})
        # lưu ledger sau mỗi mail để resume an toàn nếu ngắt giữa chừng
        save_ledger(ledger_path, already)
        print(i + 1, email, results[-1].get("id") or results[-1].get("err"), flush=True)
        time.sleep(a.delay)

    summary = {"to_send": len(clean), "sent": ok, "failed": len(clean) - ok,
               "skipped_already_sent": skipped, "dryrun": False, "ledger": ledger_path}
    if a.report:
        json.dump({"summary": summary, "results": results}, open(a.report, "w"), ensure_ascii=False, indent=1)
    print("DONE " + json.dumps(summary, ensure_ascii=False))

if __name__ == "__main__":
    main()
