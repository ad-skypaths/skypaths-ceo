# -*- coding: utf-8 -*-
"""
SOI ẢNH TRÊN ĐIỆN THOẠI — đo bằng máy, CẤM canh bằng mắt.  (sky-ho-so-tai-tro v6.4.1)

VẤN ĐỀ: trên điện thoại khung ảnh hẹp hơn ảnh gốc rất nhiều, `background-size:cover` sẽ
CẮT HAI BÊN ảnh. Nếu nhân vật lệch sang một bên thì bị cắt mất hoặc cắt ngang người —
đúng lỗi mà skill sky-thiet-ke-poster-mang-xa-hoi đã phải ra luật riêng để chặn.

Script này làm ba việc, giống quy trình "vẽ ô đỏ rồi nhìn" của skill làm poster:
  1. Tính CHÍNH XÁC phần trăm ảnh còn thấy được ở từng khung trên điện thoại.
  2. Xuất một bảng ảnh: mỗi ảnh hai ô — bên trái ảnh GỐC có phủ ĐỎ phần sẽ bị cắt,
     bên phải đúng những gì người xem trên điện thoại NHÌN THẤY.
  3. Cảnh báo ảnh nào còn dưới ngưỡng an toàn, kèm GỢI Ý điểm neo cần đặt.

Chạy:
    python3 mobile_check.py <assets.json> <build_<nhãn>.py> [--out kiem_tra_dien_thoai.png]

Sửa: KHÔNG sửa bằng cảm giác. Đọc số rồi khai điểm neo ở CONFIG NHÃN của bộ dựng:
    FOCUS = {"runner": "30% 50%", "award": "50% 35%"}
Nghĩa: "30% 50%" = giữ phần LỆCH TRÁI của ảnh; "50% 35%" = giữ phần TRÊN.
Nhân vật ở bên trái  -> số thứ nhất NHỎ hơn 50%.
Nhân vật ở bên phải  -> số thứ nhất LỚN hơn 50%.
Chủ thể ở nửa trên   -> số thứ hai NHỎ hơn 50%.
"""
import json, base64, io, sys, os, re
from PIL import Image, ImageDraw, ImageFont

# Tỉ lệ khung thật, đo bằng Playwright trên máy ảo iPhone 14 (390x844) ở bản v6.4.1.
# Từ v6.4.1, khung ảnh trên điện thoại BÁM THEO TỈ LỆ ẢNH GỐC (chặn trong [0.62 , 1.90]),
# nên ô ảnh lớn và ô 4 cảnh gần như không cắt gì. Riêng ảnh trang mở đầu vẫn tràn toàn
# màn hình dọc nên vẫn bị cắt mạnh — đó là lý do nó cần điểm neo.
AR_MIN, AR_MAX = 0.62, 1.90
KHUNG = {
    "hero":  (0.46, "Ảnh trang mở đầu — nền tràn toàn màn hình, tỉ lệ CỐ ĐỊNH"),
    "photo": (None, "Ô ảnh lớn ở các trang quyền lợi — bám tỉ lệ ảnh gốc"),
    "strip": (None, "Ô ảnh trong dải 4 cảnh thiên nhiên — bám tỉ lệ ảnh gốc"),
}
NGUONG = 0.70   # còn thấy dưới 70% bề ngang ảnh gốc = phải xử lý

def _font(size=15):
    for f in ("/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
              "/Library/Fonts/Arial Unicode.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            try: return ImageFont.truetype(f, size)
            except Exception: pass
    return ImageFont.load_default()

def _mo(A, key):
    v = A.get(key)
    if not v or not str(v).startswith("data:"): return None
    try: return Image.open(io.BytesIO(base64.b64decode(v.split(",",1)[1]))).convert("RGB")
    except Exception: return None

def _doc_builder(path):
    """Đọc bộ dựng để biết ảnh nào dùng ở khung nào, và điểm neo đang đặt."""
    s = open(path, encoding="utf-8").read()
    dung = {}
    m = re.search(r"HERO_IMG\s*=\s*[\"']([^\"']+)", s)
    if m: dung[m.group(1)] = "hero"
    m = re.search(r"LANDSCAPES\s*=\s*\[(.*?)\]\s*\n", s, re.S)
    if m:
        for k in re.findall(r"\(\s*[\"']([^\"']+)[\"']\s*,", m.group(1)): dung.setdefault(k, "strip")
    m = re.search(r"BENEFITS\s*=\s*\[(.*?)\n\]", s, re.S)
    if m:
        for k in re.findall(r"[\"']([a-z0-9_]+)[\"']\s*,\s*(?:True|False)\s*,", m.group(1)):
            dung.setdefault(k, "photo")
    focus = {}
    # Phải bỏ DÒNG CHÚ THÍCH trước khi đọc, nếu không sẽ đọc nhầm ví dụ FOCUS trong chú thích
    # (chính script này đã mắc lỗi đó ở lần chạy đầu).
    sach = "\n".join(l for l in s.splitlines() if not l.lstrip().startswith("#"))
    m = re.search(r"(?m)^FOCUS\s*=\s*\{(.*?)\}", sach, re.S)
    if m:
        for k, v in re.findall(r"[\"']([^\"']+)[\"']\s*:\s*[\"']([^\"']+)[\"']", m.group(1)): focus[k] = v
    return dung, focus

def _vung_thay_duoc(anh_w, anh_h, ti_le_khung, neo="50% 50%"):
    """Trả về (trái, trên, phải, dưới) phần ảnh gốc còn nhìn thấy khi phủ kín khung (cover)."""
    fx, fy = [float(x.strip().rstrip("%"))/100 for x in neo.split()]
    ti_le_anh = anh_w / anh_h
    if ti_le_anh > ti_le_khung:                 # ảnh RỘNG hơn khung -> cắt hai bên
        w = anh_h * ti_le_khung; h = anh_h
    else:                                        # ảnh CAO hơn khung -> cắt trên dưới
        w = anh_w; h = anh_w / ti_le_khung
    l = (anh_w - w) * fx; t = (anh_h - h) * fy
    return int(l), int(t), int(l + w), int(t + h)

def main():
    apath, bpath = sys.argv[1], sys.argv[2]
    out = "kiem_tra_dien_thoai.png"
    if "--out" in sys.argv: out = sys.argv[sys.argv.index("--out")+1]
    A = json.load(open(apath, encoding="utf-8"))
    dung, focus = _doc_builder(bpath)
    if not dung:
        print("Không đọc được khoá ảnh nào từ builder:", bpath); return

    o_w, o_h, pad = 460, 300, 30
    the, canh_bao = [], []
    for key, loai in sorted(dung.items(), key=lambda x: (x[1], x[0])):
        im = _mo(A, key)
        if im is None:
            canh_bao.append((key, loai, None, "KHÔNG CÓ trong assets.json")); continue
        ti_le_khung = KHUNG[loai][0]
        if ti_le_khung is None:                       # khung bám tỉ lệ ảnh, chỉ chặn hai đầu
            ti_le_khung = max(AR_MIN, min(AR_MAX, im.width / im.height))
        neo = focus.get(key, "50% 50%")
        l, t, r, b = _vung_thay_duoc(im.width, im.height, ti_le_khung, neo)
        pt_ngang = (r - l) / im.width
        pt_doc   = (b - t) / im.height
        if min(pt_ngang, pt_doc) < NGUONG:
            goi_y = ""
            if pt_ngang < NGUONG:
                goi_y = ('  -> Nhân vật lệch TRÁI thì đặt FOCUS["%s"]="25%% 50%%"; lệch PHẢI thì "75%% 50%%".' % key)
            canh_bao.append((key, loai, pt_ngang,
                "chỉ còn %.0f%% bề ngang và %.0f%% chiều cao ảnh gốc.%s" % (pt_ngang*100, pt_doc*100, goi_y)))

        # ô TRÁI: ảnh gốc, phủ ĐỎ phần bị cắt bỏ
        g = im.copy(); g.thumbnail((o_w, o_h))
        k = g.width / im.width
        ov = Image.new("RGBA", g.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
        d.rectangle([0,0,g.width,g.height], fill=(255,0,0,110))
        d.rectangle([int(l*k), int(t*k), int(r*k), int(b*k)], fill=(0,0,0,0))
        d.rectangle([int(l*k), int(t*k), int(r*k)-1, int(b*k)-1], outline=(0,255,120,255), width=3)
        g = Image.alpha_composite(g.convert("RGBA"), ov).convert("RGB")

        # ô PHẢI: đúng những gì điện thoại hiển thị
        p = im.crop((l, t, r, b)); p.thumbnail((o_w, o_h))
        the.append((key, loai, neo, pt_ngang, pt_doc, g, p))

    if not the:
        print("Không có ảnh nào để soi."); return
    hang_h = max(max(g.height, p.height) for *_x, g, p in the) + 46
    M = Image.new("RGB", (o_w*2 + pad*3, hang_h*len(the) + pad), (14,14,16))
    d = ImageDraw.Draw(M); f = _font(15); fs = _font(13)
    for i, (key, loai, neo, pn, pd, g, p) in enumerate(the):
        y = i*hang_h + pad//2
        mau = (120,230,150) if min(pn,pd) >= NGUONG else (255,90,90)
        d.text((pad, y), "%s  [%s]  điểm neo %s  —  còn %.0f%% ngang, %.0f%% dọc"
               % (key, loai, neo, pn*100, pd*100), fill=mau, font=f)
        d.text((pad, y+20), "ĐỎ = phần bị cắt bỏ · KHUNG XANH = phần giữ lại", fill=(150,150,150), font=fs)
        M.paste(g, (pad, y+40)); M.paste(p, (pad*2 + o_w, y+40))
    M.save(out)
    print("Đã lưu bảng soi:", out, M.size)
    print("Bên TRÁI = ảnh gốc, đỏ là phần bị cắt. Bên PHẢI = đúng cái người xem trên điện thoại nhìn thấy.")
    if canh_bao:
        print("\n  !! %d ẢNH DƯỚI NGƯỠNG AN TOÀN (%.0f%%):" % (len(canh_bao), NGUONG*100))
        for key, loai, pt, msg in canh_bao: print("   X %-16s [%s] %s" % (key, loai, msg))
        print("\n  Ảnh trang mở đầu luôn bị cắt nhiều vì nền tràn toàn màn hình dọc — đó là thiết kế,")
        print("  nhưng VẪN phải kiểm: nếu chủ thể lệch một bên thì đặt điểm neo, hoặc đổi ảnh khác.")
    else:
        print("\n  Mọi ảnh đều giữ được từ %.0f%% trở lên. Đạt." % (NGUONG*100))

if __name__ == "__main__":
    main()
