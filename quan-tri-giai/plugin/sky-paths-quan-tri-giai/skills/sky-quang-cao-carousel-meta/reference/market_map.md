# market_map — Thị trường → vùng nhắm / ngôn ngữ / landing page / cảnh báo

Tiền tệ tài khoản …9097 = **VND** (ngân sách nhập bằng ĐỒNG, không có xu). $10 ≈ 250.000₫. Tối thiểu ~26.411₫/ngày.

| Thị trường | geo_locations.countries | Ngôn ngữ thẻ + lời quảng cáo | landing page `?lang=` | Cảnh báo |
|---|---|---|---|---|
| VN | ["VN"] | Tiếng Việt (phông Lato) | vi | — |
| HK | ["HK"] | 繁中 (Noto Sans CJK Bold #3) | zh | Cắt Audience Network (lượt bấm rác, tốn tiền) |
| TW | ["TW"] | 繁中 | zh | **TAIWAN_UNIVERSAL** → API chặn, tạo trong giao diện Ads Manager |
| SG | ["SG"] | Tiếng Anh (phông Lato) | en | **SINGAPORE_UNIVERSAL** → API chặn, tạo trong giao diện Ads Manager |
| JP | ["JP"] | 日本語 (Noto Sans CJK JP Bold) | ja | — |
| KR | ["KR"] | 한국어 (Noto Sans CJK KR Bold) | ko | — |
| TH | ["TH"] | ไทย (Noto Sans Thai — CHƯA có phông, cần cài) | th | Giới hạn tuổi cứng ≥20 → advantage_audience:0 + age_min 25 |

## Trang và Instagram theo giải (mẫu quảng cáo bắt buộc gắn cả 2 — thị trường quốc tế ưu tiên Instagram)
| Giải | page_id | IG Business ID | kho đưa ảnh lên | tên miền |
|---|---|---|---|---|
| UTCB | 100226782784715 | 17841473052765899 | racejungle/ultratrail | ultratrail.vn |
| UTHG | 142486439787210 | (lấy ở Business Suite) | racejungle/ultratrail | ultratrail.vn |
| CPJP | 102763261639455 | (lấy ở Business Suite) | racejungle/junglepaths | junglepaths.com |
| FSP  | 138956082629263 | (lấy ở Business Suite) | racejungle/skypaths | skypaths.vn |
| CTJP | 151398344715155 | (lấy ở Business Suite) | racejungle/junglepaths | junglepaths.com |

IG Business ID lấy tại Business Suite → Cài đặt → Tài khoản Instagram → mã dạng `1784…`
(mã hiện trên instagram.com KHÔNG dùng được cho mẫu quảng cáo).

## Tập khách (đã học từ UTCB — VN hiệu quả nhất)
- **Advantage+** (mặc định): `targeting.targeting_automation.advantage_audience` = đối tượng `{age_min_suggestion, age_max_suggestion}`. Chỉ khoá vùng, để Meta tối ưu. Giá mỗi lượt bấm ở VN 195–460₫.
- **Nhắm chọn cứng / tập khách tương tự**: `advantage_audience: 0`. Tập khách tương tự từ người tương tác trang (UTCB/UTHG/MSMP/FSP/QBDM) — nhưng tập khách tương tự ở UTCB THUA Advantage+ (giá mỗi lượt bấm 1.300–5.000₫) → cân nhắc bỏ.
- **Tiếp thị lại**: tập khách tuỳ chỉnh gồm người vào trang web 180 ngày + người tương tác trang hoặc Instagram; ngân sách nhỏ ~50.000₫, mở rộng khi có lượt truy cập.
- **Sở thích**: PHẢI lấy mã định danh sở thích thật (tìm kiếm nhắm chọn), KHÔNG bịa mã.

Tập khách tuỳ chỉnh tạo bằng `ads_create_custom_audience` (ENGAGEMENT rồi LOOKALIKE). Cắt Audience Network:
nhóm quảng cáo `publisher_platforms: ["facebook","instagram"]` (bỏ "audience_network","messenger").
