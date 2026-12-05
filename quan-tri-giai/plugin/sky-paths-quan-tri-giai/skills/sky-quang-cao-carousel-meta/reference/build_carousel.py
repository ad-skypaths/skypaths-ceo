#!/usr/bin/env python3
"""
build_carousel.py — dựng thẻ poster cho carousel Meta (RJ).
Rút gọn từ build_ads.py (UTCB). Mỗi thẻ: ảnh cắt lấp đầy 1:1 1080x1080 + dải chuyển màu ở đáy
+ chữ NUNG theo ngôn ngữ thị trường (thanh dòng nhỏ phía trên + tiêu đề + 1 dòng phụ). KHÔNG có nút kêu gọi dạng viên thuốc.
Ảnh KOL có dấu bản quyền CH-Alpha -> chalpha=True để cắt 9% đáy. Ảnh flycam đã có logo giải -> để nguyên.

Chọn phông theo ngôn ngữ (lang):
  vi/en -> Lato-Black
  zh    -> Noto Sans CJK TC Bold (chỉ số 3 trong NotoSansCJK-Bold.ttc)
  ja    -> Noto Sans CJK JP Bold (chỉ số 0)
  ko    -> Noto Sans CJK KR Bold (chỉ số 1)
  th    -> Noto Sans Thai Bold (cần cài; chưa có -> dự phòng bằng Lato, cảnh báo)

Cấu hình từng thẻ qua danh sách C; chạy: python3 build_carousel.py
Đầu ra: <OUT>/car01.jpg ... — rồi chép sang Downloads để tải lên GitHub.
"""
from PIL import Image, ImageDraw, ImageFont
import os

# ---- ĐƯỜNG DẪN (đổi theo máy / ổ đang gắn hiện tại) ----
SRC = os.path.expanduser("~/Downloads/carousel_src")   # ảnh gốc
OUT = os.path.expanduser("~/Downloads/carousel_out")   # thẻ xuất
os.makedirs(OUT, exist_ok=True)

FONTS = {
    "lato": "/System/Library/Fonts/Supplemental/Arial Bold.ttf",  # dự phòng nếu chưa có Lato-Black
    "lato_black": os.path.expanduser("~/Library/Fonts/Lato-Black.ttf"),
    "cjk": "/System/Library/Fonts/Supplemental/NotoSansCJK-Bold.ttc",
    "thai": os.path.expanduser("~/Library/Fonts/NotoSansThai-Bold.ttf"),
}

def font(lang, size):
    try:
        if lang in ("vi", "en"):
            p = FONTS["lato_black"] if os.path.exists(FONTS["lato_black"]) else FONTS["lato"]
            return ImageFont.truetype(p, size)
        if lang == "zh":
            return ImageFont.truetype(FONTS["cjk"], size, index=3)
        if lang == "ja":
            return ImageFont.truetype(FONTS["cjk"], size, index=0)
        if lang == "ko":
            return ImageFont.truetype(FONTS["cjk"], size, index=1)
        if lang == "th":
            if os.path.exists(FONTS["thai"]):
                return ImageFont.truetype(FONTS["thai"], size)
            print("!! CHƯA có font Thai — fallback Lato, chữ Thái có thể lỗi. Cài NotoSansThai-Bold.ttf.")
            return ImageFont.truetype(FONTS["lato"], size)
    except Exception as e:
        print("font err", e)
    return ImageFont.truetype(FONTS["lato"], size)

W = H = 1080
GSTART = 0.40  # dải chuyển màu bắt đầu từ 40% chiều cao

def cover_crop(im, w, h):
    sw, sh = im.size
    scale = max(w / sw, h / sh)
    nw, nh = int(sw * scale), int(sh * scale)
    im = im.resize((nw, nh), Image.LANCZOS)
    return im.crop(((nw - w) // 2, (nh - h) // 2, (nw - w) // 2 + w, (nh - h) // 2 + h))

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def render(spec):
    src = os.path.join(SRC, spec["img"])
    im = cover_crop(Image.open(src).convert("RGB"), W, H)
    if spec.get("chalpha"):  # cắt dấu bản quyền CH-Alpha ở đáy
        im = im.crop((0, 0, W, int(H * 0.91)))
        im = cover_crop(im, W, H)
    # dải chuyển màu ở đáy
    grad = Image.new("L", (1, H), 0)
    for y in range(H):
        f = max(0, (y / H - GSTART) / (1 - GSTART))
        grad.putpixel((0, y), int(215 * f))
    grad = grad.resize((W, H))
    black = Image.new("RGB", (W, H), (0, 0, 0))
    im = Image.composite(black, im, grad)

    d = ImageDraw.Draw(im)
    lang = spec.get("lang", "vi")
    M = 72
    y = H - M
    # dòng phụ (dưới cùng)
    if spec.get("sub"):
        f = font(lang, 40)
        for ln in reversed(wrap(d, spec["sub"], f, W - 2 * M)):
            y -= 52
            d.text((M, y), ln, font=f, fill=(235, 235, 235))
        y -= 14
    # tiêu đề
    fh = font(lang, 72)
    for ln in reversed(wrap(d, spec["headline"], fh, W - 2 * M)):
        y -= 84
        d.text((M, y), ln, font=fh, fill=(255, 255, 255))
    # thanh dòng nhỏ phía trên (màu nhấn theo giải)
    if spec.get("eyebrow"):
        fe = font(lang, 34)
        tw = d.textlength(spec["eyebrow"], font=fe)
        y -= 66
        ac = spec.get("accent", (224, 122, 63))
        d.rectangle([M, y, M + tw + 40, y + 50], fill=ac)
        d.text((M + 20, y + 7), spec["eyebrow"], font=fe, fill=(255, 255, 255))

    out = os.path.join(OUT, spec["out"])
    im.save(out, "JPEG", quality=90)
    print("OK", out)

# ---- CẤU HÌNH THẺ (ví dụ VN — sửa img/eyebrow/headline/sub/lang theo task) ----
ACCENT_UTCB = (224, 122, 63)
C = [
    # {"img":"vuha.jpg","chalpha":True,"lang":"vi","accent":ACCENT_UTCB,
    #  "eyebrow":"CAO BẰNG · 27–29.11","headline":"Chạy giữa mùa dã quỳ","sub":"Bản Giốc gọi tên bạn","out":"car01.jpg"},
]

if __name__ == "__main__":
    if not C:
        print("Chưa cấu hình C[] — thêm card rồi chạy lại.")
    for s in C:
        render(s)
