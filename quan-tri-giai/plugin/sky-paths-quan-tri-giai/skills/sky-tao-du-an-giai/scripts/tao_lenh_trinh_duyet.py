#!/usr/bin/env python3
"""Sinh danh sách thao tác browser_batch (Claude in Chrome) để tạo task trong dự án claude.ai.
Cách dùng:
  python3 tao_lenh_trinh_duyet.py --ma CPJP2026 --ten "Cúc Phương Jungle Paths 2026" \
      --url https://claude.ai/project/<id> --tab <tabId> [--tu 0] [--den 24] [--moi-lo 3] [--thu-muc "<thư mục giải>"] --ra thu_muc
Mỗi lô (moi-lo task) ra một tệp lo_<n>.json; truyền nguyên mảng vào browser_batch.
"""
import argparse, json, os
p = argparse.ArgumentParser()
p.add_argument('--ma', required=True); p.add_argument('--ten', required=True)
p.add_argument('--url', required=True); p.add_argument('--tab', type=int, required=True)
p.add_argument('--tu', type=int, default=0); p.add_argument('--den', type=int, default=99)
p.add_argument('--moi-lo', type=int, default=3); p.add_argument('--ra', default='.')
p.add_argument('--thu-muc', default='', help='Đường dẫn thư mục giải trên máy (anh đã tạo)')
p.add_argument('--khoi', default=os.path.join(os.path.dirname(__file__), '..', 'references', 'khoi.json'))
a = p.parse_args()
K = json.load(open(a.khoi))[a.tu:a.den]
GOC = "Ultra Trail Cao Bằng 2026"
TAB = ("Luật tab Chrome: mở tab xong, dùng xong là đóng tab đó ngay; mỗi lúc chỉ giữ một tab do mình mở; gặp lỗi cũng đóng tab trước rồi mới báo; không đóng tab người dùng tự mở. "
       "Luật kiểm bản plugin: đầu mỗi phiên làm việc và trước khi dùng skill cho tài liệu phát hành, so số bản plugin đang cài với tệp \"PHIEN BAN PLUGIN MOI NHAT.md\" (trên máy ở thư mục Race Jungle, trên GitHub ở kho skypaths-ceo); hai tệp phải khớp nhau, mất mạng thì theo tệp trên máy; bản đang cài cũ hơn thì dừng, báo anh cài bản mới; kinh nghiệm mới thì gửi yêu cầu cho phiên giữ plugin, không sửa skill tại chỗ (sky-luat-lam-viec mục 14). ")

O = ("Luồng này do một orchestrator điều phối, anh gọi là \"o\". Việc của o: nhận lệnh từ Director, không nhận lệnh ngang từ o khác; "
     "chia việc cho đội con, mỗi đội con gọi đúng một skill; liệt kê được việc, đầu vào, đầu ra, mục kiểm, giới hạn của từng đội; "
     "lưu bản mới, không ghi đè; bảng số phải có agent soát độc lập; cần o khác thì ghi trong báo cáo để Director ra lệnh; "
     "số tuyến, trạm, giờ chỉ đọc từ bảng số chung của COURSE o; báo Director theo khuôn: đã xong (đường dẫn tệp), chưa xong, cần o khác, cần chốt, đề xuất skill. "
     "Làm theo đúng mục của khối trong sổ tay. Phối hợp với luồng khác theo mục 11 của sky-luat-lam-viec: giữ hồ sơ luồng của mình trong '00 Dieu phoi/Ho so luong/' (kết quả đã nộp kèm đường dẫn bản mới nhất), sửa dòng của mình trong bảng trạng thái, "
     "được ĐỌC CHÉO hồ sơ và kết quả của mọi luồng cùng giải nhưng không sửa tệp của luồng khác, cần luồng khác thì ghi tệp vào '00 Dieu phoi/Yeu cau lien khoi/'. ")

def loi_mo(k):
    ten = f"{a.ma} - {k['khoi']}"
    muc = k['muc_so_tay']
    muc_txt = f"các mục {muc}" if muc.startswith('các') or muc.startswith('các khối') else f"mục \"{muc}\""
    if muc == 'các khối kinh doanh':
        muc_txt = 'các mục khối kinh doanh (SALE, SPONSOR, FINANCE, ACCOUNT, SUPPORT)'
    return (f"Task này là \"{ten}\". Vai: {k['vai']}, cho giải {a.ten} ({a.ma}). Đây là dự án làm thật. "
            + (f"Thư mục của giải: {a.thu_muc}; thư mục làm việc của luồng nằm trong đó, theo cấu trúc dự án CPJP2026. " if a.thu_muc else "")
            + (O if k['khoi'] not in ('RACE DIRECTOR','VICE RD','BUSINESS DIRECTOR') else "")
            + TAB
            + f"Cách làm lấy lại từ dự án đào tạo skill mẫu {GOC} trong project Race Jungle. "
            f"Skill của khối (gọi đúng skill khi làm việc tương ứng): {k['skill']}. "
            f"Việc bây giờ: (1) Đọc tài liệu của project: \"{a.ma} - Boi canh va luat tu project Race Jungle\", "
            f"\"{a.ma} - Thong tin giai\", và {muc_txt} trong \"So tay van hanh giai chay Race Jungle - Sky Paths\". "
            f"(2) Trả lời ngắn: vai của task, danh sách skill sẽ dùng (skill nào chưa thấy trong tài khoản thì ghi rõ), "
            f"và các câu cần hỏi anh Đức để bắt đầu. (3) Chưa làm việc nào khác, chưa sửa tệp, chưa gửi gì ra ngoài. "
            f"Chờ lệnh của {k['cho_lenh']}."), ten

def buoc(k):
    loi, ten = loi_mo(k); t = a.tab
    c = lambda **kw: {"name": "computer", "input": {**kw, "tabId": t}}
    return [
        {"name": "navigate", "input": {"url": a.url, "tabId": t}},
        c(action="wait", duration=3),
        c(action="left_click", coordinate=[610, 172], action_summary="Focuses new session box"),
        c(action="type", text=loi, action_summary=f"Types opening message for {ten}"),
        c(action="key", text="Return", action_summary=f"Sends message creating session {ten}"),
        c(action="wait", duration=5),
        c(action="left_click", coordinate=[420, 18], action_summary="Opens title for rename"),
        c(action="key", text="cmd+a", action_summary="Selects title text"),
        c(action="type", text=ten, action_summary=f"Renames session to {ten}"),
        c(action="key", text="Return", action_summary="Saves session name"),
        c(action="wait", duration=1),
        c(action="zoom", region=[0, 0, 654, 60], scale=0.4),
    ]

os.makedirs(a.ra, exist_ok=True)
for i in range(0, len(K), a.moi_lo):
    lo = [s for k in K[i:i + a.moi_lo] for s in buoc(k)]
    f = os.path.join(a.ra, f"lo_{i // a.moi_lo}.json")
    json.dump(lo, open(f, 'w'), ensure_ascii=False)
    print(f, [k['khoi'] for k in K[i:i + a.moi_lo]])
