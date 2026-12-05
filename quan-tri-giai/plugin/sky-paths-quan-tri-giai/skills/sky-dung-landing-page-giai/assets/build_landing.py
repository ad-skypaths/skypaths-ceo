#!/usr/bin/env python3
"""
build_landing.py — dựng landing page cho 1 giải RJ từ khuôn mẫu + ảnh đã chọn.
Sửa CONFIG rồi chạy:  python3 build_landing.py
Xuất: <OUT>/deploy/ (index.html + img/)  và  <OUT>/deploy_flat/ (phẳng để tải lên GitHub).
Yêu cầu: pip install pillow pillow-heif --break-system-packages
"""
import os, io
from PIL import Image, ImageOps
try:
    import pillow_heif; pillow_heif.register_heif_opener()
except Exception: pass

# ================= CẤU HÌNH (sửa theo giải) =================
TEMPLATE = "landing-template.html"          # cùng thư mục
OUT      = "."                               # nơi tạo deploy/ & deploy_flat/
LOGO     = "/path/to/<giai>/Logo/Logo_white.png"
IMG_SRC_DIR = "/path/to/<giai>/Landing page/Anh da chon"  # ảnh đã chọn
# gán: tên tệp trong Anh da chon (không đuôi)  ->  khoá trong khuôn mẫu  ->  tên phẳng
PICK = [
  ("01_HERO_bienmay_thacmay","HERO","hero"),
  ("02_HERO-alt_daynui_bienmay","HERO2","hero2"),
  ("03_story_runner_binhminh","STORY","story"),
  ("04_daynui_binhminh_runner","STORY2","story2"),
  ("05_muavang_runner_vuive","MUAVANGR","muavangr"),
  ("06_muavang_ruongbacthang","RUONG","ruong"),
  ("07_trail_runner_xanh","TRAIL","trail"),
  ("08_trail_runner_canh","FORYOU","foryou"),
  ("09_daynui_hungvi","NUI","nui"),
  ("10_CTA_binhminh_cotmoc","CTA","cta"),
  ("11_ruong_doisong","DOISONG","doisong"),
  ("12_duongban_cong","CONG","cong"),
  ("13_thacnuoc","THAC","thac"),
]
LINKS = {
  "@@BUY@@": "https://racejungle.com/products/<slug>",
  "@@GPX@@": "https://drive.google.com/file/d/<id>/view",
  "@@FB@@" : "https://www.facebook.com/<fanpage>",
  "@@YT@@" : "<youtube_video_id>",
}
# tìm/thay chữ riêng của giải (khuôn mẫu mặc định là FSP; sửa sang giải khác tại đây)
REPLACE = {
  # "Fansipan": "Cúc Phương", "3.143m": "...", "08–09/8/2026": "...", "2.500.000đ": "...",
  # "FAN100": "...", "đến hết 14/7": "...", ...
}
BIG = {"HERO","HERO2","CTA","NUI","STORY"}   # ảnh nền lớn -> 1600px
# =========================================================

def find(stem):
    for e in (".jpg",".JPG",".jpeg",".JPEG",".png",".PNG",".HEIC",".heic"):
        p=os.path.join(IMG_SRC_DIR,stem+e)
        if os.path.exists(p): return p
    return None

def save_jpg(im, path, mw, q=84):
    im=ImageOps.exif_transpose(im.convert("RGB"))
    if im.width>mw: im=im.resize((mw,int(im.height*mw/im.width)),Image.LANCZOS)
    im.save(path,"JPEG",quality=q)

def b64(path):
    import base64
    with open(path,'rb') as f: return base64.b64encode(f.read()).decode()

def main():
    depimg=os.path.join(OUT,"deploy","img"); flat=os.path.join(OUT,"deploy_flat")
    os.makedirs(depimg,exist_ok=True); os.makedirs(flat,exist_ok=True)
    html=open(TEMPLATE,encoding="utf-8").read()
    for k,v in REPLACE.items(): html=html.replace(k,v)
    # ảnh -> deploy/img/<flat>.jpg + deploy_flat/<flat>.jpg ; khuôn mẫu dùng img/<flat>.jpg
    for stem,key,flatname in PICK:
        src=find(stem)
        if not src: print("MISS",stem); continue
        mw=1600 if key in BIG else 1100
        outp=os.path.join(depimg,flatname+".jpg"); save_jpg(Image.open(src),outp,mw)
        import shutil; shutil.copy(outp, os.path.join(flat,flatname+".jpg"))
        html=html.replace("@@"+key+"@@","img/%s.jpg"%flatname)
    # logo
    if os.path.exists(LOGO):
        lg=Image.open(LOGO).convert("RGBA")
        if lg.width>900: lg=lg.resize((900,int(lg.height*900/lg.width)),Image.LANCZOS)
        lg.save(os.path.join(depimg,"logo.png"),"PNG")
        import shutil; shutil.copy(os.path.join(depimg,"logo.png"), os.path.join(flat,"logo.png"))
        html=html.replace("@@LOGO@@","img/logo.png")
    for k,v in LINKS.items(): html=html.replace(k,v)
    open(os.path.join(OUT,"deploy","index.html"),"w",encoding="utf-8").write(html)
    # index phẳng: img/ -> thư mục gốc
    open(os.path.join(flat,"index.html"),"w",encoding="utf-8").write(html.replace("img/",""))
    import re
    left=set(re.findall(r"@@[A-Z0-9_]+@@",html))
    print("done. unresolved:",left or "none")
    print("-> deploy/ (bundle base64? no — dùng file rời) & deploy_flat/ (upload GitHub)")

if __name__=="__main__": main()
