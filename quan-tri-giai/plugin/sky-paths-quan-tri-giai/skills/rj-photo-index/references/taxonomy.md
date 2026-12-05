# RJ PHOTO INDEX — DANH MỤC CHỦ ĐỀ (taxonomy) · v1

> File "danh mục" chuẩn — bộ từ vựng có kiểm soát (controlled vocabulary) để gán thẻ cho mọi ảnh trong Kho ảnh. Bản gốc lưu trên Drive (folder Kho ảnh) tên `RJ-PHOTO-INDEX_DanhMuc_v1.md`. Khi cần thêm/sửa danh mục → tăng version (v2…) và ghi vào ledger để lần quét sau chỉ index thêm trục danh mục MỚI.
>
> Mỗi ảnh được gán thẻ theo **10 trục** dưới đây. Trong file index dùng **code** (chữ thường, không dấu) cho máy đọc; nhãn tiếng Việt chỉ để người xem.

## Trục 1 — `category` · Hạng mục / hoạt động (theo quyền lợi tài trợ)
Ảnh minh hoạ cho quyền lợi nào. Cho phép **nhiều giá trị** (mảng).
| code | nhãn |
|---|---|
| posm | POSM / logo trên ấn phẩm (cổng, backdrop, standee, biển chỉ dẫn) |
| gate | Cổng Start/Finish |
| stage_podium | Sân khấu / trao giải / podium |
| booth | Booth / gian hàng bán hàng |
| aid_station | Trạm tiếp nước / tiếp tế |
| experience | Khu trải nghiệm / sampling / demo sản phẩm |
| kol | Hoạt động KOL / người nổi tiếng |
| on_course | Trên đường chạy (VĐV đang thi đấu) |
| expo_checkin | Expo / check-in / nhận racekit |
| medal_bib | Huy chương / BIB / áo đấu cận cảnh |
| flag | Cờ phướn thương hiệu |
| crowd_vibe | Đám đông / không khí / cổ vũ |
| ceremony | Khai mạc / lễ / văn nghệ |
| landscape_only | Chỉ cảnh quan, không có hoạt động |

## Trục 2 — `scenery` · Cảnh quan (mảng)
| code | nhãn |
|---|---|
| mountain_peak | Núi / đỉnh |
| forest | Rừng già |
| waterfall_river | Thác / sông / suối |
| terraced_field | Ruộng bậc thang |
| sea_lake | Biển / hồ |
| singletrack | Đường mòn singletrack |
| rocky_plateau | Cao nguyên đá |
| cloud_sea | Biển mây |
| grassland | Đồng cỏ / thảo nguyên |
| village | Làng bản |
| road | Đường nhựa / bê tông |
| urban | Khu dân cư / phố |

## Trục 3 — `setting` · Khung cảnh / bố cục (1 giá trị chính)
| code | nhãn |
|---|---|
| closeup_portrait | Cận cảnh chân dung |
| wide_scenic | Toàn cảnh rộng (người nhỏ trong cảnh) |
| group | Nhóm nhiều người |
| action | Bắt khoảnh khắc hành động |
| product_flatlay | Sản phẩm / flatlay |
| aerial_drone | Trên cao / flycam |

## Trục 4 — `location` · Vị trí + tên địa điểm
- `race` (code giải): `utcb` Cao Bằng · `cpjp` Cúc Phương · `uthg` Hà Giang (Mèo Vạc) · `fsp` Fansipan/Sa Pa · `mauson` Mẫu Sơn · `cattien` Cát Tiên · `caudat` Cầu Đất · `catba` Cát Bà · `other`.
- `place_name` (chuỗi tự do, nếu nhận ra): vd "Thác Bản Giốc", "Đèo Mã Pí Lèng", "Sông Nho Quế", "Đỉnh Fansipan", "VQG Cúc Phương".

## Trục 5 — `action` · Loại hành động nhân vật (mảng)
| code | nhãn |
|---|---|
| running | Đang chạy |
| climbing | Leo dốc |
| descending | Đổ đèo |
| water_crossing | Lội suối / vượt nước |
| finishing | Về đích |
| celebrating | Ăn mừng |
| resting | Nghỉ / tiếp nước |
| award | Nhận giải / huy chương |
| interview | Phỏng vấn / phát biểu |
| posing | Đứng tạo dáng |
| none | Không có người / tĩnh |

## Trục 6 — `brightness` · Mức sáng tối (1 giá trị)
`very_dark` · `dark` · `medium` · `bright` · `very_bright` (high-key).

## Trục 7 — `time_of_day` · Thời điểm trong ngày (1 giá trị, suy từ ánh sáng/bóng/EXIF)
`dawn` (bình minh) · `morning` (sáng) · `noon` (trưa, nắng gắt/bóng ngắn) · `afternoon` (chiều) · `dusk` (hoàng hôn/golden) · `night` (đêm/đèn) · `unknown`.

## Trục 8 — `subjects[]` · Nhân vật (mảng, mỗi người 1 object)
Mỗi người trong ảnh:
- `gender`: `male` · `female` · `unknown`
- `age_band`: `child` (trẻ em) · `youth` (thanh niên) · `adult` (trung niên) · `senior` (lớn tuổi) · `unknown`
- `action`: 1 code ở Trục 5
- `bib`: số BIB nếu ĐỌC RÕ trên ảnh (chuỗi), else null — *quan trọng cho hệ thống lọc VĐV & trọng tài ảnh tương lai*
- `name`: tên nếu nhận ra (KOL/người của công ty/công khai), else null
- `appeal`: điểm 1–5 mức "phù hợp làm ảnh hero marketing" (biểu cảm, thần thái, độ sắc nét chủ thể, sức hút khung hình). *(Đây là điểm marketing, không phải đánh giá con người.)*

## Trục 9 — `hero_score` · Chất lượng tổng thể cho marketing (1 giá trị 1–5)
Điểm ảnh dùng được làm hero/ấn phẩm: bố cục + độ nét + ánh sáng + cảm xúc. 5 = xuất sắc, dùng ngay; 1 = kém, chỉ lưu trữ.

## Trục 10 — `flags[]` · Cờ kỹ thuật (mảng)
`has_sponsor_logo` (thấy logo NTT) · `bib_visible` (có BIB đọc được) · `blurry` · `duplicate_like` · `sensitive` (cần cân nhắc riêng tư) · `watermark`.

---
### Ghi chú vận hành
- Trục cho **mảng** = ảnh có thể mang nhiều giá trị; trục 1 giá trị chọn cái trội nhất.
- Khi thêm trục/nhãn mới ở version sau: chỉ số ảnh cần **trục mới** mới phải quét lại; ledger lưu `taxonomy_version` từng ảnh để biết ảnh nào thiếu trục mới.
- Bảo toàn trung thực: không chắc → để `unknown`/null, KHÔNG bịa (đặc biệt `bib`, `name`).
