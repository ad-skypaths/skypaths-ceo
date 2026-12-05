---
name: set-metaad-carousel
description: 'Dựng một quảng cáo CAROUSEL trên Meta (Facebook + Instagram) cho một giải Race Jungle, từ một album ảnh làm các card — tự render card kiểu poster (ảnh + chữ nung theo NGÔN NGỮ thị trường), host công khai, tạo ad set + carousel ad ở trạng thái PAUSED để CEO review trước khi bật. Dùng skill này khi người dùng muốn "làm ad carousel", "quảng cáo nhiều ảnh/album", "carousel Meta cho giải X", "thêm card vào carousel", hoặc mô tả một chiến dịch nhiều ảnh trượt. Skill tự hỏi 5 điều nếu thiếu: (1) album ảnh/chủ đề card, (2) thị trường, (3) audience, (4) ngân sách/ngày, (5) mục tiêu (click web / inbox / reaction page). LUÔN tạo PAUSED, xuất ad preview, CHỜ CEO duyệt rồi mới activate.'
license: Proprietary — Race Jungle internal
---

# set-metaad-carousel — Dựng carousel Meta cho giải RJ (tạo PAUSED, CEO duyệt mới bật)

Skill này gói lại quy trình đã chạy thật cho UTCB (tài khoản Meta …9097 = `688640940739097`, tiền tệ **VND**).
Kết nối Meta Ads dùng qua MCP `ads_*`. Ảnh host qua GitHub repo tĩnh → Vercel (public URL) vì
connector Meta KHÔNG có tool upload ảnh — carousel card phải là URL công khai.

## BƯỚC 0 — Đọc câu lệnh, chỉ HỎI phần còn thiếu
Nếu câu lệnh tạo task đã có đủ 5 tham số dưới đây thì BỎ QUA hỏi, chạy luôn. Thiếu cái nào hỏi cái đó
(dùng 1 lượt AskUserQuestion gộp các câu còn thiếu):

1. **Album ảnh / chủ đề card** — hỏi: ảnh lấy từ đâu?
   (a) Kho ảnh RJ trên Drive/máy (tra [[reference-rj-photo-index]] trước khi chọn),
   (b) CEO tự cung cấp (đường dẫn/upload),
   (c) CEO nêu CHỦ ĐỀ (vd "thôn quê bình yên", "khắc nghiệt", "về đích cảm xúc", "KOL") → tự chọn từ Kho ảnh giải đó.
   Gợi ý số card: 6–10 (Meta cho 2–10). Card đầu là ảnh HÚT MẮT nhất (thường mặt KOL/khoảnh khắc, không để flycam trống ở đầu).
2. **Thị trường** — VN / HK / SG / TW / JP / KR / TH… (xem `reference/market_map.md`). Quyết định: geo-target, NGÔN NGỮ card + copy, `?lang=` của landing, và cảnh báo nước bị chặn API (SG=SINGAPORE_UNIVERSAL, TW=TAIWAN_UNIVERSAL → phải tạo trong Ads Manager UI, connector không set được).
3. **Audience** — Advantage+ (broad, chỉ khoá vùng — mặc định khuyến nghị) · LAL 1% từ page-engaged (tra ECA→LAL, xem market_map) · Retarget (website-visitors 180d + page-engaged) · Interest (phải lấy ID thật qua targeting search, KHÔNG bịa ID).
4. **Ngân sách/ngày** — nhập bằng ĐỒNG (VND, không cents). Min ~26.411₫/ngày. $10≈250.000₫.
5. **Mục tiêu** →
   - **Click vào web**: objective `OUTCOME_TRAFFIC`, optimization `LINK_CLICKS` (hoặc `LANDING_PAGE_VIEWS` nếu muốn lọc người thật vào landing), destination WEBSITE, CTA `SIGN_UP`/`LEARN_MORE`, link = landing `?lang=<market>`.
   - **Click vào inbox**: objective `OUTCOME_ENGAGEMENT`/messaging, optimization `CONVERSATIONS`, destination `MESSENGER`, `promoted_object.page_id`, CTA `MESSAGE_PAGE`, link `https://m.me/<page-username>`. (Lưu ý: audience quá nhỏ sẽ 0 phân phối.)
   - **Reaction/tương tác page**: objective `OUTCOME_ENGAGEMENT`, optimization `POST_ENGAGEMENT`, CTA `LIKE_PAGE`/không CTA.

## YÊU CẦU BẮT BUỘC VỀ NỘI DUNG (CEO chốt)
- **Chữ nung trên MỖI card = đúng NGÔN NGỮ thị trường** (VN→tiếng Việt, JP→日本語, TH→ไทย, TW/HK→繁中, SG→EN…). KHÔNG dùng CTA pill trên card (carousel đã có nút riêng) — chỉ eyebrow + headline + 1 dòng phụ.
- **Caption dưới mỗi card (child name/description): NGẮN, CTA cực cao** (vài chữ, thúc hành động). Có thể để trống nếu card đã nung đủ ý.
- **Copy toàn ad (message): ĐẦY ĐỦ, hấp dẫn, CTA mạnh** — mở bằng hook cảm xúc, chốt bằng lời mời đăng ký + urgency phi giá (suất/hạn), KHÔNG nhắc giảm giá (discount để landing chốt). KHÔNG so sánh "treadmill/máy chạy bộ" (CEO cấm).
- Cự ly nếu nêu phải **liệt kê đủ đúng giải** (xem [[feedback-rj-race-distances]]): UTCB 160/100/70/42/25/10; CPJP 100/75/42/25/10; UTHG 125/75/55/42/25/6. Chỉ iTRA & UTMB Index, KHÔNG Running Stones.

## BƯỚC 1 — Render card poster
Dùng `reference/build_carousel.py` (bản rút gọn của builder UTCB): cover-crop 1:1 1080×1080, gradient đáy,
Lato-Black (Latin) / Noto Sans CJK Bold index TC=3 (繁中) / Noto Sans Thai (nếu có) — chọn font theo ngôn ngữ.
KOL có watermark CH-Alpha → crop bottom 9% (chalpha=True). Flycam đã có logo giải sẵn → không dán thêm.
Xuất `car01..carN.jpg`, copy sang Downloads để upload.

## BƯỚC 2 — Host ảnh công khai → BÀN GIAO `deploy-git-to-vercel`
> Từ 03/08/2026: **không tự upload/commit/deploy nữa.** Việc đưa ảnh lên host production do skill **`deploy-git-to-vercel`** làm (3 cổng: CEO review local → chốt version `vN.M` → Git push).

Bàn giao cho `deploy-git-to-vercel`: đường dẫn các file `car01..carN.jpg` · đích `ads/<race>/` trong repo tĩnh của giải (UTCB/UTHG: `racejungle/ultratrail`, CPJP/CTJP: `racejungle/junglepaths`, FSP: `racejungle/skypaths` — tra `deploy-git-to-vercel/references/targets.md`) · đề xuất version.

URL sau khi `deploy-git-to-vercel` xong: `https://<domain>/ads/<race>/carNN.jpg`. Chỉ tạo ad SAU khi `deploy-git-to-vercel` đã verify URL trả 200.

## BƯỚC 3 — Tạo carousel ad (PAUSED)
`ads_create_ad` với `creative.object_story_spec.link_data`:
- `page_id` = page CỦA GIẢI (market_map), `instagram_user_id` = IG Business ID của giải (lấy ở Business Suite → Instagram accounts → ID dạng 1784…; id public trên instagram.com KHÔNG dùng được).
- `message` = copy toàn ad. `name` = headline. `multi_share_end_card=true`.
- `child_attachments[]` = mỗi card `{picture:"<URL>", link:"<landing ?lang=..&utm_content=..>", name:"caption ngắn", description:"CTA ngắn"}`.
- `call_to_action` theo mục tiêu.
Trước đó tạo ad set `ads_create_ad_set` (billing IMPRESSIONS; optimization theo mục tiêu; `daily_budget` VND;
`publisher_platforms:["facebook","instagram"]` — CẮT audience_network; targeting theo audience đã chọn;
TH bắt hard age ≥20 → `targeting_automation.advantage_audience:0` + age_min≥25).

## BƯỚC 4 — Review & bật
`ads_get_ad_preview` (MOBILE_FEED_STANDARD + INSTAGRAM_STANDARD) → gửi CEO link preview + bảng card.
**KHÔNG activate.** Chờ CEO duyệt. Khi CEO OK: `ads_activate_entity` campaign → ad set → ad (từ trên xuống).

## BẪY ĐÃ GẶP (nhớ để khỏi lặp)
- Đổi `daily_budget` giữa ngày → Meta tự force-pause ad set → phải `ads_activate_entity` lại.
- Creative Meta IMMUTABLE — sửa là tạo creative/ad mới, archive/pause ad cũ.
- Carousel card nên 1:1 (4:5 bị crop cụt chữ đáy).
- Ảnh mới commit chưa lên ngay → luôn verify 200 trước khi tạo ad, lỗi 404 = deploy chưa xong/commit hụt.
- Gọi tài khoản theo 4 SỐ CUỐI (…9097). Xem [[project-rj-intl-ads-utcb]] cho ID sống.

Liên quan: [[project-rj-intl-ads-utcb]] · [[reference-rj-chatbot-context]] (page/IG từng giải) · [[reference-rj-photo-index]] · [[feedback-rj-race-distances]] · [[feedback-rj-no-utmb-stones]].
