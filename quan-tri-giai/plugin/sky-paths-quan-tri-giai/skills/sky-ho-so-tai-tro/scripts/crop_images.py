# -*- coding: utf-8 -*-
"""
CẮT dải đầu/chân ảnh trong assets.json để KHÔNG còn logo/hình mờ lạ.

⚠️ ẢNH SỰ KIỆN RJ: gần như LUÔN có một dải logo nhà tài trợ **đè trực tiếp lên mép TRÊN**
(ví dụ COOLMATE, "Thể Thao Văn Hóa", logo Race Jungle ở 2 góc trên) và thường có hình mờ ở
mép DƯỚI. Đây KHÔNG phải dải đen tách biệt — logo nằm chồng lên chính ảnh, nên phải cắt ĐỦ SÂU
mới sạch. Sót một mảnh logo = LỖI (đã bị Tổng giám đốc chê nhiều lần).

Cách chạy:
  # 1) CẮT (mặc định mép trên 12% + mép dưới 9% — đủ cho đa số ảnh RJ; tăng nếu còn sót)
  python3 crop_images.py <assets.json> key1 key2 key3:0.16,0.11 ...
      - key            -> cắt mặc định 0.12 / 0.09
      - key:top,bottom -> cắt tuỳ chỉnh, top = mép trên, bottom = mép dưới (ví dụ key:0.16,0.11 khi dải logo cao hơn)
  # 2) BẢNG ẢNH GHÉP để TỰ XEM MÉP ảnh TRƯỚC & SAU khi cắt (bắt buộc):
  python3 crop_images.py <assets.json> --montage <out.png> key1 key2 ...
      -> ghép các ảnh (giữ nguyên, không cắt) rộng ~560px/ảnh + nhãn khoá để nhìn rõ 2 mép.

QUY TRÌNH BẮT BUỘC (xem references/image-rules.md §2):
  a) Cắt lại LUÔN từ bản GỐC (assets.pre-crop.json) — đừng cắt chồng lên ảnh đã cắt.
  b) Cắt MỌI ảnh nội dung dùng trong bộ trang (ảnh đầu trang + ảnh cảnh quan + mọi ảnh hoạt động), không bỏ sót ảnh nào.
  c) Sau khi cắt -> xuất --montage và TỰ SOI: nếu còn BẤT KỲ mảnh logo/hình mờ ở mép trên/dưới của ảnh nào
     -> tăng mức cắt riêng ảnh đó (ví dụ 0.16,0.11 hoặc 0.2,0.12) và làm lại, tới khi mép SẠCH hoàn toàn.
  d) Ảnh vốn đã sạch (ví dụ cảnh quan không logo) thì KHÔNG cắt (tránh cắt mất cảnh) — kiểm bằng bảng ảnh ghép trước.
  e) KHÔNG cắt logo (p_/t_/lg_/rj_/brand_logo). KHÔNG tự cắt logo Race Jungle khỏi ảnh — dùng bản logo chuẩn đặt chồng lên.
"""
import json, base64, io, sys, os
from PIL import Image, ImageOps, ImageDraw, ImageFont

def _font(size=15):
    """Phông có dấu tiếng Việt. Phông mặc định của thư viện ảnh KHÔNG vẽ được dấu -> ra ô vuông."""
    for f in ("/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
              "/Library/Fonts/Arial Unicode.ttf",
              "/System/Library/Fonts/Helvetica.ttc",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            try: return ImageFont.truetype(f, size)
            except Exception: pass
    return ImageFont.load_default()

def _load(A, key):
    if key not in A or not str(A[key]).startswith("data:"):
        return None, None
    head, b64 = A[key].split(",", 1)
    try:
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(base64.b64decode(b64)))).convert("RGB")
    except Exception as e:
        # Ảnh hỏng trong assets.json: báo rõ thay vì để cả script ném lỗi và dừng giữa chừng.
        print("  ! ẢNH HỎNG, không đọc được: %s (%s)" % (key, e))
        return None, None
    return head, im

def crop_key(A, key, top=0.12, bottom=0.09):
    head, im = _load(A, key)
    if im is None:
        print("  bỏ qua (không có/không phải ảnh):", key); return False
    w, h = im.size
    t = int(h*top); b = int(h*(1-bottom))
    im2 = im.crop((0, t, w, b))
    fmt = "PNG" if "png" in head else "JPEG"
    buf = io.BytesIO()
    im2.save(buf, fmt, quality=88) if fmt == "JPEG" else im2.save(buf, fmt)
    A[key] = f"data:image/{'png' if fmt=='PNG' else 'jpeg'};base64," + base64.b64encode(buf.getvalue()).decode()
    print(f"  cropped {key}: {w}x{h} -> {im2.size}  (top {top}, bottom {bottom})")
    return True

def montage(A, out, keys, cellw=560):
    ims = []
    thieu = []
    for k in keys:
        _, im = _load(A, k)
        if im is None:
            thieu.append(k)          # D3: TRƯỚC ĐÂY bỏ qua im lặng -> duyệt bảng ảnh ghép thiếu ảnh mà tưởng đủ
            continue
        goc_w, goc_h = im.size                 # D4: kích thước THẬT, phải lấy TRƯỚC khi thu nhỏ
        r = cellw / im.width
        im = im.resize((cellw, max(1, int(im.height*r))))
        c = Image.new("RGB", (cellw, im.height+26), (12, 12, 12))
        c.paste(im, (0, 26))
        d = ImageDraw.Draw(c)
        canh_dai = max(goc_w, goc_h)
        canh_bao = "" if canh_dai >= 1200 else "  << CẠNH DÀI < 1200, DỄ VỠ KHI PHÓNG TO"
        d.text((6, 5), f"{k}  {goc_w}x{goc_h}{canh_bao}",
               fill=(255, 190, 0) if not canh_bao else (255, 90, 90), font=_font(15))
        # D5: kẻ CẢ HAI mép — mép dưới là nơi có hình mờ, trước đây không có vạch để soi
        d.line([(0, 26), (cellw, 26)], fill=(255, 0, 0))
        d.line([(0, c.height-1), (cellw, c.height-1)], fill=(255, 0, 0))
        ims.append(c)
    if not ims:
        print("montage: no images"); return
    W = cellw; H = sum(i.height+6 for i in ims)
    m = Image.new("RGB", (W, H), (0, 0, 0)); y = 0
    for i in ims:
        m.paste(i, (0, y)); y += i.height+6
    m.save(out); print("montage saved", out, m.size)
    if thieu:
        print("  !! %d KHOÁ KHÔNG CÓ TRONG assets.json, ĐÃ BỊ BỎ KHỎI MONTAGE: %s" % (len(thieu), ", ".join(thieu)))
        print("     -> Đừng duyệt montage này. Sửa tên khoá rồi chạy lại.")

def main():
    apath = sys.argv[1]
    A = json.load(open(apath, encoding="utf-8"))
    args = sys.argv[2:]
    if args and args[0] == "--montage":
        out = args[1]; montage(A, out, args[2:]); return
    # C6: TRƯỚC ĐÂY script KHÔNG hề tạo assets.pre-crop.json dù tài liệu bắt buộc phải cắt từ bản gốc.
    #     Hậu quả: chạy lần hai là cắt chồng (12% của ảnh đã cắt 12%), không quay lại được.
    import os
    goc = os.path.join(os.path.dirname(apath) or ".", "assets.pre-crop.json")
    if not os.path.exists(goc):
        json.dump(A, open(goc, "w", encoding="utf-8"), ensure_ascii=False)
        print("  Đã tạo bản gốc:", goc, "(lần crop sau hãy crop TỪ file này)")
    else:
        print("  Đã có bản gốc:", goc, "— nhớ crop TỪ bản gốc, đừng crop chồng.")

    for spec in args:
        if ":" in spec:
            k, tb = spec.split(":"); tp, bt = [float(x) for x in tb.split(",")]
        else:
            k, tp, bt = spec, 0.12, 0.09
        crop_key(A, k, tp, bt)
    json.dump(A, open(apath, "w", encoding="utf-8"), ensure_ascii=False)
    print("Đã lưu", apath)

if __name__ == "__main__":
    main()
