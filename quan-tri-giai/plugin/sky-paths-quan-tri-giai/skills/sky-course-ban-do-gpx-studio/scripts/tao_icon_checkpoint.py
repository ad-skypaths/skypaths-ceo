#!/usr/bin/env python3
"""Tạo biểu tượng PNG có chữ (CP1, CP2, START, FINISH...) để gắn lên điểm trạm trong Google My Maps.

Màu lấy theo vai trò từ bộ nhận diện của ĐÚNG giải (kv_nap.py / tệp NhanDien), không chép cứng:
  --nen  : màu nền thẻ (thường là màu chữ chính hoặc màu nhấn của giải)
  --chu  : màu chữ trên thẻ (thường là màu nền giải)
  --vien : màu viền (không bắt buộc)

Ví dụ:
  python3 tao_icon_checkpoint.py --nhan START CP1 CP2 CP3 CP1.1 FINISH \
      --nen "#..." --chu "#..." --phong "/duong/dan/phong-dam.ttf" --ra "./Icon CP UTHG2026"

Mỗi nhãn ra một tệp <NHAN>.png (nền trong suốt): thẻ bo góc có chữ, mũi nhọn chỉ xuống đúng vị trí trạm.
"""
import argparse, os, sys
from PIL import Image, ImageDraw, ImageFont

PHONG_DU_PHONG = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]

def nap_phong(duong_dan, co):
    for p in ([duong_dan] if duong_dan else []) + PHONG_DU_PHONG:
        if p and os.path.exists(p):
            return ImageFont.truetype(p, co)
    sys.exit("Không tìm thấy phông. Truyền --phong là tệp .ttf/.otf của bộ nhận diện giải.")

def ve(nhan, nen, chu, vien, phong, cao=96):
    tam = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    co = int(cao * 0.5)
    f = nap_phong(phong, co)
    x0, y0, x1, y1 = tam.textbbox((0, 0), nhan, font=f)
    dem = int(cao * 0.22)
    rong = max(x1 - x0 + 2 * dem, cao)
    mui = int(cao * 0.28)
    img = Image.new("RGBA", (rong + 8, cao + mui + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    o = 4
    d.rounded_rectangle([o, o, o + rong, o + cao], radius=int(cao * 0.25), fill=nen,
                        outline=vien, width=4 if vien else 0)
    cx = o + rong // 2
    d.polygon([(cx - mui, o + cao - 2), (cx + mui, o + cao - 2), (cx, o + cao + mui)], fill=nen)
    if vien:
        d.line([(cx - mui, o + cao), (cx, o + cao + mui), (cx + mui, o + cao)], fill=vien, width=4)
    d.text((cx, o + cao // 2), nhan, font=f, fill=chu, anchor="mm")
    return img

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--nhan", nargs="+", required=True)
    a.add_argument("--nen", required=True)
    a.add_argument("--chu", required=True)
    a.add_argument("--vien")
    a.add_argument("--phong")
    a.add_argument("--ra", required=True)
    a.add_argument("--cao", type=int, default=96)
    g = a.parse_args()
    os.makedirs(g.ra, exist_ok=True)
    for n in g.nhan:
        p = os.path.join(g.ra, n.replace("/", "-").replace(" ", "") + ".png")
        if os.path.exists(p):
            sys.exit(f"Đã có {p}: không ghi đè. Chuyển bản cũ vào thư mục Old trước.")
        ve(n, g.nen, g.chu, g.vien, g.phong, g.cao).save(p)
        print(p)

if __name__ == "__main__":
    main()
