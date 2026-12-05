#!/usr/bin/env python3
# Biến HTML có ảnh ngoài (img/*.jpg|png) thành HTML TỰ CHỨA: nhúng ảnh base64 (thu nhỏ+nén).
# Mục đích: trang không còn yêu cầu tải ảnh riêng -> KHÔNG BAO GIỜ vỡ ảnh do bộ nhớ đệm/404 trên máy khách.
# Dùng SAU build_landing.py. Deploy bản site_inline/ (chỉ cần index.html) + vercel.json no-store.
import os, re, base64, io
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(BASE, "site")          # thư mục bản dựng có img/  (sửa theo dự án)
OUT  = os.path.join(BASE, "site_inline")    # nơi xuất HTML tự chứa
PAGES = [""]                                 # "" = trang gốc; thêm "caobang","hagiang"... nếu chia theo đường dẫn con

def enc(path, mw, q):
    ext = path.rsplit(".", 1)[1].lower()
    if ext == "png":
        im = Image.open(path).convert("RGBA")
        if im.width > mw: im = im.resize((mw, int(im.height*mw/im.width)), Image.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "PNG"); mime = "image/png"
    else:
        im = Image.open(path).convert("RGB")
        if im.width > mw: im = im.resize((mw, int(im.height*mw/im.width)), Image.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=q, optimize=True); mime = "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(buf.getvalue()).decode()}"

def params(name):
    if "logo" in name: return (700, 0)                          # logo png trong suốt
    if name.startswith("hero") or name == "emotion.jpg": return (1600, 80)  # ảnh nền lớn
    return (1000, 74)                                           # ảnh bộ ảnh

def process(page):
    src = os.path.join(SITE, page, "index.html") if page else os.path.join(SITE, "index.html")
    imgdir = os.path.join(SITE, page, "img") if page else os.path.join(SITE, "img")
    html = open(src, encoding="utf-8").read()
    cache = {}
    def repl(m):
        f = m.group(1)
        if f not in cache:
            mw, q = params(f); cache[f] = enc(os.path.join(imgdir, f), mw, q)
        return cache[f]
    html = re.sub(r"img/([\w.\-]+\.(?:jpg|jpeg|png))", repl, html)  # thay cả src="" và url('')
    outp = os.path.join(OUT, page, "index.html") if page else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    open(outp, "w", encoding="utf-8").write(html)
    print(f"{page or 'root':10s} -> {len(html)/1e6:.2f} MB")

# vercel.json no-store (ép trình duyệt luôn lấy HTML mới)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "vercel.json"), "w").write(
    '{\n  "headers": [\n    { "source": "/(.*)", "headers": [ { "key": "Cache-Control", "value": "no-store, must-revalidate" } ] }\n  ]\n}\n')

for p in PAGES: process(p)
print("DONE inline -> deploy site_inline/ (index.html tự chứa + vercel.json)")
