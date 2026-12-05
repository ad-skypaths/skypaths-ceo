# -*- coding: utf-8 -*-
"""
Đổ LOGO HỆ SINH THÁI ĐỐI TÁC vào assets.json cho bộ trang v3 (3 trang: Trang bị&CN / Tài chính·Y tế·Dinh dưỡng / Truyền thông·Chuẩn QT·Cơ quan).

Nguồn logo: thư mục PNG của trang đối tác — `…/_Partner Web (partner.racejungle.com)/public/assets/partners/<stem>.png`.
Cách phân nhóm (3 trang) lấy đúng như trang đối tác: window.RJ.PLOGOS gồm 8 nhóm nhỏ,
gộp: trang A = nhóm[0], trang B = nhóm[1..3], trang C = nhóm[4..7].

Cách chạy:
  python3 partner_logos.py <đường_dẫn_assets_partners> <đường_dẫn_assets.json>
→ nhúng mỗi <stem>.png thành khoá "p_<stem>" (base64) vào assets.json,
  rồi IN 3 danh sách khoá để dán thẳng vào PARTNER_GROUPS trong build_<nhãn>.py.

Làm mới danh sách khi trang đối tác đổi: mở partner.racejungle.com bằng Chrome, chạy đoạn JavaScript:
  var G=window.RJ.PLOGOS.map(g=>g.items.map(it=>it[0]));
  JSON.stringify({A:G[0], B:[].concat(G[1],G[2],G[3]), C:[].concat(G[4],G[5],G[6],G[7])})
rồi thay 3 mảng dưới đây.
"""
import json, base64, os, sys

# Ảnh chụp PLOGOS ngày 04/07/2026 (gộp 8 nhóm -> 3 trang). Cập nhật theo hướng dẫn trên khi trang đối tác đổi.
# 11/09/2026: thêm "panda-books" vào nhóm 1 theo chỉ đạo Tổng giám đốc (Panda Books đã tài trợ mùa trước).
#   ⚠️ Danh sách này KHÔNG tự đồng bộ với trang partner.racejungle.com. Thêm logo mới vào kho ảnh
#   `public/assets/partners/` là CHƯA ĐỦ — phải thêm tên tệp (không đuôi) vào đúng nhóm dưới đây,
#   nếu không hồ sơ của các nhãn khác sẽ không hiện logo đó.
GROUPS = [
 ("Trang bị & Công nghệ", ["panda-books","coolmate","hoka","siv","antien","anta","asics","salomon","li-ning","columbia","brooks","active-fox","activ-store","bbetter","omg","synnex-fpt","coros","suunto","garmin","shokz","ims","goodfit","gotape","motive","umove","sportstats","truerace","bibpix","5bib"]),
 ("Tài chính · Y tế · Dinh dưỡng", ["mb-ageas","viettel","mobifone","vietcombank","bidv","vpbank","tpbank","agribank","mastercard","mic","menard","vinmec","acc","facial-bar","lab-hair","ch-alpha","huong-sen","salonpas","starbalm","thien-thao-linh","revive","4ps-pizza","4ps-market","ngoc-thanh-tam","lecka","love-spice","iba","prado-sport","homaz","cam-consumer","th-true-water","c2","play-nutrition","sokfarm","bia-thom","cau-dat-farm","estrella-damm"]),
 ("Truyền thông · Chuẩn quốc tế · Cơ quan", ["sunworld-sapa-legend","paos-sapa","anhfly","xanh-sm","hong-hao-tour","vexere","jungle-boss","sol","four-points","the-one","ttvh","mainichi","giao-thong","hachi8","valentin-orange","indosun","trang-linh","wowweekend","itra","asia-trail-master","utmb-index","operation-smile","blue-dragon","wild-act","free-the-bears","prov-geopark-ha-giang","prov-geopark-cao-bang","prov-cuc-phuong","prov-hoang-lien","prov-phong-nha","prov-cat-tien","prov-ha-giang","prov-ninh-binh","prov-quang-nam","prov-kon-tum","prov-ha-nam","prov-ha-noi","prov-hoi-an","prov-lang-son","prov-lam-dong","prov-dong-nai","prov-tam-chuc","prov-cuc-lam-nghiep","prov-rph-hanoi","prov-cultural-diplomacy"]),
]

def main():
    part = sys.argv[1] if len(sys.argv)>1 else "assets/partners"
    apath = sys.argv[2] if len(sys.argv)>2 else "assets.json"
    A = json.load(open(apath, encoding="utf-8")) if os.path.exists(apath) else {}
    # Cũng nhúng NHÃN HIỆU (t_<stem>) từ thư mục ../trademarks nếu có (trang 05 cần khoá t_<stem>).
    tmdir = os.path.join(os.path.dirname(part.rstrip("/")), "trademarks")
    if os.path.isdir(tmdir):
        nt=0
        for fn in os.listdir(tmdir):
            if fn.lower().endswith(".png"):
                A["t_"+fn[:-4]] = "data:image/png;base64,"+base64.b64encode(open(os.path.join(tmdir,fn),"rb").read()).decode(); nt+=1
        print(f"Đã nhúng {nt} logo nhãn hiệu (t_<stem>) từ {tmdir}")
    out_lines = []
    for label, stems in GROUPS:
        keys, miss = [], []
        for s in stems:
            fp = os.path.join(part, s + ".png")
            if os.path.exists(fp):
                A["p_"+s] = "data:image/png;base64," + base64.b64encode(open(fp,"rb").read()).decode()
                keys.append("p_"+s)
            else:
                miss.append(s)
        out_lines.append((label, keys, miss))
    json.dump(A, open(apath,"w",encoding="utf-8"), ensure_ascii=False)
    print("Đã nhúng logo vào", apath, "\n\nDán vào PARTNER_GROUPS:")
    print("PARTNER_GROUPS=[")
    for label, keys, miss in out_lines:
        print(f'  ({label!r}, {keys!r}),')
        if miss: print(f'  # thiếu PNG local (bỏ qua): {miss}')
    print("]")

if __name__ == "__main__":
    main()
