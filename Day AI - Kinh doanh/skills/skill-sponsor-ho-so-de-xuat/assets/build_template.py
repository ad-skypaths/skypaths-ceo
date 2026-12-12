# -*- coding: utf-8 -*-
"""
HỒ SƠ TÀI TRỢ RJ — KHUÔN MẪU BỘ DỰNG v3.1 (bộ trang cuộn dọc, cuộn dừng từng màn, kiểu Lecka).
Chép thành (20xx) <NHÃN>/_build/build_<nhãn>.py rồi sửa phần ====== CONFIG NHÃN ======.
Đọc assets.json (build_assets.py + partner_logos.py) — ảnh giải base64 + logo giải (lg_*),
logo đối tác (p_<stem>), nhãn hiệu (t_<stem>), logo RJ, logo nhãn.
Chạy: python3 build_<nhãn>.py  (Python 3.10+).

THỨ TỰ TRANG (Tổng giám đốc đã duyệt — v3.1):
 A. 01 Trang đầu (ảnh thiên nhiên hùng vĩ)
 B. 02 Hệ sinh thái (12 ô số liệu) · 03 Sân khấu thiên nhiên (4 ảnh chủ đề) ·
    04 Lịch sử tổ chức (GIỐNG trang đối tác) · 05 Nhãn hiệu & SHTT (GIỐNG trang đối tác) ·
    06-07-08 Đối tác ×3 (GIỐNG trang đối tác) · 09 An tâm & Quy trình (GIỐNG trang đối tác) ·
    10 Đề xuất tài trợ mùa giải
 C. 11 Giới thiệu nhãn (công thức) · 12 Vì sao hợp tác (cộng hưởng) · 13 Danh vị · 14 Give-Get
 D. 15+ Các hoạt động (mỗi quyền lợi 1 trang, ảnh Kho Ảnh)
 E. Tuyên ngôn + nút kêu gọi · Liên hệ (4 đầu mối)

THIẾT KẾ: nền tối, chữ sáng. Màu nhấn = màu logo nhãn (phóng ra dải màu chuyển/nhấn). Chấm màu RJ (cam) RẤT ÍT.
Ô logo: nền sáng mờ, có viền + đổ bóng để logo tối/sáng đều rõ.
"""
import json
A = json.load(open("assets.json", encoding="utf-8"))

# ===================== CONFIG NHÃN (SỬA CHO TỪNG NHÃN) =====================
BRAND   = "GARMIN"
DANHVI  = "Official GPS & Device Partner"
TAGLINE = "Beat yesterday."
SUBTAG  = "Đối tác Thiết bị & Đồng hồ GPS chính thức của chuỗi giải Race Jungle 2026–2027."
BRAND_LOGO = A.get("brand_logo","")
ACCENT     = "#009CDE"        # màu thương hiệu (từ logo nhãn)
ACCENT_RGB = "0,156,222"      # RGB của ACCENT (cho nền mờ)
HERO_IMG   = "hero"           # ảnh trang đầu (thiên nhiên hùng vĩ) — phải là khoá CÓ THẬT trong assets.json
HERO_LOGO_DARK = False        # True nếu NỀN ẢNH ĐẦU TRANG SÁNG → dùng logo RJ bản MÀU (rj_logo_dark); False → bản trắng. (xem references/image-rules.md)
OUT = "/tmp/out.html"
# Banner tien mua giai o trang 10 (de rong thi an han banner).
CAMP_LINE = "Fansipan Sky Paths Training Camp \u2014 08/8/2026 "
CAMP_SUB  = "\u00b7 Sa Pa \u00b7 150 ng\u01b0\u1eddi"
# Ten nhan mau can do xem con sot trong ban dung khong.
BRAND_SAMPLE_WORDS = ["GARMIN","Garmin","Beat yesterday","Forerunner","Fenix","Instinct","Enduro","#009CDE","FUJILUX"]
TITLE_RACE_KEY = None          # nhãn gắn tên cho giải nào (uthg|utcb|cpjp|fsp) hoặc None

# 03 · Sân khấu thiên nhiên — 4 ảnh chủ đề (asset_key, chú thích)
# ⚠️ BỐN ĐỊA ĐIỂM KHÁC NHAU, mỗi giải một toàn cảnh (xem references/image-rules.md).
# ⚠️ TUYỆT ĐỐI KHÔNG dùng khoá "river" — ảnh này đã bị cấm dùng vĩnh viễn.
LANDSCAPES = [("q_bangioc","Cao Bằng — toàn cảnh thác Bản Giốc"),
              ("q_cp_tree","Cúc Phương — rừng nguyên sinh và cây chò ngàn năm"),
              ("q_hg_nhoque","Hà Giang — sông Nho Quế dưới hẻm Tu Sản"),
              ("q_fsp_summit","Fansipan — nóc nhà Đông Dương trên biển mây")]

# 11 · Giới thiệu nhãn (CÔNG THỨC): sản phẩm (product) -> đánh giá RJ -> điểm phù hợp -> vì sao vận động viên/khán giả quan tâm -> kết luận
BRAND_INTRO = {
 "product":"Garmin — thương hiệu GPS & thiết bị đeo thể thao đa môn toàn cầu: đồng hồ GPS multisport (Forerunner, Fenix, Instinct, Enduro), bản đồ địa hình, đo nhịp tim/oxy máu, theo dõi phục hồi, pin siêu bền.",
 "assess":"Chuyên gia RJ đánh giá: đây là nhóm thiết bị mà VĐV trail xem là 'bạn đồng hành bắt buộc' trên mọi cung đường — độ tin cậy và thời lượng pin phù hợp đặc thù ultra-trail nhiều giờ, sóng yếu.",
 "fit":"Sự phù hợp nằm ở: (1) định vị GPS giữa rừng núi không sóng; (2) đo tải luyện tập & phục hồi cho runner nghiêm túc; (3) bản đồ địa hình đúng bối cảnh trail RJ.",
 "why":"Runner & khán giả quan tâm vì thiết bị gắn trực tiếp với thành tích, sự an toàn và câu chuyện chinh phục — nội dung dễ lan toả, dễ tin.",
 "concl":"Kết luận: có rất nhiều điểm giao thoa tự nhiên giữa Garmin và hệ sinh thái trail RJ — nền tảng vững để cùng tạo trải nghiệm & truyền thông mạnh.",
}

# 12 · Vì sao hợp tác (CỘNG HƯỞNG — điểm mạnh chung cộng hưởng; CHƯA nói ai làm gì)
SYNERGY_LEAD = ("Khi một thương hiệu thiết bị được tin dùng gặp một hệ sinh thái trail uy tín, "
  "tổng thể lớn hơn phép cộng: bối cảnh thiên nhiên hùng vĩ + cộng đồng runner nghiêm túc + "
  "thiết bị gắn với thành tích tạo nên một sân khấu truyền thông vừa cảm xúc vừa đáng tin.")
SYNERGY_PILLARS = [
 ("Bối cảnh WOW","Cảnh quan biểu tượng + khoảnh khắc chinh phục = chất liệu hình ảnh khó quên."),
 ("Niềm tin cộng hưởng","Uy tín 12 năm của RJ + độ tin cậy sản phẩm = thông điệp thuyết phục gấp đôi."),
 ("Bệ phóng chiến dịch","Một câu chuyện chung, lan toả đa kênh — nền cho chiến dịch truyền thông mạnh, dài hơi."),
]

# 13 · Danh vị đề xuất — hiển thị lớn (dòng phụ mô tả ngắn)
DANHVI_SUB = "Đối tác Thiết bị & Đồng hồ GPS chính thức của chuỗi giải 2026–2027."

# 14 · Give-Get (tóm tắt gói): includes(list), rjbring, duration
GIVEGET = {
 "includes":["Booth trải nghiệm/bán hàng vị trí đẹp (cả 4 giải)","Giải thưởng thiết bị Garmin cho Top finisher",
             "Logo POSM mức in-kind","KOL/runner review thiết bị","Album ảnh + clip co-branded",
             "Voucher/mã ưu đãi dẫn về kênh bán","Email/Zalo chạm data VĐV"],
 "rjbring":"RJ mang lại điểm chạm trực tiếp với hàng nghìn runner nghiêm túc, tư liệu truyền thông chất lượng và uy tín 12 năm — mọi quyền lợi đi kèm chỉ số nghiệm thu.",
 "duration":"Kéo dài trọn mùa giải 2026–2027 (Training Camp + 4 giải).",
}

OFFER_TITLE = "Đề xuất đồng hành · in-kind · 2026–2027"
OFFER_COLS = [
 ("Garmin đồng hành (in-kind)","① Booth ưu đãi 12tr/giải · ② Thiết bị Garmin cho Top finisher (cả 4 giải)."),
 ("Race Jungle trao lại","Danh vị Official GPS & Device Partner + booth + POSM + KOL + album/clip + voucher + email/Zalo."),
]
OFFER_NOTE = "* Danh vị in-kind, không độc quyền category."

# 15+ · Các hoạt động (số, dòng chữ nhỏ trên tiêu đề, tiêu đề tiếng Việt, en_sub, đoạn mở, RJ vận hành, Nhãn nhận, ảnh_key|yt:id, rev?, invest?)
BENEFITS = [
 ("01 · TRẢI NGHIỆM","Hoạt động · Booth",'Booth trải nghiệm & <span class="g">bán hàng</span>',"Experience & retail booth",
  "Garmin mua thêm 01 booth mỗi giải (ưu đãi 12tr) — runner đeo thử, đo nhịp tim, xem bản đồ & mua tại chỗ.",
  "Bố trí booth vị trí đẹp, hỗ trợ điện/bàn/mái che, điều phối luồng khách.","Điểm chạm trực tiếp cả 4 giải, chốt đơn tại chỗ.","booth",False,"Ưu đãi 12tr/booth/giải"),
 ("02 · TƯ LIỆU","Hoạt động · Album ảnh + clip",'Album ảnh <span class="g">+ clip thương hiệu</span>',"Photo album + branded clip",
  "Bộ ảnh hậu kỳ + clip co-branded riêng. Clip mẫu RJ đã làm cho nhà tài trợ tại Cát Tiên 2026:",
  "Quay/chụp tại giải, hậu kỳ & bàn giao ảnh + clip gắn nhận diện.","Tư liệu tái sử dụng mọi kênh trong 12 tháng.","yt:MVwvakoghkk",True,None),
]
# 4 đầu mối liên hệ (vai trò, tên, email, số điện thoại hiển thị, số quốc tế cho đường dẫn)
def _sky_sec():
    """Đọc tệp khoá sky_sec.json trong thư mục Sky's SEC (đổi chỗ bằng biến môi trường SKY_SEC_DIR)."""
    import os, json, sys
    p = os.path.join(os.path.expanduser(os.environ.get("SKY_SEC_DIR", "~/Documents/Sky Paths/[DẠY AI]/Sky's SEC")), "sky_sec.json")
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        print("CẢNH BÁO: không đọc được " + p + " - các giá trị lấy từ Sky's SEC sẽ để trống", file=sys.stderr)
        return {}
def _sdt(k):
    d = __import__("re").sub(r"\D", "", _sky_sec().get(k, "") or "")
    if d.startswith("84"): d = "0" + d[2:]
    if len(d) < 10: return ("", "")
    return ("+84 " + d[1:3] + " " + d[3:6] + " " + d[6:], "84" + d[1:])
CONTACTS = [
 ("CEO","Mr Đặng Đức","ceo@racejungle.com",*_sdt("SDT_TGD")),
 ("CMO","Ms Đông Anh","info@racejungle.com",*_sdt("SDT_CMO")),
]

# ===================== DỮ LIỆU CHUẨN RJ (GIỐNG trang đối tác — dùng chung mọi nhãn) =====================
# --- Tương thích ngược (v6.4): bộ dựng của nhãn cũ ghép lại có thể CHƯA khai các biến mới.
#     Khai ở CONFIG NHÃN thì giá trị đó được giữ; không khai thì dùng mặc định dưới đây.
CAMP_LINE = globals().get("CAMP_LINE", "Fansipan Sky Paths Training Camp — 08/8/2026 ")
CAMP_SUB  = globals().get("CAMP_SUB",  "· Sa Pa · 150 người")
BRAND_SAMPLE_WORDS = globals().get("BRAND_SAMPLE_WORDS",
    ["GARMIN","Garmin","Beat yesterday","Forerunner","Fenix","Instinct","Enduro","#009CDE","FUJILUX"])
OFFER_TITLE = globals().get("OFFER_TITLE", "")
OFFER_COLS  = globals().get("OFFER_COLS", [])
OFFER_NOTE  = globals().get("OFFER_NOTE", "")
TITLE_RACE_KEY = globals().get("TITLE_RACE_KEY", None)
HERO_LOGO_DARK = globals().get("HERO_LOGO_DARK", False)

# ĐIỂM NEO ẢNH (v6.4.1) — quyết định phần nào của ảnh được GIỮ LẠI khi khung cắt bớt.
# Trên điện thoại khung ảnh hẹp và cao hơn ảnh gốc rất nhiều, nên ảnh bị cắt hai bên.
# Mặc định "50% 50%" = cắt đều hai bên; nhân vật lệch trái/phải sẽ bị cắt mất.
# Cách dùng: đọc số bằng scripts/mobile_check.py (KHÔNG canh bằng mắt), rồi khai ở CONFIG NHÃN:
#   FOCUS = {"runner": "30% 50%",     # nhân vật lệch TRÁI  -> kéo khung về trái
#            "award":  "50% 35%",     # chủ thể ở NỬA TRÊN  -> kéo khung lên
#            "hero":   "62% 45%"}
FOCUS = globals().get("FOCUS", {})
def _focus(key):
    return FOCUS.get(key, "50% 50%")

# TỈ LỆ ẢNH GỐC (v6.4.1) — đọc thẳng từ dữ liệu ảnh, không cần thư viện ngoài.
# Dùng để trên ĐIỆN THOẠI khung ảnh bám theo tỉ lệ ẢNH THẬT thay vì ép một tỉ lệ cố định.
# Lỗi cũ: ảnh DỌC (ví dụ tấm biển đứng chỉ đường) bị nhét vào khung NGANG -> cắt cụt cả đầu lẫn chân
# chủ thể; ảnh NGANG bị nhét vào khung DỌC -> cắt mất người ở hai bên.
import base64 as _b64, struct as _struct
_AR_MIN, _AR_MAX = 0.62, 1.90     # chặn hai đầu để khung không quá cao hoặc quá dẹt
_ar_cache = {}

def _kich_thuoc(uri):
    """(rộng, cao) của ảnh trong chuỗi data URI. Đọc trực tiếp phần đầu tệp PNG/JPEG."""
    try:
        raw = _b64.b64decode(uri.split(",", 1)[1][:6000] + "==")
    except Exception:
        return None
    if raw[:8] == b"\x89PNG\r\n\x1a\n" and raw[12:16] == b"IHDR":
        return _struct.unpack(">II", raw[16:24])
    if raw[:2] == b"\xff\xd8":                      # JPEG: tìm khối SOF
        i = 2
        while i + 9 < len(raw):
            if raw[i] != 0xFF: i += 1; continue
            m = raw[i+1]
            if m in (0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF):
                h, w = _struct.unpack(">HH", raw[i+5:i+9]); return (w, h)
            if m in (0xD8,0xD9) or 0xD0 <= m <= 0xD7: i += 2; continue
            i += 2 + _struct.unpack(">H", raw[i+2:i+4])[0]
    return None

def _ar(key, mac_dinh=1.60):
    """Tỉ lệ khung dùng trên điện thoại cho ảnh này (đã chặn hai đầu)."""
    if key in _ar_cache: return _ar_cache[key]
    kt = _kich_thuoc(A.get(key, "")) if A.get(key) else None
    r = mac_dinh if not kt or not kt[1] else kt[0] / kt[1]
    r = max(_AR_MIN, min(_AR_MAX, r))
    _ar_cache[key] = round(r, 3)
    return _ar_cache[key]
# 02 · 12 ô số liệu. (số, nhãn, big?) — big = ô nhấn to (True/False).
STATS = [("12+","Năm tổ chức",True),("35.000+","VĐV trong hệ thống (CRM)",True),("7.000+","VĐV mỗi năm",False),
 ("2M+","Lượt tiếp cận / mùa",True),("2.500+","VĐV mỗi giải",False),("4+","Giải mỗi năm",False),
 ("200+","CLB liên kết",False),("37+","Quốc tịch VĐV",False),("30+","Nhà tài trợ",False),
 ("10+","Đối tác quốc tế",False),("15+","Tỉnh thành đồng tổ chức",False),("50+","Giải đã tổ chức",True)]
# 04 · Lịch sử tổ chức (danh sách giải như trang đối tác): (tên, cự ly, số lần, lượt vận động viên, quốc tịch, logo_key, màu nhấn)
# logo_key = logo chữ của nhãn hiệu (t_<stem>) khớp thương hiệu giải.
PORTFOLIO = [("Ultra Trail Hà Giang","ULTRA 100 · TRAIL 70/42/25","8","9.336","37","t_tm-ultra-trail","#FF4C00"),("Cúc Phương Jungle Paths","ULTRA 100 · JUNGLE 75/42/25","5","8.785","28","t_tm-jungle-paths","#1D5D5C"),
 ("Ultra Trail Cao Bằng","ULTRA 160/100 · TRAIL 70/42/25","4","6.187","30","t_tm-utcb","#3A9344"),("Fansipan Sky Paths","SKY 42/25 · MOUNT 15 · FUN 7","1","242","10","t_tm-sky-paths","#E0A82E"),
 ("Cát Tiên Jungle Paths","JUNGLE 70/42/25/10","4","4.824","32","t_tm-jungle-paths","#2E8B57"),("Quảng Bình Discovery Marathon","42/21/10/5","4","4.592","36","t_tm-discovery-marathon","#1E88E5"),
 ("Hà Nội Ultra Trail","ULTRA 70/42/25/10","3","2.132","30","t_tm-hanoi-ut","#C62828"),("Mẫu Sơn Mount Paths","MOUNT 42/25/15/10","3","1.921","11","t_tm-mount-paths","#6D4C41"),
 ("Hội An Discovery Marathon","42/21/10/5","3","2.720","36","t_tm-discovery-marathon","#00897B"),("Hạ Long Discovery Marathon","42/21/10/5","2","1.189","16","t_tm-discovery-marathon","#0277BD"),
 ("Cầu Đất Farm Ultra Trail","ULTRA 70/42/21/10","1","209","9","t_tm-ultra-trail","#7CB342"),("Giải doanh nghiệp & đối tác","Marathon · Fun Run · Kids Run","18","7.166","27","t_tm-race-jungle","#F26522")]
# 05 · Nhãn hiệu (phần tên tệp ảnh t_<stem>, tên, số bằng, mã WIPO — đường dẫn tra cứu Cục Sở hữu trí tuệ Việt Nam)
TM_WIPO = "https://wipopublish.ipvietnam.gov.vn/wopublish-search/public/detail/trademarks?id="
TRADEMARKS = [("tm-race-jungle","Race Jungle","4-0372453-000","VN4201827746"),("tm-ultra-trail","Ultra Trail","4-0499661-000","VN4201906580"),("tm-ultra-trail-ngang","Ultra Trail","4-0614336-000","VN4202514187"),
 ("tm-jungle-paths","Jungle Paths","4-0409092-000","VN4201944130"),("tm-mount-paths","Mount Paths","4-0515734-000","VN4202248497"),("tm-sky-paths","Sky Paths","4-0564190-000","VN4202418564"),
 ("tm-utcb","Ultra Trail Cao Bằng","4-0515733-000","VN4202229914"),("tm-hanoi-ut","Hà Nội Ultra Trail","4-0383280-000","VN4201839547"),("tm-discovery-marathon","Discovery Marathon","4-0537930-000","VN4201906579"),
 ("tm-fastest-x","Fastest X","4-0411470-000","VN4201944131"),("tm-runbrief","RunBrief","4-0471307-000","VN4202129948"),("tm-run2country","Run 2 Country","4-0497347-000","VN4202234743"),("tm-early-bird","Early Bird Club","4-0600758-000","VN4202431105")]
# 06-08 · Đối tác 3 trang (nhãn nhóm, [khoá ảnh p_<stem>]) — điền bằng scripts/partner_logos.py
PARTNER_GROUPS = [("Trang bị & Công nghệ",[]),("Tài chính · Y tế · Dinh dưỡng",[]),("Truyền thông · Chuẩn quốc tế · Cơ quan",[])]
# 09 · An tâm & Quy trình (như trang đối tác)
CALM = [("12 năm tổ chức","Hoạt động từ 2014, đồng tổ chức cùng 15+ tỉnh thành — uy tín đã kiểm chứng."),
 ("Con số rõ ràng","Mỗi quyền lợi đi kèm số liệu: tiếp cận, tương tác, số bài báo, lượt dùng thử."),
 ("Nghiệm thu đầy đủ","Báo cáo nhanh trong 48 giờ + bộ nghiệm thu (album, clip, bài báo) sau giải."),
 ("Được tin tưởng","30 nhà tài trợ thường xuyên · 10 đối tác quốc tế · báo chí & truyền hình."),
 ("Cam kết tối thiểu","Số liệu đưa ra là mức tối thiểu — thực tế thường vượt 20–40%."),
 ("Linh hoạt","Tuỳ chỉnh quyền lợi theo mục tiêu & ngành hàng của từng thương hiệu.")]
PROC = ["Tiếp cận & tư vấn gói phù hợp (trước giải 3 tháng).","Thống nhất quyền lợi & ký hợp đồng.",
 "Chuẩn bị trước giải: sản xuất nhận diện, truyền thông.","Trong giải — triển khai & báo cáo nhanh trong 48 giờ.",
 "Nghiệm thu: album, clip, bài báo trong 2 tuần.","Tổng kết & tái ký mùa sau."]
# Chữ phần đầu trang (như trang đối tác) — em = tô màu nhấn
RJT = {"profileH":'Hệ sinh thái trail <em>hàng đầu Việt Nam</em>',
 "profileLead":"Chuỗi giải trải dài Bắc – Trung – Nam, tập trung vào rừng già, núi cao và vùng biên giới.",
 "landH":'Băng qua thiên nhiên <em>hùng vĩ và đặc sắc</em>',
 "landSub":"Mỗi giải tổ chức trên một cảnh quan biểu tượng nhất Việt Nam — karst, rừng già, thác nước, sống núi.",
 "seasonTag":"Năng lực tổ chức","seasonH":'50+ giải từng tổ chức · <em>hơn 48.000 lượt tham gia</em>',
 "seasonSub":"Toàn bộ giải Race Jungle đã tổ chức trên khắp Việt Nam — nổi bật là 4 giải mùa 2026–2027.",
 "tmTag":"Nhãn hiệu được bảo hộ","tmH":'Thương hiệu <em>đã được bảo hộ</em>',
 "tmCap":"Công ty Cổ phần Đường Đua Mới (Race Jungle) sở hữu các nhãn hiệu đã được cấp Giấy chứng nhận bảo hộ tại Cục Sở hữu trí tuệ Việt Nam.",
 "calmTag":"Hợp tác an tâm","calmH":'Chuyên nghiệp, <em>đo được, nghiệm thu đầy đủ</em>',
 "procTag":"Quy trình hợp tác","procH":'6 bước — <em>đơn giản & minh bạch</em>',
 "ptTag":"Nhà tài trợ & Đối tác","ptH":'Được tin tưởng bởi <em>những thương hiệu hàng đầu</em>',
 "ptSub":"Các thương hiệu, cơ quan và đối tác đã đồng hành cùng Race Jungle.",
 "closeH":'Sẵn sàng đồng hành?',"closeSub":"Một email là đủ để bắt đầu.",
 "contactTag":"Cảm ơn & Liên hệ","contactH":'Cùng nhau, <em>mỗi ngọn núi là một cột mốc</em>',
 "contactSub":"Hãy để Race Jungle tư vấn gói phù hợp nhất với mục tiêu của bạn — báo giá chi tiết gửi riêng."}

# Lịch giải mùa 2026-27 (key,badge,logo_key,accent,loc,date,desc,dist,itra,utmb,head)
RACES = [
 ("utcb","Tháng 11 · 2026","lg_utcb","#2E8B57","Bản Giốc, Cao Bằng","27–29/11/2026","Về đích giữa thác Bản Giốc — biên cương mùa lá đỏ.","ULTRA 160/100 · TRAIL 70/42/25 · FUN 10","ITRA 5","UTMB 100M","2.000"),
 ("cpjp","Tháng 12 · 2026","lg_cpjp","#1F6F5C","VQG Cúc Phương, Ninh Bình","25–27/12/2026","Băng rừng nguyên sinh lâu đời nhất Việt Nam.","ULTRA 100 · JUNGLE 75/42/25 · FUN 10","ITRA 4","UTMB 100K","2.500"),
 ("uthg","Tháng 3 · 2027","lg_uthg","#E5662B","Mèo Vạc, Tuyên Quang","12–14/3/2027","Cao nguyên đá Đồng Văn, sông Nho Quế & Mã Pí Lèng.","ULTRA 125 · TRAIL 75/55/42/25 · 6MIX","ITRA 4","UTMB 100K","2.000"),
 ("fsp","Tháng 4 · 2027 · Chung kết","lg_fsp","#E0A82E","Sa Pa, Lào Cai","17–18/4/2027","Chinh phục đỉnh Fansipan 3.143m trên biển mây.","SKY3143 · 42K leo đỉnh","ITRA 2","UTMB 50K","500")]

# Cho phép CONFIG NHÃN ghi đè danh sách giải và tiêu đề màn 10.
# LỖI ĐÃ MẮC 11/09/2026: hồ sơ Panda Books chỉ có HAI giải, nhưng mỗi lần ghép lại bộ dựng từ
# khuôn mẫu thì RACES quay về BỐN giải và tiêu đề về "Một mùa giải · 4 đỉnh núi" -> bản gửi khách
# chào nhầm 4 giải. Khai ở CONFIG NHÃN thì giữ được qua mọi lần ghép:
#   RACES_OVERRIDE = [ ... ]  ·  SEASON_EYEBROW  ·  SEASON_TITLE  ·  SEASON_SUB
#   CAMP_LINE = ""  -> ẩn banner Training Camp khi thương vụ không gồm trại tập huấn.
RACES = globals().get("RACES_OVERRIDE", RACES)
SEASON_EYEBROW = globals().get("SEASON_EYEBROW", "Đề xuất tài trợ · mùa giải 2026–2027")
SEASON_TITLE   = globals().get("SEASON_TITLE",   'Một mùa giải · <span class="g">4 đỉnh núi</span>')
SEASON_SUB     = globals().get("SEASON_SUB",     "01 Training Camp + 04 giải chính thức")

# ===================== TÔNG GIAO DIỆN / CSS =====================
BG,PANEL,SOFT,INK,MUTED,LINE = "#0E1216","#161b21","#131a21","#EEF3F7","#8c98a4","rgba(255,255,255,.10)"
RJ_ORANGE = "#F26522"   # màu RJ — dùng RẤT ÍT
# Logo RJ theo độ sáng nền ảnh đầu trang: nền sáng -> bản màu; nền tối -> bản trắng (image-rules.md)
RJ_LOGO = (A.get("rj_logo_dark") or A.get("rj_logo","")) if HERO_LOGO_DARK else (A.get("rj_logo") or A.get("rj_logo_dark",""))

CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
:root{{--bg:{BG};--panel:{PANEL};--soft:{SOFT};--g:{ACCENT};--gr:{ACCENT_RGB};--rj:{RJ_ORANGE};--ink:{INK};--muted:{MUTED};--line:{LINE}}}
html{{scroll-behavior:smooth}}
body{{background:var(--bg);color:var(--ink);font-family:'Be Vietnam Pro',sans-serif;line-height:1.6;-webkit-font-smoothing:antialiased}}
em{{color:var(--g);font-style:normal}}
.snap{{height:100vh;overflow-y:scroll;scroll-snap-type:y mandatory}}
section{{min-height:100vh;scroll-snap-align:start;position:relative;display:flex;align-items:center;padding:64px 7vw;overflow:hidden}}
.fullwrap{{width:100%;max-width:1180px;margin:0 auto}}
.eyebrow{{font-size:12px;letter-spacing:3px;text-transform:uppercase;color:var(--g);font-weight:700;margin-bottom:14px}}
.eyebrow::before{{content:"";display:inline-block;width:16px;height:2px;background:var(--rj);vertical-align:middle;margin-right:9px;transform:translateY(-3px)}}
h1,h2{{font-family:'Anton',sans-serif;font-weight:400;line-height:1.18;letter-spacing:.5px;text-transform:uppercase}}
.g{{color:var(--g)}}
.sectitle{{font-size:clamp(26px,3.6vw,46px);margin-bottom:8px;overflow-wrap:anywhere}}
.ensub{{font-size:13px;letter-spacing:2px;text-transform:uppercase;color:var(--muted);margin-bottom:18px}}
.lead{{font-size:16.5px;color:var(--ink);opacity:.92;margin-bottom:16px;max-width:940px}}
.dots{{position:fixed;right:16px;top:50%;transform:translateY(-50%);z-index:50;display:flex;flex-direction:column;gap:8px}}
.dots a{{width:8px;height:8px;border-radius:50%;background:rgba(150,160,170,.3);transition:.25s}}
.dots a.on{{background:var(--g);transform:scale(1.35)}}
.row{{display:flex;gap:5vw;align-items:center;width:100%}}.col-t{{flex:1 1 52%}}.col-v{{flex:1 1 48%;display:flex;justify-content:center}}
.rev .row{{flex-direction:row-reverse}}
/* hero */
.toplogos{{position:absolute;top:40px;left:0;right:0;padding:0 7vw;z-index:4}}
.toplogos .fullwrap{{display:flex;align-items:center;gap:18px}}
.toplogos img{{height:44px;width:auto;filter:drop-shadow(0 1px 5px rgba(0,0,0,.55))}}.toplogos .x{{color:var(--rj);font-size:22px;font-weight:700}}
.hero{{align-items:flex-end}}.hero .bg{{position:absolute;inset:0;background-size:cover;background-position:center;z-index:0}}
.hero .ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,10,13,.50),rgba(8,10,13,.24) 30%,rgba(8,10,13,.74) 62%,rgba(var(--gr),.30)),radial-gradient(120% 80% at 80% 20%,rgba(var(--gr),.20),transparent);z-index:1}}
.hero .inner{{position:relative;z-index:2;width:100%;max-width:1180px;margin:0 auto}}
.hero .pair{{font-size:14px;letter-spacing:4px;text-transform:uppercase;color:#fff;font-weight:700;margin-bottom:12px}}
.hero h1{{font-size:clamp(40px,7vw,94px);color:#fff;overflow-wrap:anywhere}}.hero h1 .g{{color:var(--g)}}
.hero .tag{{font-size:clamp(15px,2vw,20px);color:#e7edf2;margin-top:18px;max-width:660px}}.hero .tag b{{color:var(--g)}}
/* photo */
.ytfallback{{display:none;width:100%;height:100%;object-fit:cover;border-radius:16px}}
.photo{{width:100%;height:auto;aspect-ratio:var(--ar,1.6);max-height:62vh;border-radius:16px;background-size:cover;background-position:center;box-shadow:0 24px 46px rgba(0,0,0,.45);border:1px solid var(--line)}}
.photoimg{{padding:0;overflow:hidden}}.photoimg img{{width:100%;height:100%;object-fit:cover;border-radius:16px;display:block}}
/* badges */
.badges{{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0 20px}}
.badge-pill{{font-size:11px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--g);border:1px solid var(--line);background:var(--soft);border-radius:30px;padding:7px 16px}}
/* 02 stats matrix */
.statgrid{{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}}
.stat{{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:16px 16px}}
.stat.big{{grid-column:span 2;background:linear-gradient(150deg,rgba(var(--gr),.16),var(--soft));border-color:rgba(var(--gr),.42)}}
.stat b{{font-family:'Anton',sans-serif;font-size:26px;color:var(--g);display:block;line-height:1}}
.stat.big b{{font-size:40px}}.stat.hot b{{color:var(--rj)}}
.stat span{{font-size:12px;color:var(--muted);display:block;margin-top:6px}}
/* 03 landscape strip */
.strip{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;width:100%;margin-top:12px}}
.strip .ph{{height:auto;min-height:0;aspect-ratio:3/2;border-radius:14px;background-size:cover;background-position:center;border:1px solid var(--line);position:relative;overflow:hidden}}
.strip .ph::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,rgba(8,10,13,.82))}}
.strip .ph span{{position:absolute;left:12px;right:12px;bottom:12px;color:#fff;font-size:12.5px;font-weight:600;z-index:2;line-height:1.35}}
/* 04 portfolio */
.pfgrid{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}}
.pf{{background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:13px 15px;border-left:3px solid var(--ac,var(--g))}}
.pf .lg{{background:#fff;border-radius:7px;height:32px;display:inline-flex;align-items:center;justify-content:center;padding:4px 9px;margin-bottom:9px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)}}
.pf .lg img{{max-height:22px;max-width:130px;width:auto;object-fit:contain;display:block}}
.pf .nm{{font-weight:700;font-size:14.5px}}.pf .ds{{font-size:11px;color:var(--muted);margin:3px 0 8px;letter-spacing:.4px}}
.pf .mt{{display:flex;gap:14px}}.pf .mt div{{font-size:11px;color:var(--muted)}}.pf .mt b{{font-family:'Anton',sans-serif;font-size:17px;color:var(--g);display:block;line-height:1}}
/* 05 trademarks */
.tmgrid{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:12px}}
.tmcard{{background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:12px;text-align:center}}
.tmcard .tile{{background:#fff;border-radius:8px;height:66px;display:flex;align-items:center;justify-content:center;padding:9px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)}}
.tmcard .tile img{{max-width:100%;max-height:100%;object-fit:contain}}
.tmcard .nm{{font-weight:700;font-size:12.5px;margin-top:8px}}.tmcard .no{{font-size:10.5px;color:var(--muted);margin-top:2px;letter-spacing:.3px;display:block;text-decoration:none}}
.tmcard a.no:hover{{color:var(--g);text-decoration:underline}}
/* 06-08 partner logos */
.logogrid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(124px,1fr));gap:11px;margin-top:10px;justify-content:center}}
.logocell{{background:#fff;border-radius:10px;height:66px;display:flex;align-items:center;justify-content:center;padding:10px;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(0,0,0,.07),0 3px 10px rgba(0,0,0,.22)}}
.logocell img{{display:block;width:auto;height:auto;max-width:100%;max-height:46px;object-fit:contain}}
/* 09 calm/proc */
.calmgrid{{display:grid;grid-template-columns:repeat(3,1fr);gap:13px;margin-top:12px}}
.calmcard{{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:16px 18px}}
.calmcard .t{{font-weight:700;color:var(--g);margin-bottom:6px;font-size:15px}}.calmcard .d{{font-size:13px;opacity:.9}}
.proc{{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}}
.procstep{{flex:1 1 0;min-width:150px;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:13px 14px;border-top:3px solid var(--g)}}
.procstep .n{{font-family:'Anton',sans-serif;color:var(--g);font-size:19px}}.procstep .d{{font-size:12.5px;opacity:.9;margin-top:4px}}
.grouplbl{{font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--g);margin:16px 0 6px}}
/* season */
.camp{{display:flex;align-items:center;gap:16px;background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:13px 20px;margin:16px 0}}
.camp .pre{{font-size:11px;font-weight:700;letter-spacing:1.5px;color:var(--bg);background:var(--g);padding:5px 12px;border-radius:20px;white-space:nowrap}}
.camp .clogo{{background:#fff;border-radius:8px;padding:6px 11px;height:40px;display:flex;align-items:center}}.camp .clogo img{{max-height:100%;max-width:150px}}
.camp .ct{{font-size:15px;font-weight:600}}.camp .ct span{{color:var(--muted);font-weight:400;font-size:13px}}
.racegrid{{display:grid;grid-template-columns:repeat(4,1fr);gap:13px}}
.racegrid.r3{{grid-template-columns:repeat(3,1fr)}}
.racegrid.r2{{grid-template-columns:repeat(2,1fr);max-width:880px;margin:0 auto}}
.racegrid.r1{{grid-template-columns:minmax(0,460px);justify-content:center}}
.rcard{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:15px 14px;border-top:3px solid var(--ac)}}
.rcard.title{{box-shadow:0 0 0 2px var(--g) inset}}
.rcard .badge2{{display:inline-block;font-size:9.5px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:var(--bg);background:var(--ac);padding:3px 10px;border-radius:20px;margin-bottom:9px}}
.rcard .rlogo{{background:#fff;border-radius:8px;padding:5px 9px;height:34px;display:inline-flex;align-items:center;margin-bottom:8px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.07)}}.rcard .rlogo img{{height:100%;width:auto}}
.rcard .loc{{font-weight:700;font-size:14px}}.rcard .date{{font-size:12px;color:var(--g);font-weight:600;margin:2px 0 6px}}
.rcard .desc{{font-size:12px;color:var(--muted);margin-bottom:8px}}.rcard .dist{{font-size:11px;letter-spacing:.3px}}
.rcard .score{{display:flex;gap:6px;margin:8px 0}}.rcard .sc{{font-size:10px;font-weight:700;color:var(--g);border:1px solid var(--line);border-radius:20px;padding:3px 8px}}
.rcard .head{{font-family:'Anton',sans-serif;font-size:20px;color:var(--ink)}}.rcard .head span{{font-size:11px;color:var(--muted);font-family:'Be Vietnam Pro'}}
.offerbox{{margin-top:18px;background:var(--soft);border:1px solid rgba(var(--gr),.4);border-radius:16px;padding:20px 22px;display:grid;gap:14px}}
.offerbox.two{{grid-template-columns:1fr 1fr}}
.offerbox h3{{font-size:14px;color:var(--g);margin-bottom:6px}}.offerbox p{{font-size:13.5px;opacity:.92}}
.offerbox .note{{font-size:12px;color:var(--muted);grid-column:1/-1}}
/* brand intro formula */
.flow{{display:flex;flex-direction:column;gap:12px;margin-top:16px}}
.flowstep{{display:flex;gap:16px;align-items:flex-start;background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:16px 18px 16px 20px;position:relative;overflow:hidden}}
.flowstep::before{{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--g)}}
.flowstep .num{{font-family:'Anton',sans-serif;font-size:20px;color:var(--g);background:rgba(var(--gr),.14);border:1px solid rgba(var(--gr),.32);width:42px;height:42px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 42px}}
.flowstep .k{{font-family:'Anton',sans-serif;color:var(--ink);font-size:13px;letter-spacing:1px;text-transform:uppercase;margin-bottom:4px}}
.flowstep .v{{font-size:14px;opacity:.92}}
.flowstep.concl{{border-color:rgba(var(--gr),.5);background:linear-gradient(120deg,rgba(var(--gr),.18),var(--soft))}}
.flowstep.concl .num{{background:var(--g);color:var(--bg);border-color:var(--g)}}
/* synergy pillars */
.pillars{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:16px}}
.pillar{{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px}}
.pillar .t{{font-family:'Anton',sans-serif;font-size:18px;color:var(--g);margin-bottom:6px}}.pillar .d{{font-size:13.5px;opacity:.92}}
/* danh vi big */
.tierbig{{text-align:center;width:100%}}
.tierbig .brand{{font-size:14px;letter-spacing:3px;text-transform:uppercase;color:var(--muted);font-weight:700}}
.tierbig .dv{{font-family:'Anton',sans-serif;font-size:clamp(34px,6vw,76px);overflow-wrap:anywhere;color:var(--g);line-height:1.05;margin:12px 0;text-transform:uppercase}}
.tierbig .sub{{font-size:15px;color:var(--ink);opacity:.9;max-width:720px;margin:0 auto}}
/* give-get */
.gg{{display:grid;grid-template-columns:1.2fr .8fr;gap:16px;margin-top:14px}}
.gg .card{{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.gg .card h4{{font-size:13px;letter-spacing:1.5px;text-transform:uppercase;color:var(--g);margin-bottom:10px}}
.gg ul{{list-style:none;display:flex;flex-direction:column;gap:8px}}.gg li{{font-size:13.5px;padding-left:20px;position:relative;opacity:.94}}
.gg li::before{{content:"›";position:absolute;left:2px;color:var(--g);font-weight:700}}
.ggnote{{font-size:14.5px;opacity:.94;line-height:1.6}}
.gg .dur{{margin-top:12px;font-size:12.5px;color:var(--g);font-weight:700;border:1px solid var(--line);border-radius:30px;padding:7px 14px;display:inline-block;background:var(--panel)}}
/* activity mini */
.divider-num{{font-family:'Anton',sans-serif;font-size:13px;color:var(--g);letter-spacing:2px;margin-bottom:10px;opacity:.85}}
.mini{{display:flex;gap:14px;margin-top:14px}}.mini .b{{flex:1;background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:13px 15px}}
.mini .h{{font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:var(--g);font-weight:700;margin-bottom:6px}}.mini .t{{font-size:13.5px;opacity:.9}}
.invest{{display:inline-block;margin-top:6px;font-size:13px;font-weight:700;color:var(--g);border:1px solid var(--line);border-radius:30px;padding:6px 14px;background:var(--soft)}}
/* manifesto */
.manif{{text-align:center;width:100%}}
.manif h2{{font-size:clamp(30px,5vw,64px);overflow-wrap:anywhere}}
.manif .cta{{margin-top:22px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap}}
.manif .btn{{font-size:14px;font-weight:700;border-radius:30px;padding:12px 26px}}
.manif .btn.p{{background:var(--g);color:var(--bg)}}.manif .btn.s{{border:1px solid var(--line);color:var(--ink)}}
.manif .commit{{margin-top:18px;font-size:14px;color:var(--muted)}}
/* contact */
.contactgrid{{display:grid;grid-template-columns:repeat(var(--cn,4),1fr);gap:16px;margin-top:16px}}
.ccard{{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px}}
.ccard .rl{{font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:var(--g);font-weight:700}}
.ccard .nm{{font-family:'Anton',sans-serif;font-size:20px;margin:6px 0 10px}}
.ccard a.em{{font-size:12.5px;color:var(--ink);opacity:.9;text-decoration:none;display:block;word-break:break-all}}
.ccard a.em:hover{{color:var(--g)}}
.ccard .ph{{font-size:15px;font-family:'Anton',sans-serif;color:var(--ink);margin:9px 0 10px;white-space:nowrap}}
.ccard .links{{display:flex;gap:7px;flex-wrap:wrap}}
.ccard .links a{{font-size:11px;font-weight:700;letter-spacing:.4px;text-decoration:none;color:var(--g);border:1px solid rgba(var(--gr),.4);border-radius:20px;padding:5px 11px;background:var(--panel)}}
.ccard .links a:hover{{background:var(--g);color:var(--bg)}}
@media(max-width:900px){{section{{padding:76px 7vw}}.row{{flex-direction:column!important;gap:28px;align-items:stretch}}.col-t,.col-v{{width:100%}}
 /* v6.4.1 — KHÔNG ép chiều cao trên điện thoại nữa.
    Trước đây .photo cao 40vh và .strip .ph cao 38vh trong khung chỉ rộng ~160-335 pixel,
    nên khung thành DỌC (tỉ lệ 0.50-0.99) trong khi ảnh gốc NGANG (1.78):
    ô 4 ảnh cảnh chỉ còn 28% bề ngang ảnh (vứt 72%), ô ảnh lớn còn 56%.
    Nhân vật lệch sang một bên bị cắt mất hoặc cắt ngang người.
    Dùng aspect-ratio để khung bám sát tỉ lệ ảnh gốc -> cắt rất nhẹ. */
 .photo{{height:auto;max-height:none;aspect-ratio:var(--ar,1.6)}}
 .photo.ytwrap{{aspect-ratio:16/9}}
 /* 4 ô cảnh phải ĐỒNG NHẤT chiều cao, nếu mỗi ô một tỉ lệ riêng thì lưới lô nhô rất xấu.
    Dùng 4/3 trên điện thoại: giữ 75% bề ngang ảnh ngang 1.78, và đủ chỗ cho chú thích 3 dòng. */
 .strip .ph{{aspect-ratio:4/3}}
 .statgrid{{grid-template-columns:repeat(2,1fr)}}.stat.big{{grid-column:span 2}}
 .strip,.calmgrid,.pillars{{grid-template-columns:repeat(2,1fr)}}.pfgrid,.contactgrid{{grid-template-columns:repeat(2,1fr)}}
 .tmgrid{{grid-template-columns:repeat(3,1fr)}}.logogrid{{grid-template-columns:repeat(3,1fr)}}.racegrid{{grid-template-columns:repeat(2,1fr)}}
 .offerbox.two,.gg,.flowstep{{grid-template-columns:1fr}}.flowstep{{flex-direction:column;gap:4px}}.camp{{flex-direction:column;align-items:flex-start}}.dots{{display:none}}}}
@media(max-width:640px){{
 section{{padding:64px 7vw;width:100vw;max-width:100vw;box-sizing:border-box;overflow:hidden}}.snap{{overflow-x:hidden}}.fullwrap{{min-width:0;width:100%;max-width:100%;box-sizing:border-box}}
 .racegrid{{grid-template-columns:minmax(0,1fr);gap:14px;width:auto}}
 .rcard{{min-width:0;width:auto;box-sizing:border-box}}.rcard .rlogo{{height:40px;max-width:100%;overflow:hidden}}
 .rcard .rlogo img{{max-width:100%;height:100%;object-fit:contain;object-position:left center}}
 .photo{{aspect-ratio:var(--ar,1.5)}} .strip .ph{{aspect-ratio:4/3}}
 /* v6.4.1 — LƯỚI AN TOÀN cho tiêu đề dài trên màn hình hẹp.
    Đo ở màn 390 và 360 pixel: hiện KHÔNG có phần tử nào tràn. Nhưng phông Anton tải từ mạng
    rộng hơn phông dự phòng, và danh vị của nhãn khác có thể dài hơn, nên cho phép NGẮT TỪ
    để dù thế nào cũng không bao giờ cắt mất chữ. KHÔNG thu nhỏ cỡ chữ — giữ nguyên thiết kế. */
 h1,h2,.lead,.ensub,.eyebrow,.stat span,.pf .nm,.rcard .loc,.tierbig .dv{{overflow-wrap:anywhere}}
 .camp{{width:auto;padding:14px;box-sizing:border-box}}.camp .clogo{{width:100%;max-width:100%;height:auto;min-height:40px;box-sizing:border-box;overflow:hidden}}
 .camp .clogo img{{width:100%;max-width:100%;height:40px;object-fit:contain;object-position:left center}}.camp .ct{{min-width:0;width:100%;white-space:normal;overflow-wrap:anywhere}}
}}
/* PDF: mỗi section = 1 trang landscape. In bằng Chrome headless --print-to-pdf (xem references/deploy.md). */
@media print{{@page{{size:1280px 900px;margin:0}}.ytframe{{display:none!important}}.ytfallback{{display:block!important}}html,body{{background:var(--bg)!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}}.snap{{height:auto!important;overflow:visible!important;scroll-snap-type:none!important}}section{{min-height:0!important;height:900px!important;overflow:hidden!important;scroll-snap-align:none!important;page-break-after:always;break-after:page}}.dots{{display:none!important}}.row{{flex-direction:row!important}}.rev .row{{flex-direction:row-reverse!important}}.col-t,.col-v{{width:auto!important}}.statgrid{{grid-template-columns:repeat(6,1fr)!important}}.stat.big{{grid-column:span 2!important}}.strip{{grid-template-columns:repeat(4,1fr)!important}}.pfgrid{{grid-template-columns:repeat(3,1fr)!important}}.tmgrid{{grid-template-columns:repeat(5,1fr)!important}}.logogrid{{grid-template-columns:repeat(auto-fill,minmax(118px,1fr))!important}}.photo{{height:auto!important;aspect-ratio:var(--ar,1.6)!important;max-height:60vh!important}}.photo.ytwrap{{aspect-ratio:auto!important}}.strip .ph{{height:auto!important;min-height:0!important;aspect-ratio:3/2!important}}.racegrid{{grid-template-columns:repeat(4,1fr)!important}}.calmgrid{{grid-template-columns:repeat(3,1fr)!important}}.pillars{{grid-template-columns:repeat(3,1fr)!important}}.gg{{grid-template-columns:1.2fr .8fr!important}}.offerbox.two{{grid-template-columns:1fr 1fr!important}}.flowstep{{flex-direction:row!important}}.contactgrid{{grid-template-columns:repeat(var(--cn,4),1fr)!important}}}}"""

# ===================== HÀM PHỤ =====================
def _vis(v):
    if not v: return None
    if v.startswith("yt:"):
        _fb=A.get("artalbum") or A.get("hero") or ""   # ảnh dự phòng khi IN (khung iframe YouTube trắng trong PDF)
        return (f'<div class="photo ytwrap" style="padding:0;overflow:hidden"><iframe class="ytframe" src="https://www.youtube.com/embed/{v[3:]}" '
                f'title="Race Jungle clip" style="width:100%;height:100%;border:0;border-radius:16px;display:block" '
                f'allow="accelerometer;autoplay;clipboard-write;encrypted-media;gyroscope;picture-in-picture;web-share" allowfullscreen></iframe>'
                f'<img class="ytfallback" src="{_fb}" alt="Album ảnh + clip"></div>')
    if v.startswith("http"): return f'<div class="photo photoimg"><img src="{v}" referrerpolicy="no-referrer" alt=""></div>'
    return f'<div class="photo" style="background-image:url({A.get(v,"")});background-position:{_focus(v)};--ar:{_ar(v)}"></div>'
def full_section(eb,vt,en,lead,inner,center=False):
    lst=' style="margin:0 auto"' if center else ''
    ld=f'<div class="lead"{lst}>{lead}</div>' if lead else ''
    al=' style="text-align:center"' if center else ''
    return f'<section><div class="fullwrap"{al}><div class="eyebrow">{eb}</div><h2 class="sectitle">{vt}</h2><div class="ensub">{en}</div>{ld}{inner}</div></section>'
def content_slide(num,eb,vt,en,lead,runs,gets,vis,rev=False,inv=None):
    mini=""
    if runs or gets:
        mini='<div class="mini">'
        if runs:mini+=f'<div class="b"><div class="h">Race Jungle vận hành</div><div class="t">{runs}</div></div>'
        if gets:mini+=f'<div class="b"><div class="h">{BRAND} nhận được</div><div class="t">{gets}</div></div>'
        mini+='</div>'
    invh=f'<div class="invest">Mức đầu tư tham chiếu: {inv}</div>' if inv else ''
    txt=f'<div class="divider-num">{num}</div><div class="eyebrow">{eb}</div><h2 class="sectitle">{vt}</h2><div class="ensub">{en}</div><div class="lead">{lead}</div>{mini}{invh}'
    if vis is None:
        return f'<section><div class="fullwrap">{txt}</div></section>'
    return f'<section class="{"rev" if rev else ""}"><div class="fullwrap"><div class="row"><div class="col-t">{txt}</div><div class="col-v">{vis}</div></div></div></section>'
def race_cards():
    out=""
    for k,bd,lg,ac,loc,dt,desc,dist,itra,utmb,hd in RACES:
        cls="rcard title" if k==TITLE_RACE_KEY else "rcard"
        badge=f"★ TITLE {BRAND}" if k==TITLE_RACE_KEY else bd
        out+=(f'<div class="{cls}" style="--ac:{ac}"><div class="badge2">{badge}</div><div class="rlogo"><img src="{A.get(lg,"")}" alt=""></div>'
              f'<div class="loc">{loc}</div><div class="date">{dt}</div><div class="desc">{desc}</div><div class="dist">{dist}</div>'
              f'<div class="score"><span class="sc">{itra}</span><span class="sc">{utmb}</span></div><div class="head">{hd} <span>người</span></div></div>')
    return out

def _rgcls():
    """Lop luoi the giai theo SO GIAI thuc te (khong dung kieu viet thang vao the — viet thang vao the se de len luat @media)."""
    return {1:"r1",2:"r2",3:"r3"}.get(len(RACES),"")

def _offerbox():
    """O bao gia trang 10. Truoc v6.4 ba bien OFFER_* la MA CHET — khai bao ma khong bao gio duoc dung."""
    if not OFFER_COLS: return ""
    cols="".join(f'<div><h3>{h}</h3><p>{t}</p></div>' for h,t in OFFER_COLS)
    note=f'<div class="note">{OFFER_NOTE}</div>' if OFFER_NOTE else ""
    cls="offerbox two" if len(OFFER_COLS)==2 else "offerbox"
    ttl=f'<div class="grouplbl" style="margin-top:18px">{OFFER_TITLE}</div>' if OFFER_TITLE else ""
    return f'{ttl}<div class="{cls}">{cols}{note}</div>'

# ===================== LẮP RÁP =====================
S=[]
# A · 01 Trang đầu
_bm=f'<img src="{BRAND_LOGO}" alt="{BRAND}">' if BRAND_LOGO else f'<span style="color:#fff;font-family:Anton;font-size:24px">{BRAND}</span>'
S.append(f'<section class="hero"><div class="bg" style="background-image:url({A.get(HERO_IMG,A.get("hero",""))});background-position:{_focus(HERO_IMG)}"></div><div class="ov"></div>'
 f'<div class="toplogos"><div class="fullwrap"><img src="{RJ_LOGO}" alt="Race Jungle"><span class="x">×</span>{_bm}</div></div>'
 f'<div class="inner"><div class="pair">{BRAND} × Race Jungle</div><h1>{DANHVI}</h1><div class="tag"><b>{TAGLINE}</b><br>{SUBTAG}</div></div></section>')
# B · 02 Hệ sinh thái (số liệu)
stats_html=""
for i,(n,l,big) in enumerate(STATS):
    cls="stat big" if big else "stat"
    if i==0: cls+=" hot"   # 1 ô nhấn màu RJ (rất ít)
    stats_html+=f'<div class="{cls}"><b>{n}</b><span>{l}</span></div>'
S.append(full_section("Hệ sinh thái Race Jungle",RJT["profileH"],"Vietnam's leading trail-running ecosystem · từ 2014",RJT["profileLead"],
 f'<div class="badges"><span class="badge-pill">ITRA Performance</span><span class="badge-pill">UTMB Index</span><span class="badge-pill">Asia Trail Master</span></div><div class="statgrid">{stats_html}</div>'))
# B · 03 Sân khấu thiên nhiên
strip=''.join(f'<div class="ph" style="background-image:url({A.get(k,"")});background-position:{_focus(k)}"><span>{cap}</span></div>' for k,cap in LANDSCAPES)
S.append(full_section("Sân khấu thiên nhiên",RJT["landH"],"Signature landscapes",RJT["landSub"],f'<div class="strip">{strip}</div>'))
# B · 04 Lịch sử tổ chức
pf=''.join(f'<div class="pf" style="--ac:{ac}"><div class="lg"><img src="{A.get(lg,"")}" alt=""></div><div class="nm">{n}</div><div class="ds">{d}</div><div class="mt"><div><b>{ed}</b>lần</div><div><b>{run}</b>lượt VĐV</div><div><b>{nat}</b>quốc tịch</div></div></div>' for n,d,ed,run,nat,lg,ac in PORTFOLIO)
S.append(full_section(RJT["seasonTag"],RJT["seasonH"],"Track record",RJT["seasonSub"],f'<div class="pfgrid">{pf}</div>'))
# B · 05 Nhãn hiệu
tm=''.join(f'<div class="tmcard"><div class="tile"><img src="{A.get("t_"+s,"")}" alt=""></div><div class="nm">{nm}</div><a class="no" href="{TM_WIPO}{wid}" target="_blank" rel="noopener">Số bằng {no} ↗</a></div>' for s,nm,no,wid in TRADEMARKS)
S.append(full_section(RJT["tmTag"],RJT["tmH"],"Registered trademarks",RJT["tmCap"],f'<div class="tmgrid">{tm}</div>'))
# B · 06-08 Đối tác (3 trang)
for lbl,keys in PARTNER_GROUPS:
    cells=(''.join(f'<div class="logocell"><img src="{A.get(k,"")}" alt=""></div>' for k in keys)) if keys else '<div class="lead" style="opacity:.5">[CHƯA ĐIỀN LOGO — chạy scripts/partner_logos.py]</div>'
    S.append(full_section(RJT["ptTag"],lbl,"Partner ecosystem",RJT["ptSub"],f'<div class="grouplbl">{lbl}</div><div class="logogrid">{cells}</div>'))
# B · 09 An tâm & Quy trình
calm=''.join(f'<div class="calmcard"><div class="t">{t}</div><div class="d">{d}</div></div>' for t,d in CALM)
proc=''.join(f'<div class="procstep"><div class="n">{i+1:02d}</div><div class="d">{d}</div></div>' for i,d in enumerate(PROC))
S.append(full_section(RJT["calmTag"],RJT["calmH"],"Assurance & process","",
 f'<div class="calmgrid">{calm}</div><div class="grouplbl" style="margin-top:22px">{RJT["procTag"]} · 6 bước</div><div class="proc">{proc}</div>'))
# B · 10 Đề xuất tài trợ mùa giải
_camp = (f'<div class="camp"><span class="pre">PRE-SEASON</span><div class="clogo"><img src="{A.get("lg_fsp","")}" alt=""></div>'
         f'<div class="ct">{CAMP_LINE}<span>{CAMP_SUB}</span></div></div>') if CAMP_LINE else ""
S.append(f'<section><div class="fullwrap"><div class="eyebrow">{SEASON_EYEBROW}</div>'
         f'<h2 class="sectitle">{SEASON_TITLE}</h2><div class="ensub">{SEASON_SUB}</div>'
         + _camp
         + f'<div class="racegrid {_rgcls()}">{race_cards()}</div>'
         + _offerbox() + '</div></section>')
# C · 11 Giới thiệu nhãn (công thức)
bi=BRAND_INTRO
flow=(f'<div class="flowstep"><div class="num">1</div><div><div class="k">Sản phẩm</div><div class="v">{bi["product"]}</div></div></div>'
 f'<div class="flowstep"><div class="num">2</div><div><div class="k">Đánh giá của chuyên gia RJ</div><div class="v">{bi["assess"]}</div></div></div>'
 f'<div class="flowstep"><div class="num">3</div><div><div class="k">Điểm phù hợp</div><div class="v">{bi["fit"]}</div></div></div>'
 f'<div class="flowstep"><div class="num">4</div><div><div class="k">Vì sao runner & khán giả quan tâm</div><div class="v">{bi["why"]}</div></div></div>'
 f'<div class="flowstep concl"><div class="num">★</div><div><div class="k">Kết luận</div><div class="v">{bi["concl"]}</div></div></div>')
S.append(full_section("Giới thiệu nhãn hàng",'Về <span class="g">'+BRAND+'</span>',"About the brand","",f'<div class="flow">{flow}</div>'))
# C · 12 Vì sao hợp tác (cộng hưởng)
pil=''.join(f'<div class="pillar"><div class="t">{t}</div><div class="d">{d}</div></div>' for t,d in SYNERGY_PILLARS)
S.append(full_section("Vì sao hợp tác",'Cộng hưởng tạo nên <span class="g">một sự kiện WOW hơn</span>',"Why together","",f'<div class="lead">{SYNERGY_LEAD}</div><div class="pillars">{pil}</div>'))
# C · 13 Danh vị (chữ lớn)
S.append(f'<section><div class="fullwrap"><div class="tierbig"><div class="brand">{BRAND} × Race Jungle · Danh vị đề xuất</div><div class="dv">{DANHVI}</div><div class="sub">{DANHVI_SUB}</div></div></div></section>')
# C · 14 Give-Get
gg=GIVEGET
inc=''.join(f'<li>{x}</li>' for x in gg["includes"])
S.append(full_section("Quyền lợi đề xuất","Gói đồng hành <span class=\"g\">Give ↔ Get</span>","What's included","",
 f'<div class="gg"><div class="card"><h4>Gói gồm</h4><ul>{inc}</ul><div class="dur">{gg["duration"]}</div></div>'
 f'<div class="card"><h4>Race Jungle mang lại</h4><div class="ggnote">{gg["rjbring"]}</div></div></div>'
 '<div class="ggnote" style="margin-top:14px;opacity:.8">Chi tiết từng quyền lợi được làm rõ bằng các hoạt động có chỉ số ở phần sau.</div>'))
# D · 15+ hoạt động
for b in BENEFITS:
    num,eb,vt,en,lead,runs,gets,akey,rev,inv=b
    S.append(content_slide(num,eb,vt,en,lead,runs,gets,_vis(akey),rev,inv))
# E · Tuyên ngôn + nút kêu gọi
S.append(f'<section><div class="fullwrap"><div class="manif"><div class="eyebrow">{RJT["contactTag"]}</div>'
 f'<h2>{RJT["contactH"]}</h2><div class="lead" style="margin:14px auto 0">{RJT["closeSub"]} — {RJT["contactSub"]}</div>'
 f'<div class="cta"><a href="mailto:ceo@racejungle.com" class="btn p">Bắt đầu cùng Race Jungle</a><a href="https://racejungle.com" target="_blank" rel="noopener" class="btn s">racejungle.com ↗</a></div>'
 f'<div class="commit">Cam kết: số liệu là mức tối thiểu · nghiệm thu đầy đủ trong 2 tuần sau giải.</div></div></div></section>')
# E · Liên hệ
cs=''.join(
 f'<div class="ccard"><div class="rl">{r}</div><div class="nm">{n}</div>'
 f'<a class="em" href="mailto:{em}">{em}</a>'
 f'<div class="ph">{ph}</div>'
 f'<div class="links"><a href="tel:+{intl}">Gọi</a><a href="https://zalo.me/{intl}" target="_blank" rel="noopener">Zalo</a><a href="https://wa.me/{intl}" target="_blank" rel="noopener">WhatsApp</a></div></div>'
 for r,n,em,ph,intl in CONTACTS)
S.append(full_section("Liên hệ",'Đồng hành cùng <span class="g">'+BRAND+'</span>',"Let's build it together","",f'<div class="contactgrid" style="--cn:{min(len(CONTACTS),4)};max-width:{min(len(CONTACTS),4)*290}px">{cs}</div>'))

# ===================== XUẤT =====================
dots='<div class="dots">'+''.join(f'<a href="#s{i}"></a>' for i in range(len(S)))+'</div>'
S=[s.replace('<section',f'<section id="s{i}"',1) for i,s in enumerate(S)]
HTML=f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>{BRAND} × Race Jungle</title>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head>
<body>{dots}<div class="snap">{''.join(S)}</div>
<script>const d=[...document.querySelectorAll('.dots a')],sc=document.querySelector('.snap'),se=[...document.querySelectorAll('section')];
sc.addEventListener('scroll',()=>{{const y=sc.scrollTop+sc.clientHeight*0.35;let i=0;se.forEach((el,k)=>{{if(el.offsetTop<=y)i=k;}});d.forEach((x,k)=>x.classList.toggle('on',k===i));}});
d.forEach((x,i)=>x.addEventListener('click',e=>{{e.preventDefault();se[i].scrollIntoView({{behavior:'smooth'}});}}));</script></body></html>"""
# ===================== TỰ KIỂM TRA (v6.4) =====================
# Trước v6.4 bộ dựng KHÔNG BAO GIỜ báo lỗi: chạy với assets.json rỗng vẫn in "slides: N | KB: M"
# và thoát bình thường, sinh ra hàng chục <img src=""> — đó là lý do lỗi lọt qua hàng chục lần nâng cấp.
import sys, re as _re

_LOI, _CANHBAO = [], []

def _kiem_tra_khoa_anh():
    """Soát mọi khoá ảnh mà bản dựng này thực sự dùng, xem có trong assets.json không."""
    can = {}
    can[HERO_IMG] = "ảnh trang mở đầu (HERO_IMG)"
    for k, cap in LANDSCAPES:
        can[k] = f"ảnh Sân khấu thiên nhiên — {cap}"
    for b in BENEFITS:
        ak = b[7]
        if ak and not ak.startswith(("yt:", "http")):
            can[ak] = f"ảnh trang quyền lợi — {b[2]}"
    for _k, _b, lg, *_r in RACES:
        can[lg] = f"logo giải {_k}"
    for stem, nm, *_r in TRADEMARKS:
        can["t_" + stem] = f"logo nhãn hiệu {nm}"
    for _lbl, keys in PARTNER_GROUPS:
        for k in keys:
            can[k] = "logo đối tác"
    can["rj_logo_dark" if HERO_LOGO_DARK else "rj_logo"] = "logo Race Jungle"
    thieu = [f"{k} — {v}" for k, v in can.items() if not A.get(k)]
    if thieu:
        _LOI.append("THIẾU %d khoá ảnh trong assets.json:\n    - %s" % (len(thieu), "\n    - ".join(thieu)))
    if not BRAND_LOGO:
        _LOI.append("THIẾU logo nhãn (brand_logo) — trang mở đầu sẽ chỉ có chữ.")

def _kiem_tra_cau_hinh():
    if not any(keys for _l, keys in PARTNER_GROUPS):
        _LOI.append("PARTNER_GROUPS RỖNG — ba trang hệ sinh thái đối tác sẽ in ra dòng "
                    "'[CHƯA ĐIỀN LOGO...]' trong bản gửi nhà tài trợ. Chạy scripts/partner_logos.py.")
    if not BENEFITS:
        _LOI.append("BENEFITS rỗng — hồ sơ không có trang quyền lợi nào.")
    if TITLE_RACE_KEY is None and "TITLE" in DANHVI.upper():
        _CANHBAO.append("Danh vị có chữ TITLE nhưng TITLE_RACE_KEY = None → trang 13 ghi TITLE "
                        "còn trang 10 không giải nào mang huy hiệu TITLE.")
    if TITLE_RACE_KEY is not None and TITLE_RACE_KEY not in [r[0] for r in RACES]:
        _LOI.append(f"TITLE_RACE_KEY = '{TITLE_RACE_KEY}' không có trong RACES.")
    if len(RACES) != 4 and "4 đỉnh núi" in SEASON_TITLE:
        _LOI.append("Màn 10 ghi 'Một mùa giải · 4 đỉnh núi' nhưng RACES chỉ có %d giải. "
                    "Khai RACES_OVERRIDE + SEASON_TITLE + SEASON_SUB ở CONFIG NHÃN cho khớp phạm vi deal."
                    % len(RACES))
    if not OFFER_COLS:
        _CANHBAO.append("OFFER_COLS rỗng → trang 10 không có ô báo giá.")
    for b in BENEFITS:
        if len(b[4]) > 420:
            _CANHBAO.append(f"Đoạn mô tả trang '{_re.sub('<[^>]+>', '', b[2])}' dài {len(b[4])} ký tự — "
                            "bản in ép cứng chiều cao 900 pixel nên phần cuối có thể bị cắt. Nên rút gọn.")

def _kiem_tra_ban_dung(html):
    # Chỉ soi PHẦN CHỮ hiển thị: bỏ <style>/<script> và mọi thẻ (ảnh base64 nằm trong thuộc tính,
    # chuỗi base64 dài hàng triệu ký tự rất dễ chứa ngẫu nhiên chữ như "Fenix" -> báo nhầm).
    _txt = _re.sub(r"<(style|script)[^>]*>.*?</\1>", "", html, flags=_re.S)
    _txt = _re.sub(r"<[^>]+>", " ", _txt)
    so_rong = html.count('src=""') + html.count("background-image:url()")
    if so_rong:
        _LOI.append(f"Bản dựng có {so_rong} ô ảnh RỖNG (src rỗng hoặc url rỗng).")
    if "[CHƯA ĐIỀN LOGO" in html:
        _LOI.append("Bản dựng còn dòng '[CHƯA ĐIỀN LOGO...]' — không được gửi nhà tài trợ.")
    # Khi đang dựng chính nhãn mẫu thì bỏ qua phép dò (những chữ đó là của nhãn thật).
    _low = _txt.lower()
    sot = [] if BRAND.strip().upper() == "GARMIN" else [w for w in BRAND_SAMPLE_WORDS
           if w.lower() in _low and w.lower() not in BRAND.lower() and BRAND.lower() not in w.lower()]
    if sot:
        _LOI.append("CÒN SÓT TÊN NHÃN MẪU trong bản dựng: %s. Đây là hồ sơ của %s." % (", ".join(sot), BRAND))
    if "~" in _txt or "≈" in _txt:
        _CANHBAO.append("Bản dựng còn dấu '~' hoặc '≈' — references/rules.md cấm dùng.")
    if "CHƯA CHỐT" in _txt.upper():
        _CANHBAO.append("Bản dựng còn chữ 'CHƯA CHỐT' — kiểm lại trước khi gửi khách.")

def _kiem_tra_dien_thoai():
    """Soi ảnh bị cắt trên ĐIỆN THOẠI. Lỗi này skill sky-thiet-ke-poster-mang-xa-hoi đã phải ra luật riêng:
    khung hẹp + cover = cắt vào chủ thể. Ở đây khung đã bám tỉ lệ ảnh, chỉ còn hai trường hợp lỗi:
    (1) ảnh quá dọc hoặc quá dẹt, vượt khoảng chặn; (2) ảnh trang mở đầu tràn toàn màn hình."""
    HERO_AR_DT = 0.46      # tỉ lệ khung ảnh mở đầu trên iPhone 14 (390x844), đo bằng Playwright
    NGUONG = 0.70

    def con_lai(key, ti_le_khung):
        kt = _kich_thuoc(A.get(key, "")) if A.get(key) else None
        if not kt or not kt[1]: return None
        w, h = kt; r = w / h
        return (ti_le_khung / r, 1.0) if r > ti_le_khung else (1.0, r / ti_le_khung)

    cl = con_lai(HERO_IMG, HERO_AR_DT)
    if cl and min(cl) < NGUONG:
        _CANHBAO.append(
            "ĐIỆN THOẠI — ảnh trang mở đầu '%s' chỉ còn %.0f%% bề ngang (nền tràn toàn màn hình dọc). "
            "Nếu chủ thể lệch một bên thì đặt FOCUS[\"%s\"] = \"30%% 50%%\" (lệch trái) hoặc \"70%% 50%%\" (lệch phải), "
            "hoặc đổi ảnh khác. Soi bằng: python3 scripts/mobile_check.py assets.json build_<nhãn>.py"
            % (HERO_IMG, cl[0]*100, HERO_IMG))

    for key in [k for k, _c in LANDSCAPES] + [b[7] for b in BENEFITS if b[7] and not b[7].startswith(("yt:", "http"))]:
        kt = _kich_thuoc(A.get(key, "")) if A.get(key) else None
        if not kt or not kt[1]: continue
        r = kt[0] / kt[1]
        if r < _AR_MIN or r > _AR_MAX:
            cl = con_lai(key, max(_AR_MIN, min(_AR_MAX, r)))
            _CANHBAO.append(
                "ĐIỆN THOẠI — ảnh '%s' có tỉ lệ %.2f, ngoài khoảng an toàn [%.2f , %.2f]; trên điện thoại "
                "còn %.0f%% ngang và %.0f%% dọc. Cắt vào chủ thể thì đổi ảnh hoặc đặt điểm neo FOCUS."
                % (key, r, _AR_MIN, _AR_MAX, cl[0]*100, cl[1]*100))

    for k in FOCUS:
        if not A.get(k):
            _CANHBAO.append("FOCUS đặt cho khoá '%s' nhưng khoá này không có trong assets.json." % k)

_kiem_tra_cau_hinh(); _kiem_tra_khoa_anh(); _kiem_tra_dien_thoai(); _kiem_tra_ban_dung(HTML)

if _CANHBAO:
    print("\n  CẢNH BÁO (%d):" % len(_CANHBAO))
    for c in _CANHBAO: print("   ! " + c)
if _LOI:
    print("\n" + "=" * 70)
    print("  DỪNG — %d LỖI, KHÔNG GHI FILE:" % len(_LOI))
    for l in _LOI: print("   X " + l)
    print("=" * 70)
    print("  (Sửa xong chạy lại. Muốn ghi file dù còn lỗi: đặt biến môi trường RJ_BO_QUA_KIEM_TRA=1)")
    import os as _os
    if _os.environ.get("RJ_BO_QUA_KIEM_TRA") != "1":
        sys.exit(1)
    print("  → RJ_BO_QUA_KIEM_TRA=1, vẫn ghi file.")

open(OUT,"w",encoding="utf-8").write(HTML)
print("\n  Đã kiểm tra xong. slides:", len(S), "| KB:", len(HTML)//1024, "->", OUT)
