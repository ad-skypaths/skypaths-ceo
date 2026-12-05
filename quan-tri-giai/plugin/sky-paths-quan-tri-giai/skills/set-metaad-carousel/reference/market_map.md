# market_map — Thị trường → geo / ngôn ngữ / landing / cảnh báo

Tiền tệ tài khoản …9097 = **VND** (ngân sách nhập bằng ĐỒNG, không cents). $10 ≈ 250.000₫. Min ~26.411₫/ngày.

| Thị trường | geo_locations.countries | Ngôn ngữ card + copy | landing `?lang=` | Cảnh báo |
|---|---|---|---|---|
| VN | ["VN"] | Tiếng Việt (font Lato) | vi | — |
| HK | ["HK"] | 繁中 (Noto Sans CJK Bold #3) | zh | Cắt Audience Network (CPC rác) |
| TW | ["TW"] | 繁中 | zh | **TAIWAN_UNIVERSAL** → API chặn, tạo trong Ads Manager UI |
| SG | ["SG"] | English (Lato) | en | **SINGAPORE_UNIVERSAL** → API chặn, tạo trong Ads Manager UI |
| JP | ["JP"] | 日本語 (Noto Sans CJK JP Bold) | ja | — |
| KR | ["KR"] | 한국어 (Noto Sans CJK KR Bold) | ko | — |
| TH | ["TH"] | ไทย (Noto Sans Thai — CHƯA có font, cần cài) | th | Hard age ≥20 → advantage_audience:0 + age_min 25 |

## Page & IG theo giải (creative bắt buộc gắn cả 2 — thị trường QT ưu tiên IG)
| Giải | page_id | IG Business ID | repo host | domain |
|---|---|---|---|---|
| UTCB | 100226782784715 | 17841473052765899 | racejungle/ultratrail | ultratrail.vn |
| UTHG | 142486439787210 | (lấy ở Business Suite) | racejungle/ultratrail | ultratrail.vn |
| CPJP | 102763261639455 | (lấy ở Business Suite) | racejungle/junglepaths | junglepaths.com |
| FSP  | 138956082629263 | (lấy ở Business Suite) | racejungle/skypaths | skypaths.vn |
| CTJP | 151398344715155 | (lấy ở Business Suite) | racejungle/junglepaths | junglepaths.com |

IG Business ID lấy tại Business Suite → Cài đặt → Tài khoản Instagram → ID dạng `1784…`
(ID hiện trên instagram.com KHÔNG dùng được cho creative).

## Audience (đã học từ UTCB — VN hiệu quả nhất)
- **Advantage+** (mặc định): `targeting.targeting_automation.advantage_audience` = object `{age_min_suggestion, age_max_suggestion}`. Chỉ khoá vùng, để Meta tối ưu. CPC VN 195–460₫.
- **Hard targeting / LAL**: `advantage_audience: 0`. LAL từ page-engaged (UTCB/UTHG/MSMP/FSP/QBDM) — nhưng LAL ở UTCB THUA A+ (CPC 1.300–5.000₫) → cân nhắc bỏ.
- **Retarget**: custom audience website-visitors 180d + page/IG-engaged; ngân sách nhỏ ~50k, mở rộng khi có traffic.
- **Interest**: PHẢI lấy interest ID thật (targeting search), KHÔNG bịa ID.

Custom audience tạo bằng `ads_create_custom_audience` (ENGAGEMENT rồi LOOKALIKE). Cắt Audience Network:
ad set `publisher_platforms: ["facebook","instagram"]` (bỏ "audience_network","messenger").
