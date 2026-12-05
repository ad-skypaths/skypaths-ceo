# -*- coding: utf-8 -*-
"""
Gom ảnh giải RJ + logo 4 giải + logo RJ + (tùy chọn) logo nhãn → assets.json (base64, để bộ dựng nhúng).
Chạy: python3 build_assets.py   (sửa ROOT + các đường dẫn cho đúng máy)

KHOÁ bộ dựng cần (danh sách này trước đây thiếu, đã bổ sung):
  - ảnh nội dung: hero · các khoá dùng trong LANDSCAPES và BENEFITS của từng nhãn
  - 4 ảnh Sân khấu thiên nhiên: q_bangioc (Cao Bằng) · q_cp_tree (Cúc Phương) · q_hg_nhoque (Hà Giang) · q_fsp_summit (Fansipan)
  - artalbum  ← BẮT BUỘC: ảnh dự phòng cho trang đoạn phim khi IN ra tệp tài liệu di động (khung iframe YouTube in ra TRẮNG)
  - logo giải: lg_utcb · lg_cpjp · lg_uthg · lg_fsp
  - logo nhãn hiệu: t_<stem> (13 cái) — chạy scripts/partner_logos.py
  - logo đối tác: p_<stem> — chạy scripts/partner_logos.py
  - rj_logo (bản TRẮNG) · rj_logo_dark (bản MÀU) · brand_logo (logo nhãn)

⚠️ KHÔNG ĐÚNG như bản cũ ghi: bộ dựng **KHÔNG** "bỏ qua ảnh đó" khi thiếu khoá. Trước v6.4 nó vẫn sinh
   <img src=""> và background-image:url() rỗng rồi báo thành công. Từ v6.4 bộ dựng TỰ DỪNG và liệt kê
   từng khoá thiếu — nhưng vẫn nên nạp đủ ở đây thay vì để bộ dựng chặn.

⚠️ LOGO NHÃN: enc_logo() mặc định GỠ NỀN TRẮNG. Với logo nhiều lớp màu hoặc có linh vật (mảng trắng NẰM
   TRONG hình), phép gỡ này làm "thủng" logo. Với loại đó hãy gọi enc_logo(path, white_to_transparent=False)
   để giữ nguyên logo gốc — xem references/image-rules.md mục 3.
"""
import io, base64, json, os
from PIL import Image
import numpy as np
Image.MAX_IMAGE_PIXELS=None

ROOT="/sessions/<session>/mnt/Projects"   # SỬA: gốc Projects trên máy (xem bảng ánh xạ đường dẫn trong lời dặn hệ thống)
RJM=f"{ROOT}/RJ Marketing"
LOGODIR=f"{ROOT}/00 Race Jungle/Logo & Avatar"

def enc_jpg(p,maxw=1150,q=82):
    im=Image.open(p).convert("RGB")
    if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)))
    b=io.BytesIO(); im.save(b,"JPEG",quality=q); return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
def enc_logo(p,maxw=620,white_to_transparent=True):
    im=Image.open(p).convert("RGBA"); a=np.array(im)
    if white_to_transparent:
        R,G,B=a[:,:,0],a[:,:,1],a[:,:,2]; a[:,:,3]=np.where((R>238)&(G>238)&(B>238),0,a[:,:,3]); im=Image.fromarray(a)
    arr=np.array(im); ys,xs=np.where(arr[:,:,3]>8)
    if len(xs): im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)))
    b=io.BytesIO(); im.save(b,"PNG"); return "data:image/png;base64,"+base64.b64encode(b.getvalue()).decode()
def rj_white(p,maxw=620):  # logo RJ bản đen-trên-trong → đặt RGB=255, giữ kênh trong suốt
    im=Image.open(p).convert("RGBA"); a=np.array(im); a[:,:,0:3]=255; im=Image.fromarray(a)
    arr=np.array(im); ys,xs=np.where(arr[:,:,3]>8)
    # D10: thiếu phép kiểm này thì tệp logo không có kênh trong suốt hữu ích sẽ làm xs.min() ném ValueError
    #      và cả script dừng giữa chừng, mất toàn bộ công việc của lần chạy.
    if len(xs): im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    else: print("  ! rj_white:",p,"không có vùng alpha — giữ nguyên khung ảnh")
    if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)))
    b=io.BytesIO(); im.save(b,"PNG"); return "data:image/png;base64,"+base64.b64encode(b.getvalue()).decode()

# ẢNH SỰ KIỆN: ánh xạ khoá→tệp. SỬA đường dẫn theo kho ảnh (RJ Marketing/<GIẢI> Highlights/...). Chọn ảnh ĐẸP, ĐÚNG NGỮ CẢNH.
PHOTOS={
 # "hero": f"{RJM}/UTHG2026 Highlights/.../FLY0001.jpg",
 # "trail": ..., "ridge": ..., "kol1": ..., "expo": ..., ...
}
# LOGO 4 GIẢI (bản màu ngang). SỬA đường dẫn nếu khác.
RACE_LOGOS={
 "lg_utcb": f"{LOGODIR}/Logo Ultral Trail Cao Bằng/UTCB-logo-01.png",
 "lg_cpjp": f"{LOGODIR}/Logo Jungle Paths/CPJP Logo goc.png",
 "lg_uthg": f"{LOGODIR}/Logo Ultra Trail/UTHG (New 2026)/Logo UTHG (new)-02.png",
 "lg_fsp":  f"{LOGODIR}/Logo Sky Paths/Logo Fansipan Sky Paths/Logo Fansipan Sky Paths (new)-02.png",
}
RJ_WHITE = f"{LOGODIR}/Logo Race Jungle/logo RJ - den trang-02.png"   # bản đen-trên-trong → tô trắng
RJ_COLOR = f"{LOGODIR}/Logo Race Jungle/LOGO_RJ 400x96.png"           # bản màu (nền sáng)
BRAND_LOGO_FILE = None   # ví dụ "/sessions/<session>/mnt/Downloads/brand-logo.png" (đã tải qua Chrome); để None nếu chưa có

A={}
# tái dùng bộ ảnh cũ nếu có (giữ ảnh đã gom trước đó)
if os.path.exists("assets.json"):
    try: A=json.load(open("assets.json"))
    except: A={}
for k,p in PHOTOS.items():
    if os.path.exists(p): A[k]=enc_jpg(p)
    else: print("MISSING photo",k,p)
for k,p in RACE_LOGOS.items():
    if os.path.exists(p): A[k]=enc_logo(p)
    else: print("MISSING logo",k,p)
if os.path.exists(RJ_WHITE): A["rj_logo"]=rj_white(RJ_WHITE)
if os.path.exists(RJ_COLOR): A["rj_logo_dark"]=enc_logo(RJ_COLOR)
if BRAND_LOGO_FILE and os.path.exists(BRAND_LOGO_FILE):
    A["brand_logo"]=enc_logo(BRAND_LOGO_FILE)   # white_to_transparent: gỡ nền trắng logo nhãn
json.dump(A,open("assets.json","w"),ensure_ascii=False)
print("assets.json keys:",len(A))

# B4 + A5: tổng kết để không im lặng nữa
_thieu=[]
if not PHOTOS:
    print("\n  !! PHOTOS RỖNG — file này ship sẵn với toàn bộ danh sách ảnh bị chú thích.")
    print("     assets.json vừa tạo KHÔNG có ảnh nội dung nào. Điền PHOTOS rồi chạy lại.")
for _k in ["rj_logo","artalbum"]:
    if not A.get(_k): _thieu.append(_k)
if not any(k.startswith("lg_") for k in A): _thieu.append("lg_* (logo giải)")
if not any(k.startswith("t_")  for k in A): _thieu.append("t_* (logo nhãn hiệu — chạy partner_logos.py)")
if not any(k.startswith("p_")  for k in A): _thieu.append("p_* (logo đối tác — chạy partner_logos.py)")
if _thieu:
    print("\n  !! CÒN THIẾU:", ", ".join(_thieu))
    print("     Builder v6.4 sẽ DỪNG nếu bản dựng dùng tới các khoá này.")
else:
    print("  Đủ nhóm khoá cơ bản.")
