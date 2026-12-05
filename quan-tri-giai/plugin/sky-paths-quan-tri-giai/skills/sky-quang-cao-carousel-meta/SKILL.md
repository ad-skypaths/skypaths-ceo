---
name: sky-quang-cao-carousel-meta
description: 'Dựng một quảng cáo CAROUSEL trên Meta (Facebook + Instagram) cho một giải Race Jungle, từ một album ảnh làm các thẻ — tự dựng thẻ kiểu poster (ảnh + chữ nung theo NGÔN NGỮ thị trường), đưa ảnh lên mạng công khai, tạo nhóm quảng cáo + quảng cáo carousel ở trạng thái PAUSED để Giám đốc soát trước khi bật. Dùng skill này khi người dùng muốn "làm ad carousel", "quảng cáo nhiều ảnh/album", "carousel Meta cho giải X", "thêm card vào carousel", hoặc mô tả một chiến dịch nhiều ảnh trượt. Skill tự hỏi 5 điều nếu thiếu: (1) album ảnh hoặc chủ đề thẻ, (2) thị trường, (3) tập khách, (4) ngân sách mỗi ngày, (5) mục tiêu (bấm vào web / nhắn tin / tương tác trang). LUÔN tạo ở trạng thái PAUSED, xuất bản xem trước quảng cáo, CHỜ Giám đốc duyệt rồi mới bật.'
license: Độc quyền — nội bộ Race Jungle
---

# sky-quang-cao-carousel-meta — Dựng carousel Meta cho giải RJ (tạo ở trạng thái PAUSED, Giám đốc duyệt mới bật)

Skill này gói lại quy trình đã chạy thật cho UTCB (tài khoản Meta …9097 = `688640940739097`, tiền tệ **VND**).
Kết nối Meta Ads dùng qua MCP `ads_*`. Ảnh đưa lên mạng qua kho tĩnh GitHub → Vercel (đường dẫn công khai) vì
bộ kết nối Meta KHÔNG có công cụ tải ảnh lên — thẻ carousel phải là đường dẫn công khai.

## BƯỚC 0 — Đọc câu lệnh, chỉ HỎI phần còn thiếu
Nếu câu lệnh tạo task đã có đủ 5 tham số dưới đây thì BỎ QUA hỏi, chạy luôn. Thiếu cái nào hỏi cái đó
(dùng 1 lượt AskUserQuestion gộp các câu còn thiếu):

1. **Album ảnh / chủ đề thẻ** — hỏi: ảnh lấy từ đâu?
   (a) Kho ảnh RJ trên Drive hoặc trên máy (tra [[reference-rj-photo-index]] trước khi chọn),
   (b) Giám đốc tự cung cấp (đường dẫn hoặc tải lên),
   (c) Giám đốc nêu CHỦ ĐỀ (ví dụ "thôn quê bình yên", "khắc nghiệt", "về đích cảm xúc", "KOL") → tự chọn từ Kho ảnh giải đó.
   Gợi ý số thẻ: 6–10 (Meta cho 2–10). Thẻ đầu là ảnh HÚT MẮT nhất (thường mặt KOL hoặc khoảnh khắc, không để ảnh flycam trống ở đầu).
2. **Thị trường** — VN / HK / SG / TW / JP / KR / TH… (xem `reference/market_map.md`). Quyết định: vùng nhắm, NGÔN NGỮ thẻ + lời quảng cáo, `?lang=` của landing page, và cảnh báo nước bị chặn API (SG=SINGAPORE_UNIVERSAL, TW=TAIWAN_UNIVERSAL → phải tạo trong giao diện Ads Manager, bộ kết nối không đặt được).
3. **Tập khách** — Advantage+ (rộng, chỉ khoá vùng — mặc định khuyến nghị) · tập khách tương tự 1% từ người tương tác trang (tra tập khách tuỳ chỉnh theo tương tác rồi tập khách tương tự, xem market_map) · Tiếp thị lại (người vào trang web 180 ngày + người tương tác trang) · Sở thích (phải lấy mã định danh thật qua tìm kiếm nhắm chọn, KHÔNG bịa mã).
4. **Ngân sách mỗi ngày** — nhập bằng ĐỒNG (VND, không có xu). Tối thiểu ~26.411₫/ngày. $10≈250.000₫.
5. **Mục tiêu** →
   - **Bấm vào web**: mục tiêu `OUTCOME_TRAFFIC`, tối ưu `LINK_CLICKS` (hoặc `LANDING_PAGE_VIEWS` nếu muốn lọc người thật vào landing page), đích đến WEBSITE, nút kêu gọi `SIGN_UP`/`LEARN_MORE`, đường dẫn = landing page `?lang=<market>`.
   - **Bấm vào nhắn tin**: mục tiêu `OUTCOME_ENGAGEMENT`/nhắn tin, tối ưu `CONVERSATIONS`, đích đến `MESSENGER`, `promoted_object.page_id`, nút kêu gọi `MESSAGE_PAGE`, đường dẫn `https://m.me/<page-username>`. (Lưu ý: tập khách quá nhỏ sẽ không được phân phối.)
   - **Tương tác trang**: mục tiêu `OUTCOME_ENGAGEMENT`, tối ưu `POST_ENGAGEMENT`, nút kêu gọi `LIKE_PAGE` hoặc không có nút kêu gọi.

## YÊU CẦU BẮT BUỘC VỀ NỘI DUNG (Giám đốc chốt)
- **Chữ nung trên MỖI thẻ = đúng NGÔN NGỮ thị trường** (VN→tiếng Việt, JP→日本語, TH→ไทย, TW/HK→繁中, SG→EN…). KHÔNG dùng nút kêu gọi dạng viên thuốc trên thẻ (carousel đã có nút riêng) — chỉ dòng nhỏ phía trên + tiêu đề + 1 dòng phụ.
- **Chú thích dưới mỗi thẻ (tên và mô tả của thẻ con): NGẮN, kêu gọi hành động thật mạnh** (vài chữ, thúc hành động). Có thể để trống nếu thẻ đã nung đủ ý.
- **Lời quảng cáo chung (message): ĐẦY ĐỦ, hấp dẫn, kêu gọi mạnh** — mở bằng câu móc cảm xúc, chốt bằng lời mời đăng ký + thúc giục không dựa vào giá (suất, hạn), KHÔNG nhắc giảm giá (để landing page chốt giảm giá). KHÔNG so sánh "treadmill/máy chạy bộ" (Giám đốc cấm).
- Cự ly nếu nêu phải **liệt kê đủ đúng giải** (xem [[feedback-rj-race-distances]]): UTCB 160/100/70/42/25/10; CPJP 100/75/42/25/10; UTHG 125/75/55/42/25/6. Chỉ iTRA & UTMB Index, KHÔNG Running Stones.

## BƯỚC 1 — Dựng thẻ poster
Dùng `reference/build_carousel.py` (bản rút gọn của bộ dựng UTCB): cắt lấp đầy 1:1 1080×1080, dải chuyển màu ở đáy,
Lato-Black (chữ Latinh) / Noto Sans CJK Bold chỉ số TC=3 (繁中) / Noto Sans Thai (nếu có) — chọn phông theo ngôn ngữ.
Ảnh KOL có dấu bản quyền CH-Alpha → cắt đáy 9% (chalpha=True). Ảnh flycam đã có logo giải sẵn → không dán thêm.
Xuất `car01..carN.jpg`, chép sang Downloads để tải lên.

## BƯỚC 2 — Đưa ảnh lên mạng công khai → BÀN GIAO `deploy-git-to-vercel`
> Từ 03/08/2026: **không tự tải lên, lưu, deploy nữa.** Việc đưa ảnh lên bản chạy thật do skill **`deploy-git-to-vercel`** làm (3 cổng: Giám đốc soát trên máy → chốt phiên bản `vN.M` → đẩy lên Git).

Bàn giao cho `deploy-git-to-vercel`: đường dẫn các tệp `car01..carN.jpg` · đích `ads/<race>/` trong kho tĩnh của giải (UTCB/UTHG: `racejungle/ultratrail`, CPJP/CTJP: `racejungle/junglepaths`, FSP: `racejungle/skypaths` — tra `deploy-git-to-vercel/references/targets.md`) · đề xuất phiên bản.

Đường dẫn sau khi `deploy-git-to-vercel` xong: `https://<domain>/ads/<race>/carNN.jpg`. Chỉ tạo quảng cáo SAU khi `deploy-git-to-vercel` đã kiểm đường dẫn trả 200.

## BƯỚC 3 — Tạo quảng cáo carousel (PAUSED)
`ads_create_ad` với `creative.object_story_spec.link_data`:
- `page_id` = trang CỦA GIẢI (market_map), `instagram_user_id` = mã IG Business ID của giải (lấy ở Business Suite → Instagram accounts → mã dạng 1784…; mã công khai trên instagram.com KHÔNG dùng được).
- `message` = lời quảng cáo chung. `name` = tiêu đề. `multi_share_end_card=true`.
- `child_attachments[]` = mỗi thẻ `{picture:"<URL>", link:"<landing ?lang=..&utm_content=..>", name:"caption ngắn", description:"CTA ngắn"}`.
- `call_to_action` theo mục tiêu.
Trước đó tạo nhóm quảng cáo `ads_create_ad_set` (tính tiền theo IMPRESSIONS; tối ưu theo mục tiêu; `daily_budget` VND;
`publisher_platforms:["facebook","instagram"]` — CẮT audience_network; nhắm chọn theo tập khách đã chọn;
TH bắt giới hạn tuổi cứng ≥20 → `targeting_automation.advantage_audience:0` + age_min≥25).

## BƯỚC 4 — Soát và bật
`ads_get_ad_preview` (MOBILE_FEED_STANDARD + INSTAGRAM_STANDARD) → gửi Giám đốc đường dẫn xem trước + bảng thẻ.
**KHÔNG bật.** Chờ Giám đốc duyệt. Khi Giám đốc đồng ý: `ads_activate_entity` chiến dịch → nhóm quảng cáo → quảng cáo (từ trên xuống).

## BẪY ĐÃ GẶP (nhớ để khỏi lặp)
- Đổi `daily_budget` giữa ngày → Meta tự tạm dừng nhóm quảng cáo → phải `ads_activate_entity` lại.
- Mẫu quảng cáo (creative) của Meta KHÔNG SỬA ĐƯỢC — muốn sửa thì tạo mẫu quảng cáo hoặc quảng cáo mới, lưu trữ hoặc tạm dừng quảng cáo cũ.
- Thẻ carousel nên 1:1 (4:5 bị cắt cụt chữ ở đáy).
- Ảnh mới lưu chưa lên ngay → luôn kiểm trả 200 trước khi tạo quảng cáo, lỗi 404 = deploy chưa xong hoặc lần lưu bị hụt.
- Gọi tài khoản theo 4 SỐ CUỐI (…9097). Xem [[project-rj-intl-ads-utcb]] cho mã định danh đang dùng.

Liên quan: [[project-rj-intl-ads-utcb]] · [[reference-rj-chatbot-context]] (trang và Instagram từng giải) · [[reference-rj-photo-index]] · [[feedback-rj-race-distances]] · [[feedback-rj-no-utmb-stones]].
