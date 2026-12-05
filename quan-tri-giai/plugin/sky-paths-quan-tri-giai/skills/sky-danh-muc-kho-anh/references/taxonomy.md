# RJ PHOTO INDEX — BỘ PHÂN LOẠI CHỦ ĐỀ (taxonomy) · v1

> Tệp "danh mục" chuẩn — bộ từ vựng có kiểm soát để gán thẻ cho mọi ảnh trong Kho ảnh. Bản gốc lưu trên Drive (thư mục Kho ảnh) tên `RJ-PHOTO-INDEX_DanhMuc_v1.md`. Khi cần thêm/sửa danh mục → tăng phiên bản (v2…) và ghi vào sổ tiến độ để lần quét sau chỉ lập danh mục thêm trục MỚI.
>
> Mỗi ảnh được gán thẻ theo **10 trục** dưới đây. Trong tệp danh mục dùng **mã** (chữ thường, không dấu) cho máy đọc; nhãn tiếng Việt chỉ để người xem.

## Trục 1 — `category` · Hạng mục / hoạt động (theo quyền lợi tài trợ)
Ảnh minh hoạ cho quyền lợi nào. Cho phép **nhiều giá trị** (mảng).
| mã | nhãn |
|---|---|
| posm | POSM / logo trên ấn phẩm (cổng, phông nền, bảng đứng, biển chỉ dẫn) |
| gate | Cổng xuất phát/về đích |
| stage_podium | Sân khấu / trao giải / bục nhận giải |
| booth | Booth / gian hàng bán hàng |
| aid_station | Trạm tiếp nước / tiếp tế |
| experience | Khu trải nghiệm / phát mẫu thử / trình diễn sản phẩm |
| kol | Hoạt động KOL / người nổi tiếng |
| on_course | Trên đường chạy (vận động viên đang thi đấu) |
| expo_checkin | Hội chợ / làm thủ tục / nhận bộ kit |
| medal_bib | Huy chương / BIB / áo đấu cận cảnh |
| flag | Cờ phướn thương hiệu |
| crowd_vibe | Đám đông / không khí / cổ vũ |
| ceremony | Khai mạc / lễ / văn nghệ |
| landscape_only | Chỉ cảnh quan, không có hoạt động |

## Trục 2 — `scenery` · Cảnh quan (mảng)
| mã | nhãn |
|---|---|
| mountain_peak | Núi / đỉnh |
| forest | Rừng già |
| waterfall_river | Thác / sông / suối |
| terraced_field | Ruộng bậc thang |
| sea_lake | Biển / hồ |
| singletrack | Đường mòn một người đi (singletrack) |
| rocky_plateau | Cao nguyên đá |
| cloud_sea | Biển mây |
| grassland | Đồng cỏ / thảo nguyên |
| village | Làng bản |
| road | Đường nhựa / bê tông |
| urban | Khu dân cư / phố |

## Trục 3 — `setting` · Khung cảnh / bố cục (1 giá trị chính)
| mã | nhãn |
|---|---|
| closeup_portrait | Cận cảnh chân dung |
| wide_scenic | Toàn cảnh rộng (người nhỏ trong cảnh) |
| group | Nhóm nhiều người |
| action | Bắt khoảnh khắc hành động |
| product_flatlay | Sản phẩm / bày phẳng chụp từ trên xuống |
| aerial_drone | Trên cao / flycam |

## Trục 4 — `location` · Vị trí + tên địa điểm
- `race` (mã giải): `utcb` Cao Bằng · `cpjp` Cúc Phương · `uthg` Hà Giang (Mèo Vạc) · `fsp` Fansipan/Sa Pa · `mauson` Mẫu Sơn · `cattien` Cát Tiên · `caudat` Cầu Đất · `catba` Cát Bà · `other`.
- `place_name` (chuỗi tự do, nếu nhận ra): vd "Thác Bản Giốc", "Đèo Mã Pí Lèng", "Sông Nho Quế", "Đỉnh Fansipan", "VQG Cúc Phương".

## Trục 5 — `action` · Loại hành động nhân vật (mảng)
| mã | nhãn |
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
`very_dark` · `dark` · `medium` · `bright` · `very_bright` (tông sáng toàn ảnh).

## Trục 7 — `time_of_day` · Thời điểm trong ngày (1 giá trị, suy từ ánh sáng/bóng/EXIF)
`dawn` (bình minh) · `morning` (sáng) · `noon` (trưa, nắng gắt/bóng ngắn) · `afternoon` (chiều) · `dusk` (hoàng hôn/giờ vàng) · `night` (đêm/đèn) · `unknown`.

## Trục 8 — `subjects[]` · Nhân vật (mảng, mỗi người 1 đối tượng)
Mỗi người trong ảnh:
- `gender`: `male` · `female` · `unknown`
- `age_band`: `child` (trẻ em) · `youth` (thanh niên) · `adult` (trung niên) · `senior` (lớn tuổi) · `unknown`
- `action`: 1 mã ở Trục 5
- `bib`: số BIB nếu ĐỌC RÕ trên ảnh (chuỗi), không thì null — *quan trọng cho hệ thống lọc ảnh vận động viên & trọng tài ảnh tương lai*
- `name`: tên nếu nhận ra (KOL/người của công ty/công khai), không thì null
- `appeal`: điểm 1–5 mức "phù hợp làm ảnh chính cho tiếp thị" (biểu cảm, thần thái, độ sắc nét chủ thể, sức hút khung hình). *(Đây là điểm tiếp thị, không phải đánh giá con người.)*

## Trục 9 — `hero_score` · Chất lượng tổng thể cho tiếp thị (1 giá trị 1–5)
Điểm ảnh dùng được làm ảnh chính/ấn phẩm: bố cục + độ nét + ánh sáng + cảm xúc. 5 = xuất sắc, dùng ngay; 1 = kém, chỉ lưu trữ.

## Trục 10 — `flags[]` · Cờ kỹ thuật (mảng)
`has_sponsor_logo` (thấy logo nhà tài trợ) · `bib_visible` (có BIB đọc được) · `blurry` · `duplicate_like` · `sensitive` (cần cân nhắc riêng tư) · `watermark`.

---
### Ghi chú vận hành
- Trục cho **mảng** = ảnh có thể mang nhiều giá trị; trục 1 giá trị chọn cái trội nhất.
- Khi thêm trục/nhãn mới ở phiên bản sau: chỉ số ảnh cần **trục mới** mới phải quét lại; sổ tiến độ lưu `taxonomy_version` từng ảnh để biết ảnh nào thiếu trục mới.
- Bảo toàn trung thực: không chắc → để `unknown`/null, KHÔNG bịa (đặc biệt `bib`, `name`).
