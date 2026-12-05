---
name: "sky-ho-so-tai-tro"
description: "Dựng hồ sơ tài trợ dạng trang web cho MỘT nhãn hàng tài trợ một sự kiện hoặc chuỗi giải của Race Jungle, deploy lên partner.racejungle.com. Dùng khi làm hồ sơ đề xuất hoặc báo giá tài trợ cho một nhãn hàng."
---

# Dựng Hồ Sơ Tài Trợ Race Jungle (RJ) — v6.5 (23/10/2026)

> **v6.5 (23/10/2026) — năm luật Giám đốc chốt ở PandaFit.** (1) Thẻ giải: **nhãn tháng tổ chức và logo giải nằm HAI DÒNG riêng** — khuôn cũ để cả hai `inline` nên logo dính và đè lên nhãn tháng (lỗi số 6). (2) Ảnh `q_hero` không chỉ cấm trỏ tới mà phải **XOÁ khỏi `assets.json`** mỗi khi chép kho ảnh từ nhãn khác — không để nó nằm trong bất kỳ bộ ảnh nào nữa. (3) Ở PandaFit Giám đốc cho **thay ảnh thác Bản Giốc (`q_bangioc`) ở trang đầu bằng `q_hg_nhoque`** (sông Nho Quế, hẻm Tu Sản, điểm neo `50% 55%`); từ nay mặc định trang đầu là `q_hg_nhoque`, `q_bangioc` chỉ dùng khi Giám đốc chọn. (4) **Gian hàng nhãn tự trả tiền ghi giá THEO TỪNG GIẢI** (ví dụ 10.000.000 đồng mỗi giải, giá gốc 15.000.000 đồng mỗi gian, ba giải 30.000.000 đồng); câu kiểu "3 giải sẽ là 10tr" phải hỏi lại là mỗi giải hay cả gói. (5) **Mỗi nhãn đánh số phiên bản RIÊNG** trên partner.racejungle.com: dấu Git `<nhãn>-vN.M` (ví dụ `pandafit-v1.4`), giữ nguyên đường dẫn cũ của nhãn khi cập nhật.
>
> **v6.4.7 (23/10/2026) — CẤM ẢNH CÓ NGƯỜI Ở TRANG ĐẦU (Giám đốc bắt lỗi ở Market 4P's).** Khoá ảnh `q_hero` trong kho ảnh dùng chung (đi theo bộ ảnh TTC Energy → Cozy → Market 4P's) là ảnh MỘT VẬN ĐỘNG VIÊN đội mũ rộng vành, số báo danh 1291, chạy trên đường mòn rừng sương. Giám đốc đã bác ảnh này. **TUYỆT ĐỐI KHÔNG dùng `q_hero` cho bất kỳ trang nào**, và ảnh trang đầu (`HERO_IMG`) PHẢI là ảnh TOÀN CẢNH THIÊN NHIÊN KHÔNG CÓ NGƯỜI. (Mặc định đã đổi sang `q_hg_nhoque` ở v6.5.) Thay thế được: `q_fsp_summit` (dãy núi Fansipan bình minh); `q_bangioc` (thác Bản Giốc) khi Giám đốc chọn. Xem lỗi số 5 ở mục "Lỗi PHẢI tránh". Kèm sửa lỗi in: thẻ giải trong bản PDF luôn bị chia 4 cột (xem lỗi số 4).
>
> **v6.4.6 (23/10/2026) — sửa lỗi THẺ GIẢI TRÀN MÉP TRÊN ĐIỆN THOẠI (Giám đốc bắt lỗi ở PandaFit, đã từng nhắc trước đó).** Trong `assets/build_template.py`, luật `.racegrid.r3` / `.r2` (độ ưu tiên 0,2,0) MẠNH HƠN luật điện thoại `.racegrid{...}` (0,1,0) trong `@media`, nên trên điện thoại ba thẻ giải vẫn bị ép BA CỘT → chữ gãy vụn, nhãn ITRA/UTMB tràn ra ngoài thẻ, thẻ bị cắt mép. BẮT BUỘC sửa trong mọi bộ dựng (xem lỗi số 4 ở mục "Lỗi PHẢI tránh"). Bộ dựng cũ chép từ nhãn khác (Cozy, Lecka…) cũng mang lỗi này — đã gặp lại ở Market 4P's.

> **v6.4 (11/09/2026) — bản sửa 33 lỗi sau đợt rà soát.** Ba thay đổi lớn nhất:
> 1. **Bộ dựng giờ TỰ KIỂM TRA và DỪNG khi có lỗi.** Trước đây chạy với `assets.json` rỗng hoàn toàn vẫn báo thành công — đó là lý do lỗi lọt qua hàng chục lần nâng cấp (xem Bước 5b).
> 2. **Một bề rộng nội dung duy nhất cho cả trang** — đo thật: bản cũ có 4 bề rộng khác nhau ở cửa sổ 1920 pixel, bản này có 1. Cách kiểm cũ ghi trong tài liệu là SAI, đã thay (xem lỗi số 3 ở cuối).
> 3. **Hai cái bẫy đã sập một lần, nay đã chặn:** (a) bản IN xét luật @media theo bề rộng CỬA SỔ (Chrome chạy ngầm trên macOS ép tối thiểu 500 pixel) nên luật điện thoại lọt vào bản in làm 4 ảnh cảnh co nhỏ và lệch chiều cao — nay `@media print` ép lại hình học màn hình lớn bằng `!important`; (b) ghép lại bộ dựng từ khuôn mẫu làm mất phần đã sửa riêng cho nhãn (Panda Books 2 giải bị trả về 4 giải) — nay khai `RACES_OVERRIDE` / `SEASON_TITLE` / `CAMP_LINE` ở CONFIG NHÃN là giữ được, và bộ dựng DỪNG nếu số giải không khớp tiêu đề màn 10.
> 4. **Ảnh không còn bị cắt thành dải dọc.** Trước đây ô ảnh bị ép chiều cao cố định (`62vh` cho ô lớn, `38vh` cho 4 ô cảnh) nên ảnh NGANG bị cắt thành dải DỌC: trên máy tính 1920 ô ảnh lớn chỉ giữ **54%** bề ngang ảnh. Nay ô ảnh lớn **bám tỉ lệ ảnh thật** (giữ 100%), và 4 ô cảnh dùng **một tỉ lệ đồng nhất** 3/2 (máy tính, giữ 84%) và 4/3 (điện thoại, giữ 75%) để lưới không lô nhô.
> 5. **Ảnh không còn bị cắt vào chủ thể trên điện thoại** — khung bám tỉ lệ ảnh thật thay vì ép chiều cao; thêm điểm neo `FOCUS` và bộ soi `scripts/mobile_check.py` (Bước 5c).
> 6. **Ô báo giá ở màn 10 nay được dựng thật.** Ba biến `OFFER_TITLE` / `OFFER_COLS` / `OFFER_NOTE` trước đây là MÃ CHẾT — khai báo mà không bao giờ được dùng, sửa số tiền trong đó không hề có tác dụng.
>
> Danh sách đầy đủ 33 lỗi và bằng chứng: `RJ App/RJ AI Skill/RÀ SOÁT SKILL sky-ho-so-tai-tro — 30 lỗi (10-09-2026) v1.md`.

> **SKILL NÀY KHÔNG DEPLOY.** Từ 03/08/2026, mọi bản đưa lên chạy thật của RJ đi qua skill **`deploy-git-to-vercel`** (tên hiện tại trong danh sách skill: `sky-deploy`) — cổng duy nhất, 3 cửa bắt buộc: Tổng giám đốc soát trên máy → Tổng giám đốc chốt số phiên bản (theo nhãn, dạng `<nhãn>-vN.M`) → deploy qua Git. Bỏ hẳn `npx vercel deploy --prod`. Đã đồng ý deploy nhưng **chưa chốt số phiên bản thì chưa được deploy** (chỉ đẩy lên Git).

> **Nguồn dữ liệu ưu tiên TRÊN MẠNG:** ảnh giải + RJ Sponsor + logo lấy từ **Google Drive** qua bộ kết nối (không phụ thuộc thư mục trên một máy). Đọc `references/online-sources.md` để có mã thư mục Drive + cách lấy. Máy chạy skill cần: bộ kết nối Google Drive đã kết nối + Chrome + tài khoản Vercel đã được Tổng giám đốc thêm vào dự án trang đối tác. Nếu máy có thư mục RJ trên máy (đồng bộ Drive for Desktop) thì dùng thư mục trên máy cho nhanh.

Skill này gói quy trình đã được kiểm chứng để biến một đề bài ngắn ("làm hồ sơ cho nhãn X, tài trợ tên giải Y, Z tiền, các giải còn lại 50tr + sản phẩm") thành một **trang hồ sơ tài trợ hoàn chỉnh, đúng thương hiệu khách, deploy sẵn đường dẫn bí mật** để gửi nhà tài trợ (NTT).

Triết lý: mỗi hồ sơ tài trợ là một **bộ trang cuộn dọc** (mỗi màn tràn màn hình, cuộn dừng đúng từng màn) sạch sẽ kiểu Lecka. Nội dung phải **đúng sản phẩm của khách** và **chỉ dùng số liệu/quyền lợi RJ kiểm chứng được** (không bịa).

> **BA ĐẦU RA BẮT BUỘC cho MỌI yêu cầu tạo hồ sơ tài trợ** (mặc định làm đủ, không cần hỏi):
> 1. **HTML trên mạng** — bản dựng đặt sẵn vào mã đường dẫn bí mật, rồi **bàn giao `deploy-git-to-vercel`** để lên `partner.racejungle.com/<slug>` (Bước 5). Khi Giám đốc hỏi "link" là hỏi ĐƯỜNG DẪN TRÊN MẠNG đã deploy — chưa deploy thì nói rõ là chưa có và xin chốt phiên bản ngay, không đưa đường dẫn tệp trên máy thay thế.
> 2. **PDF lưu máy** — bản in/gửi được, xuất dạng **ảnh phẳng** (Bước 7, theo `references/print-pdf.md`), lưu vào thư mục giải. Ảnh phải đúng chiều/nét/đúng ngữ cảnh trên mọi máy.
> 3. **KHUNG PROPOSAL dạng Markdown** — hồ sơ nguồn của nhãn, lưu tại `01 · Tiếp cận & Đề xuất/KHUNG PROPOSAL — <NHÃN> (<DANH VỊ>).md`. Ghi nguồn tìm hiểu, đề bài, danh vị, phạm vi giải, Give–Get, quyền lợi đã chọn, điểm chưa chốt, đường dẫn deploy và ngày cập nhật. Dùng khuôn mẫu `references/brand-brief-template.md`.

## Bước -1 — Tạo hồ sơ nhãn mới (BẮT BUỘC)
Nếu chưa có thư mục nhãn, tạo ngay:
```
RJ Sponsor/(20xx) <NHÃN>/
├── 01 · Tiếp cận & Đề xuất/
│   └── KHUNG PROPOSAL — <NHÃN> (<DANH VỊ>).md
└── _build/
```
Tạo tệp KHUNG từ `references/brand-brief-template.md` trước khi dựng. Cập nhật tệp này xuyên suốt quá trình; không để kết quả tìm hiểu và quyết định thương mại chỉ nằm trong bộ dựng/mã. Nếu đã có thẻ CRM hoặc KHUNG cũ, cập nhật tệp hiện có thay vì tạo bản trùng.

## Bước 0 — Chốt đề bài (tích quyền lợi TRƯỚC khi dựng)
Lấy từ người dùng (hoặc xác nhận nếu họ đã nói): **nhãn**, **giải/chuỗi áp dụng**, **danh vị** (TITLE / PRESENTING / DIAMOND / GOLD / SILVER / Đối tác sản phẩm theo ngành), **mức tài trợ** (tiền mặt + hiện vật), và **các quyền lợi áp dụng**. Mỗi quyền lợi đã chọn = **1 trang chi tiết**. Nếu đề bài chưa rõ quyền lợi, cho người dùng tích chọn từ `references/benefits-catalog.md` (dùng AskUserQuestion, gộp nhóm vì công cụ chỉ cho 2–4 lựa chọn/câu).

Một thương vụ có thể là **báo giá kép**: 1 giải TITLE (mức cao) + các giải còn lại ở danh vị "đối tác sản phẩm" (mức thấp + sản phẩm). Thể hiện rõ cả 2 mức ở ô báo giá.

**Gian hàng (booth) nhãn tự trả tiền** là giao dịch mua dịch vụ độc lập: ghi rõ giá gốc và giá ưu đãi **theo mỗi giải / mỗi gian**, số gian, số giải và tổng tiền; KHÔNG liệt kê trong danh sách quyền lợi Race Jungle trao lại cho nhãn, KHÔNG tính vào giá trị tài trợ (Giám đốc chốt 23/10/2026 ở PandaFit). Câu giá mơ hồ giữa "mỗi giải" và "cả gói" thì HỎI trước khi dựng — đã hiểu nhầm một lần ở PandaFit. Tiêu chuẩn gian hàng: 3×3 mét, khung sắt sơn tĩnh điện, 02 bàn 02 ghế, 01 đèn và ổ cắm, trán in theo bộ nhận diện giải.

Ghi toàn bộ đề bài đã chốt và quyền lợi đã chọn vào tệp KHUNG. Mục chưa có dữ liệu phải ghi `CHƯA CHỐT`; không tự điền giả định thành cam kết.

### CỔNG DUYỆT 1 — Chốt KHUNG Markdown (BẮT BUỘC, chưa duyệt thì KHÔNG dựng)
Hoàn thiện và gửi người dùng tệp `KHUNG PROPOSAL — <NHÃN> (<DANH VỊ>).md` để duyệt. Tệp phải thể hiện ít nhất: thông tin nhãn + nguồn, danh vị, phạm vi giải, đóng góp tiền/hiện vật, Give–Get, danh sách quyền lợi, số lượng/chỉ số nghiệm thu, điểm chưa chốt và giả định.

Chỉ chuyển sang gom ảnh/dựng sau khi người dùng xác nhận nội dung KHUNG. Nếu người dùng yêu cầu sửa, cập nhật chính tệp KHUNG rồi xin xác nhận lại. Không coi đề bài nằm trong cuộc trò chuyện hoặc bộ dựng là bản chốt.

## Bước 1 — Tìm hiểu nhãn bằng Chrome (BẮT BUỘC, không bịa)
Mở Chrome (thẻ mới: `tabs_context_mcp createIfEmpty:true` → `tabs_create_mcp`). Vào trang web chính thức của nhãn + Google. Lấy:
- **Sản phẩm/định vị thật** của nhãn (đọc `get_page_text`). Suy ra điểm thấu hiểu khớp với vận động viên chạy địa hình (phục hồi / dinh dưỡng / chống chấn thương / thiết bị…). KHÔNG gán nhầm ngành (ví dụ nhãn lót giày KHÔNG phải "dinh dưỡng").
- **Logo**: ưu tiên bản màu + bản trắng. Lấy đường dẫn logo (xem `references/logos-and-images.md` cách tải qua trình duyệt cùng nguồn gốc trang rồi nhúng base64, và cách gỡ nền trắng). Logo méo/nền sai là lỗi hay bị chê nhất.
- **Màu thương hiệu** → chọn tông giao diện: **tối/cao cấp** (nền xám than + màu nhấn vàng/đồng — hợp nhãn tài trợ tên giải cao cấp, thực phẩm bổ sung, phục hồi) hoặc **sáng/tươi** (nền trắng + xanh — hợp nông nghiệp, thực phẩm sạch). Logo trắng → nền tối; logo màu trên nền trắng → nền sáng.

Nếu nhãn đã có thư mục trong `RJ Sponsor/(20xx) <NHÃN>/` → đọc thẻ CRM + KHUNG + logo có sẵn trước khi tìm hiểu thêm.

Sau khi tìm hiểu, cập nhật tệp KHUNG với đường dẫn nguồn chính thức, ngày truy cập, sản phẩm/định vị đã kiểm chứng, màu thương hiệu, logo sử dụng và điểm thấu hiểu phù hợp với vận động viên. Không chỉ lưu kết quả trong `build_<nhãn>.py`.

## Bước 2 — Nạp dữ liệu chuẩn RJ
Đọc các tài liệu tham khảo (số liệu CHUẨN, không bịa):
- `references/credibility-stats.md` — bảng **12 số ấn tượng** + 3 huy hiệu (bắt buộc cho trang "Về Race Jungle").
- `references/race-calendar.md` — lịch chuỗi giải, ngày, cự ly, **điểm ITRA + hạng UTMB Index**, số vận động viên, logo từng giải.
- `references/benefits-catalog.md` — danh mục quyền lợi (TITLE so với DIAMOND so với Đối tác sản phẩm) để chọn & viết trang chi tiết.
- `references/rules.md` — quy tắc bắt buộc (không bịa, mỗi báo giá 1 nhãn hàng, quy ước số, liên hệ, các lỗi phải tránh — gồm đồng nhất bề rộng các màn).

## Bước 3 — Gom bộ ảnh + logo đối tác
**Ảnh nội dung (ảnh đầu trang/cảnh quan/hoạt động):** chọn ảnh ĐÚNG NGỮ CẢNH từng trang, lấy từ **thư mục "ảnh chọn"/"…chon loc"/Highlight** của giải trên Kho Ảnh; **cắt bỏ dải đầu/chân ảnh** để sạch logo lạ bằng `scripts/crop_images.py <assets.json> <key>`; logo trên ảnh đầu trang chọn biến thể theo độ sáng nền (`HERO_LOGO_DARK`), KHÔNG tự cắt logo RJ mà dùng tệp logo chuẩn. Chi tiết: **`references/image-rules.md`**. Sau khi cắt, xuất bảng ảnh ghép rồi tự xem lại TRƯỚC khi dựng.

**ẢNH TRANG ĐẦU (`HERO_IMG`) — LUẬT CỨNG (Giám đốc chốt 23/10/2026):**
- Chỉ dùng ảnh **toàn cảnh thiên nhiên hùng vĩ, KHÔNG CÓ NGƯỜI**.
- **CẤM khoá `q_hero`** (vận động viên đội mũ rộng vành, số báo danh 1291, đường mòn rừng sương) ở MỌI trang. Khi chép `assets.json` từ bộ dựng nhãn khác (TTC Energy, Cozy, Market 4P's…) phải **XOÁ hẳn khoá này** khỏi `assets.json` mới (`A.pop("q_hero", None)` rồi ghi lại) — Giám đốc chốt 23/10/2026 không để ảnh này nằm trong bất kỳ bộ ảnh nào.
- Mặc định `HERO_IMG = "q_hg_nhoque"` (hẻm Tu Sản, sông Nho Quế), `FOCUS = {"q_hg_nhoque": "50% 55%"}` — Giám đốc thay thác Bản Giốc bằng ảnh này ở PandaFit 23/10/2026. Thay thế: `q_fsp_summit` (dãy núi Fansipan bình minh); `q_bangioc` (thác Bản Giốc) chỉ dùng khi Giám đốc chọn. Khoá `hero` của khuôn gốc là ảnh đám đông xuất phát — cũng KHÔNG dùng cho trang đầu.
- Sau khi dựng, chạy `grep -c 'HERO_IMG *= *"q_hero"' build_<nhãn>.py` phải ra 0, kiểm `"q_hero" not in json.load(open("assets.json"))`, và kiểm bằng mắt trang 01 ở cả máy tính lẫn điện thoại.

Lập bảng ảnh theo từng trang trong mục **Tài nguyên ảnh / Kế hoạch ảnh** (đúng tên mục trong khuôn mẫu) của tệp KHUNG: số trang, nội dung, khoá ảnh, nguồn, ảnh thật hay ảnh tạo mới, lý do phù hợp. Không dùng một ảnh “đẹp chung chung” thay cho ngữ cảnh của quyền lợi.

### Khi kho ảnh không phù hợp
- Tìm thêm trong thư mục ảnh chọn/Highlight/Nghiệm thu NTT trước.
- Nếu vẫn không có ảnh đúng ngữ cảnh, đề xuất tạo hình mới bằng công cụ tạo ảnh; nói rõ đây là ảnh minh hoạ/ảnh dựng, không phải ảnh nghiệm thu thật.
- Với giao diện tiếp thị như trang Facebook, CRM/Zalo, trang web/đơn hàng, mã giảm giá hoặc bảng theo dõi, ưu tiên dựng ảnh mô phỏng riêng thay vì dùng ảnh đường mòn không liên quan.
- Không đưa số liệu bán hàng, doanh thu, đơn hàng hoặc tương tác cụ thể vào ảnh dựng nếu chưa được kiểm chứng; dùng mô tả định tính như “hàng trăm lượt thích”, “nhiều bình luận”, “luồng đơn hàng lớn”.

### CỔNG DUYỆT 2 — Chốt ảnh (BẮT BUỘC, chưa duyệt thì KHÔNG dựng)
Sau khi gom/cắt/tạo ảnh, xuất **một bảng ảnh ghép đầy đủ** có nhãn `page/asset_key` cho ảnh đầu trang, ảnh cảnh quan và toàn bộ trang quyền lợi. Gửi bảng ảnh ghép cho người dùng duyệt trước khi chạy bộ dựng. **Ảnh trang đầu phải được Giám đốc nhìn thấy và duyệt riêng** — không gộp lặng lẽ vào bảng ảnh ghép.

Kiểm từng ảnh theo 5 tiêu chí: (1) đúng hoạt động/ngữ cảnh, (2) đúng giải/địa danh khi cần, (3) không có logo đối thủ hoặc hình mờ sót, (4) đúng chiều và đủ nét, (5) cắt phù hợp với khung trang. Ảnh tạo mới phải kiểm thêm tay/mặt/chữ/logo và tránh số liệu giả.

Nếu người dùng yêu cầu thay ảnh, cập nhật ảnh + bảng ảnh ghép và xin duyệt lại các ảnh bị ảnh hưởng. Chỉ dựng HTML/PDF sau khi người dùng xác nhận bảng ảnh ghép.

**Logo hệ sinh thái đối tác (3 trang Khối B):** chạy `scripts/partner_logos.py <assets/partners> <assets.json>` để nhúng logo từ trang đối tác (`public/assets/partners/*.png`) thành khoá `p_<stem>` + `t_<stem>` (nhãn hiệu) + in sẵn `PARTNER_GROUPS`. Nguồn + làm mới: `references/online-sources.md`.

Lấy ảnh giải từ **Drive** (mã thư mục theo `references/online-sources.md`): `search_files` liệt kê ảnh trong thư mục con của giải → `download_file_content` 8–12 ảnh đẹp về tệp tạm → chạy `scripts/build_assets.py` (trỏ PHOTOS vào tệp đã tải) để xuất `assets.json` (ảnh nhúng base64, hiển thị chắc chắn trên điện thoại) + logo 4 giải + logo RJ. Ảnh sản phẩm của nhãn: tham chiếu đường dẫn `referrerpolicy="no-referrer"` + ảnh dự phòng khi lỗi tải (onerror) (xem `references/logos-and-images.md`). (Nếu có kho ảnh trên máy đã đồng bộ, có thể trỏ thẳng đường dẫn trên máy cho nhanh.)

## Bước 4 — Dựng bộ trang (KHUNG v3.1 — trộn trang đối tác vào hồ sơ của nhãn)
Chép `assets/build_template.py` thành `(20xx) <NHÃN>/_build/build_<nhãn>.py`, CHỈ sửa **CONFIG NHÃN** (đầu tệp) + `PARTNER_GROUPS`/`BENEFITS`. Dữ liệu chuẩn RJ (STATS, PORTFOLIO, TRADEMARKS, CALM, PROC, phần đầu trang `RJT`) đã cài sẵn = GIỐNG trang đối tác, dùng chung mọi nhãn — không sửa trừ khi trang đối tác đổi. Nếu dựng từ bộ dựng của một nhãn khác (ví dụ chép `build_cozy.py`) thì vẫn PHẢI áp đủ các vá dưới đây — bộ dựng cũ không có.

**NGAY SAU KHI CHÉP, vá CSS thẻ giải (lỗi số 4 và số 6 — khuôn còn lỗi):**
- Trong hai khối `@media` màn hình, đổi `.racegrid{{grid-template-columns:repeat(2,1fr)}}` thành `.racegrid,.racegrid.r3,.racegrid.r2{{grid-template-columns:repeat(2,1fr)}}`
- và ` .racegrid{{grid-template-columns:minmax(0,1fr);gap:14px;width:auto}}` thành ` .racegrid,.racegrid.r3,.racegrid.r2,.racegrid.r1{{grid-template-columns:minmax(0,1fr);gap:14px;width:auto;max-width:none}}`
- Trong khối `@media print`, sau `.racegrid{{grid-template-columns:repeat(4,1fr)!important}}` thêm `.racegrid.r3{{grid-template-columns:repeat(3,1fr)!important}}.racegrid.r2{{grid-template-columns:repeat(2,1fr)!important}}` — thiếu thì bản PDF ba giải chỉ phủ ba phần tư bề ngang, chừa một cột trống.
- `.rcard .head span{{... font-family:'Be Vietnam Pro'}}` thêm `,sans-serif` (thiếu thì chữ "người" rơi về phông có chân).
- **Thẻ giải hai dòng (lỗi số 6):** `.rcard .badge2{{display:inline-block;` → `.rcard .badge2{{display:table;`, và trong `.rcard .rlogo{{...}}` đổi `display:inline-flex;` → `display:flex;width:fit-content;`. Dòng trên là nhãn tháng, dòng dưới là logo giải.

**THIẾT KẾ (bắt buộc):** nền tối, chữ sáng. `ACCENT` = màu logo nhãn (phóng ra dải màu chuyển/màu nhấn), `ACCENT_RGB` = RGB của nó. Nếu màu logo nhãn trùng hoặc gần cam Race Jungle thì lấy màu phụ của nhãn (ví dụ màu bao bì) và làm sáng cho đọc được trên nền tối. Màu RJ (cam `--rj`) chấm RẤT ÍT (gạch trước dòng chữ nhỏ trên tiêu đề + 1 ô số liệu). Ô logo nền trắng có viền + đổ bóng trong để logo tối/sáng đều rõ.

**Cấu trúc v3.1** (chi tiết: `references/proposal-structure-v3.md`):
- **A** — 01 Trang đầu (ảnh **toàn cảnh thiên nhiên hùng vĩ, không có người**, `HERO_IMG`, mặc định `q_hg_nhoque` — CẤM `q_hero`).
- **B (năng lực RJ, GIỐNG trang đối tác)** — 02 Hệ sinh thái (12 ô, ô nhấn to) · 03 Sân khấu thiên nhiên (4 ảnh chủ đề Kho Ảnh) · 04 **Lịch sử tổ chức** (danh sách 12 giải đã tổ chức) · 05 **Nhãn hiệu & SHTT** (logo `t_<stem>` + số bằng THẬT) · 06-07-08 **Đối tác ×3** (logo `p_<stem>`) · 09 **An tâm & Quy trình** (6 thẻ + 6 bước) · 10 Đề xuất tài trợ mùa giải.
- **C (riêng nhãn)** — 11 **Giới thiệu nhãn** (công thức: Sản phẩm → Đánh giá RJ → Điểm phù hợp → Vì sao vận động viên/khán giả quan tâm → Kết luận) · 12 **Vì sao hợp tác** (CỘNG HƯỞNG: điểm mạnh cộng hưởng → sự kiện gây ấn tượng mạnh → bệ phóng chiến dịch; CHƯA nói ai làm gì) · 13 **Danh vị** (hiển thị LỚN) · 14 **Give-Get** (tóm tắt gói + RJ mang lại + thời lượng). Khi thương vụ có lịch giao hàng hoặc lịch sự kiện riêng (ví dụ tài trợ thực phẩm giao trước ngày đua), chèn thêm trang lịch giao hàng và lịch trình từng giải sau Give-Get, tô nổi các mốc có nhãn.
- **D** — 15+ **Hoạt động** (mỗi quyền lợi 1 trang; ảnh Kho Ảnh đúng ngữ cảnh; trang album nhúng `yt:<id>`, mặc định `yt:MVwvakoghkk`).
- **E** — Tuyên ngôn "Cùng nhau, mỗi ngọn núi là một cột mốc" + nút kêu gọi + cam kết · **Liên hệ CHỈ MỘT đầu mối: Mr Đặng Đức — Giám đốc** (luật Giám đốc chốt 12/10/2026, thay luật hai đầu mối cũ). Hoài Dương và Tuyền Kim đã nghỉ từ 23/07/2026, KHÔNG để tên họ trong bất kỳ hồ sơ nào.

**Logo:** chạy `scripts/partner_logos.py <public/assets/partners> <assets.json>` → nhúng `p_<stem>` (đối tác) + `t_<stem>` (nhãn hiệu, tự lấy từ ../trademarks) + in sẵn `PARTNER_GROUPS`. KIỂM bằng Chrome (mã đường dẫn chặn máy tìm kiếm) TRƯỚC khi deploy: logo không vỡ/méo/tràn/sát mép. Dựng xong chép HTML vào mã đường dẫn ở Bước 5.

## Bước 5 — Đặt vào mã đường dẫn + BÀN GIAO cho `deploy-git-to-vercel` (kết thúc phần web)
1. **Mã đường dẫn bí mật**: `rj-<năm>-<nhãn>-<6 số ngẫu nhiên>` (ví dụ `rj-2027-codeage-uthg-661024`). Nhãn đã có mã đường dẫn thì GIỮ NGUYÊN mã cũ khi cập nhật. Chép HTML đã dựng vào:
   `…/RJ Sponsor/_Partner Web (partner.racejungle.com)/public/rj-<năm>-<nhãn>-<slug>/index.html`
2. HTML **phải có** `<meta name="robots" content="noindex, nofollow">`. Tự chứa đủ, không cần tệp ngoài: ảnh sự kiện base64; ảnh sản phẩm qua đường dẫn không gửi nguồn giới thiệu (no-referrer); phông chữ Google (Anton + Be Vietnam Pro) qua `<link>`.
3. **Bàn giao `deploy-git-to-vercel`** với: đường dẫn thư mục vừa tạo · kho `racejungle/rj-partner-web` · dự án Vercel `partner` · danh sách thay đổi · dung lượng `index.html` · đề xuất số phiên bản **theo nhãn** `<nhãn>-vN.M` (mỗi nhãn một dãy số riêng — Giám đốc chốt 23/10/2026; dấu Git `<nhãn>-vN.M`, mục `## <Nhãn> vN.M — YYYY-MM-DD` trong `CHANGELOG.md`).
4. `deploy-git-to-vercel` lo: Tổng giám đốc soát trên máy (mở tệp trên máy, chụp màn hình máy tính + điện thoại) → Tổng giám đốc chốt phiên bản → lưu + gắn thẻ + đẩy lên → kiểm đường dẫn đã chạy thật. Cửa sổ lệnh máy ảo không có khoá GitHub: `git push` phải chạy trên chính máy Mac (Desktop Commander), và git trong thư mục đã nối cần quyền xoá tệp khoá.
5. Sau khi `deploy-git-to-vercel` báo xong, cập nhật **đường dẫn đang chạy + ngày deploy + phiên bản** vào tệp KHUNG của nhãn.

⚠️ Hồ sơ tài trợ nặng base64 (đo 03/08: trang chủ đối tác 23.8 MB, 1 hồ sơ ~25 MB/lượt). Luôn báo dung lượng khi bàn giao — liên quan rủi ro băng thông gói Vercel Hobby.

## Bước 5b — ĐỌC KẾT QUẢ TỰ KIỂM TRA của bộ dựng (v6.4 trở lên)
Từ v6.4 bộ dựng **tự soi và DỪNG** nếu bản dựng có lỗi — trước đó nó luôn in `slides: N | KB: M` và thoát bình thường kể cả khi `assets.json` rỗng hoàn toàn.

Nó bắt các lỗi sau và **không ghi tệp**:
- thiếu khoá ảnh trong `assets.json` (liệt kê từng khoá kèm trang nào dùng);
- thiếu logo nhãn;
- `PARTNER_GROUPS` rỗng → ba màn đối tác sẽ in ra dòng `[CHƯA ĐIỀN LOGO...]`;
- bản dựng còn ô ảnh rỗng (`src=""`);
- **còn sót tên nhãn mẫu** (Garmin, "Beat yesterday.", Forerunner, Fenix, mã màu `#009CDE`, FUJILUX…) trong hồ sơ của nhãn khác — chỉ dò trong phần CHỮ hiển thị, không dò chuỗi base64. Khi dựng từ bộ dựng nhãn khác, thêm tên nhãn gốc đó vào `BRAND_SAMPLE_WORDS`;
- `TITLE_RACE_KEY` trỏ vào giải không có trong `RACES`.

Và cảnh báo (vẫn ghi tệp) khi: **ảnh bị cắt quá 30 phần trăm trên điện thoại** (kèm gợi ý điểm neo `FOCUS`) · danh vị có chữ TITLE mà chưa đặt `TITLE_RACE_KEY` · `OFFER_COLS` rỗng · còn dấu "~" hoặc "≈" · còn chữ "CHƯA CHỐT" (với khách thì viết "công bố sau") · đoạn mô tả một trang quyền lợi dài quá 420 ký tự (bản in ép cứng 900 pixel nên dễ bị cắt).

Muốn ghi tệp dù còn lỗi: `RJ_BO_QUA_KIEM_TRA=1 python3 build_<nhãn>.py`. Chỉ dùng khi biết rõ mình đang làm gì.

## Bước 5c — SOI ẢNH VÀ BỐ CỤC TRÊN ĐIỆN THOẠI (bắt buộc)
```
python3 scripts/mobile_check.py assets.json _build/build_<nhãn>.py --out kiem_tra_dien_thoai.png
```
Xuất bảng soi: mỗi ảnh hai ô — bên TRÁI ảnh gốc phủ **ĐỎ** phần bị cắt kèm khung xanh phần giữ lại, bên PHẢI đúng cái điện thoại hiển thị. **Còn dưới 70 phần trăm là phải xử lý**: đặt điểm neo `FOCUS`, cắt lại ảnh gốc cho chủ thể vào giữa, hoặc đổi ảnh khác. Riêng ảnh trang đầu là nền tràn toàn màn hình dọc nên trên điện thoại luôn chỉ còn khoảng một phần tư bề ngang — với ảnh toàn cảnh không người thì chấp nhận được, chỉ cần soi bằng mắt rằng phần giữa vẫn là cảnh đẹp.

**Đo thêm màn "Ba giải / mùa giải" bằng máy (v6.4.6):** mở bản dựng ở cửa sổ 390, 510, 800 và 1440 pixel, đọc `getComputedStyle(document.querySelector('.racegrid')).gridTemplateColumns` và đếm phần tử con nào có cạnh phải vượt cạnh phải của `.rcard`. ĐẠT = 390 và 510 chỉ MỘT cột, 800 tối đa hai cột, 0 phần tử tràn, `scrollWidth` bằng bề rộng cửa sổ, và nhãn tháng với logo giải nằm trên hai dòng khác nhau (cạnh dưới nhãn tháng ≤ cạnh trên logo). Cấm canh bằng mắt. Mở thêm trang 10 của bản PDF: số thẻ giải trên một hàng phải bằng số giải.

Đây là **cùng loại lỗi** mà skill `sky-thiet-ke-poster-mang-xa-hoi` đã ra luật riêng (mục 3b giữ trọn người, mục 3c đo bằng máy). Số đo và cách xử lý ảnh ở `references/image-rules.md` mục 4.

## Bước 6 — Xuất PDF để in ấn (khi Tổng giám đốc cần bản gửi/in)
Theo `references/print-pdf.md`: **luôn dùng quy trình 2 bước ảnh phẳng** (Chrome in `/tmp/_raw.pdf` → `pdftoppm` chuyển thành ảnh 170 điểm ảnh mỗi inch → `img2pdf` ghép lại). KHÔNG giao thẳng PDF do Chrome in ra vì Apple Preview lật ngược ảnh. Xong tự xem KIỂM vài trang có ảnh (đúng chiều/nét/đúng ngữ cảnh) trước khi giao. Chép PDF vào thư mục giải với tên gửi khách. Đây **không** phải deploy — vẫn thuộc skill này.

## Lỗi PHẢI tránh (đã bị chê nhiều lần)
1. **Thiết kế lộn xộn** → bố cục sạch, nhất quán như Lecka.
2. **Ảnh/định vị sai ngành sản phẩm của khách** → chỉ dùng ảnh & câu chữ đúng sản phẩm thật của nhãn; không bịa số, không gán nhầm ngành. Khi không chắc → hỏi hoặc bỏ. Khi hai ảnh bao bì ghi khối lượng/quy cách khác nhau thì KHÔNG ghi con số lên bộ trang, ghi vào KHUNG để hỏi nhãn.
3. **Bố cục màn KHÔNG đồng nhất bề rộng** (đã bị chê ở Kizuna Ekiden) → **CẢ TRANG CHỈ MỘT BỀ RỘNG NỘI DUNG**. Lớp thật trong bộ dựng tên là **`.fullwrap`** (`width:100%; max-width:1180px; margin:0 auto`) nằm trong `section{padding:64px 7vw}` — các bản tài liệu trước ghi nhầm là `.wrap` với `min(--max, calc(100% - 40px))`, cơ chế đó KHÔNG hề tồn tại trong mã. TUYỆT ĐỐI:
   - Mọi màn, kể cả trang quyền lợi có ảnh (`.row`), trang tuyên ngôn (`.manif`) và cụm logo màn mở đầu (`.toplogos`), đều phải nằm TRONG `.fullwrap`. Màn nền màu thì cho NỀN tràn mép nhưng **NỘI DUNG vẫn trong `.fullwrap`**.
   - Bảng: đặt trong khung `overflow:auto`; **KHÔNG dùng `position:sticky` cho `<th>` khi nằm trong khung cuộn** (gây khoảng trắng + đè hàng đầu — lỗi Kizuna). Hàng tiêu đề để tĩnh ở đỉnh bảng.
   - Khối ảnh **GIỮ** bo góc 14–16 pixel + viền 1 pixel + đổ bóng (Tổng giám đốc chốt 11/09/2026). Luật này chỉ nói về BỀ RỘNG.

   **⚠️ CÁCH KIỂM CŨ LÀ SAI — đây là lý do lỗi lọt qua hàng chục lần nâng cấp.** Đo `getBoundingClientRect().width` của các thẻ `<section>` thì LUÔN bằng nhau (mọi màn đều rộng 100% cửa sổ), kể cả khi nội dung bên trong lệch 471 pixel. Phải đo khung **bên trong**, và phải đo ở cửa sổ **rộng hơn 1.372 pixel** — dưới ngưỡng đó lỗi không lộ. Đoạn mã đo đúng nằm ở cuối `references/rules.md`. Đạt = số bề rộng khác nhau bằng 1 VÀ số lề trái khác nhau bằng 1.
4. **Thẻ giải bị ép nhiều cột và tràn mép trên điện thoại** (Giám đốc bắt ở PandaFit 23/10/2026, đã nhắc từ trước; gặp lại ở Market 4P's cùng ngày vì bộ dựng chép từ Cozy). Nguyên nhân: `.racegrid.r3{grid-template-columns:repeat(3,1fr)}` có độ ưu tiên cao hơn `.racegrid{...}` trong `@media(max-width:900px)` và `@media(max-width:640px)`, nên luật điện thoại KHÔNG BAO GIỜ thắng khi có 2 hoặc 3 giải. Cách sửa: luật điện thoại phải viết kèm cả `.racegrid.r3,.racegrid.r2,.racegrid.r1` (xem Bước 4). Lỗi anh em ở bản IN: `@media print` ép `.racegrid` 4 cột nên ba giải chừa một cột trống — vá theo Bước 4. Kiểm bằng máy ở Bước 5c. Khuôn `assets/build_template.py` vẫn còn hai lỗi này cho tới khi được sửa tận gốc — mỗi bộ dựng mới PHẢI tự vá.
5. **Ảnh trang đầu có người** (Giám đốc bác ở Market 4P's 23/10/2026). Trang đầu là ấn tượng đầu tiên của nhà tài trợ: chỉ dùng toàn cảnh thiên nhiên không người. **Khoá `q_hero` bị cấm vĩnh viễn và phải xoá khỏi `assets.json`** (vận động viên đội mũ, số báo danh 1291). Mặc định `q_hg_nhoque`. Xem Bước 3.
6. **Nhãn tháng tổ chức và logo giải dính chung một dòng, logo đè lên nhãn tháng** (Giám đốc nhắc hơn một lần; chốt tách hai dòng ở PandaFit 23/10/2026). Cách sửa: Bước 4. Kiểm ở Bước 5c.
7. **Giá gian hàng "mỗi giải" bị hiểu thành "cả gói"**, hoặc gian hàng bị liệt kê như quyền lợi tài trợ (PandaFit 23/10/2026). Cách tránh: Bước 0.

Chi tiết kỹ thuật bộ dựng (hàm phụ, CSS, điện thoại, logo trắng, ô báo giá) nằm trong `assets/build_template.py` và `references/`. Đọc tài liệu tham khảo tương ứng ngay trước khi làm bước đó.