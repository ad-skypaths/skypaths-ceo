---
name: skill-sponsor-tim-nha-tai-tro
description: "[skill] sponsor tim nha tai tro — Lập danh sách nhãn hàng tiềm năng tài trợ cho giải chạy Race Jungle / Sky Paths: chọn ngành hợp, tìm nhãn, kiểm thông tin thật trên trang chính thức, chấm điểm độ hợp, tìm đầu mối liên hệ công khai, xếp hạng ưu tiên, ghi vào sổ theo dõi tài trợ. Dùng khi nghe 'tìm nhà tài trợ', 'danh sách nhãn chào tài trợ', 'nhãn nào hợp giải', 'săn sponsor'. Chỉ tìm và lập danh sách, không liên hệ."
---

# [skill] sponsor tim nha tai tro — phiên bản 1.0 (12/12/2026)

Luồng 1 trong nhóm "[skill] sponsor". Đầu ra đi tiếp sang `[skill] sponsor goi quyen loi` và `[skill] sponsor tiep can va dam phan`.

## 0. Hợp đồng

**LÀM:** tìm nhãn, kiểm thông tin, chấm điểm, lập danh sách ưu tiên.
**KHÔNG LÀM:** không gửi thư, không nhắn tin, không gọi điện, không kết bạn với ai. Không thu thập số điện thoại hay thư cá nhân không công khai.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Ví dụ |
|---|---|---|
| 1 | `GIAI` hoặc `CHUOI_GIAI` + mùa | mùa 2026–2027: Cao Bằng, Cúc Phương, Hà Giang, Fansipan |
| 2 | `MUC_TIEU_TAI_TRO` | tổng tiền mặt và hiện vật cần, danh vị còn trống |
| 3 | `NGANH_UU_TIEN` (có thể để trống) | đồ uống, dinh dưỡng, đồ chạy, phục hồi, ngân hàng, du lịch |
| 4 | `DANH_SACH_LOAI_TRU` | nhãn đang ký độc quyền ngành, nhãn đã từ chối, nhãn đối thủ của nhà tài trợ hiện tại |

### Đầu ra
Tệp `SPONSOR TIEM NANG - <GIAI hoặc MUA> - <năm tháng ngày>_v<số>.md` trong `RJ Sponsor/_Tim nha tai tro/`. Không ghi đè; bản cũ vào `Old Tim nha tai tro/`.

## 1. Nguồn đã có trong công ty — đọc trước khi tìm mới
| Nguồn | Nơi | Dùng để |
|---|---|---|
| Thư mục nhãn đã làm | `RJ Sponsor/(20xx) <NHÃN>/` (mỗi nhãn có `KHUNG PROPOSAL — <NHÃN> (<DANH VỊ>).md`) | biết nhãn nào đã chào, đang ở bước nào |
| Hợp đồng tài trợ cũ | thư mục Drive "Hợp đồng tài trợ", "HD Tài Trợ", "HỢP ĐỒNG NHÀ TÀI TRỢ" (ví dụ Coolmate, Columbia, Salonpas, Onest, Play Nutrition, Activ, Shozk, Jungle Boss) | nhãn từng tài trợ → ưu tiên mời lại |
| Ba trang "Hệ sinh thái đối tác" | trang `partner.racejungle.com` | danh sách 30+ nhà tài trợ đã đồng hành |
| Ma trận quyền lợi của giải gần nhất | ví dụ `UTCB2026 - Ma tran quyen loi hien thi nha tai tro v2 20261107.xlsx` | nhãn nào đang giữ danh vị nào |

## 2. Các bước
1. **Chọn ngành.** Liệt kê ngành theo mức hợp với vận động viên chạy địa hình: đồ uống và điện giải · dinh dưỡng, thực phẩm bổ sung · giày, quần áo, trang bị · phục hồi, xoa bóp, chăm sóc bàn chân · đồng hồ, thiết bị · bảo hiểm, ngân hàng, ví điện tử · du lịch, lưu trú, hàng không · xe, phương tiện · thực phẩm sạch, nông sản địa phương (giải ở tỉnh) · nhãn địa phương nơi tổ chức.
2. **Tìm nhãn.** Mỗi ngành 5 đến 10 nhãn đang hoạt động ở Việt Nam. Nguồn: trang chính thức, trang Facebook chính thức, nhà tài trợ của các giải chạy khác (chỉ để biết nhãn nào chi cho thể thao, không ghi điều khoản của họ).
3. **Kiểm thật.** Mỗi nhãn: mở trang chính thức, ghi sản phẩm chính, định vị, có đang làm thể thao hay sức khoẻ không, ngày truy cập. Không chắc ngành → ghi "chưa rõ", không gán bừa (lỗi đã mắc: gán "dinh dưỡng" cho nhãn lót giày).
4. **Chấm điểm** mỗi nhãn 1 đến 5:
   - **Hợp khách:** sản phẩm vận động viên dùng thật trên đường chạy hoặc trước, sau giải.
   - **Khả năng chi:** quy mô nhãn, đã từng tài trợ thể thao, sự kiện.
   - **Hợp giải:** địa phương, mùa, cự ly, hình ảnh thiên nhiên.
   - **Không xung đột:** không đụng độc quyền ngành của nhà tài trợ đang ký.
   - **Dễ tiếp cận:** có đầu mối công khai, có quen biết, từng làm với công ty.
   Tổng tối đa 25. Điểm "Không xung đột" bằng 1 → loại.
5. **Tìm đầu mối công khai:** bộ phận tiếp thị, nhãn hàng, quan hệ đối tác; thư chung trên trang chính thức; trang doanh nghiệp. Ghi nguồn của từng đầu mối.
6. **Gợi ý danh vị và mức** cho từng nhãn theo bảng danh vị (TITLE, PRESENTING, DIAMOND, GOLD, SILVER, đối tác sản phẩm theo ngành, DISTANCE TITLE). Danh vị đối tác sản phẩm phải đặt theo đúng ngành (phục hồi → "Official Recovery Partner"; dinh dưỡng → "Official Nutrition Partner"; nước → "Official Hydration Partner"; lót giày → "Footcare Partner").
7. **Xếp hạng** và chia ba nhóm: A (chào ngay, 10 nhãn) · B (chào đợt hai) · C (theo dõi).
8. Trình chủ giải duyệt danh sách A trước khi chuyển tiếp cận.

## 3. Bảng đầu ra
| Hạng | Nhãn | Ngành | Sản phẩm hợp vận động viên | Nguồn kiểm (đường dẫn, ngày) | Điểm 5 cột | Tổng | Danh vị gợi ý | Giải gợi ý | Đầu mối công khai | Từng tài trợ công ty? | Ghi chú xung đột |
|---|---|---|---|---|---|---|---|---|---|---|---|

## 4. Cổng kiểm
- Mọi nhãn nhóm A có nguồn kiểm mở được và ngày truy cập.
- Không có nhãn xung đột độc quyền ngành.
- Không có thông tin cá nhân không công khai (số điện thoại cá nhân, thư cá nhân).
- Nhãn đã có thư mục trong `RJ Sponsor/` thì ghi đúng trạng thái hiện tại, không tạo trùng.

## 5. Lỗi cần tránh
- Gán sai ngành sản phẩm của nhãn.
- Đưa số liệu cũ đã bỏ của công ty ("13M reach", "95K users", "80K followers", "500 CLB") vào ghi chú chào hàng. Số chuẩn nằm ở `skill-sponsor-ho-so-de-xuat/references/credibility-stats.md`.
- Chào hai nhãn cùng ngành cho cùng một danh vị độc quyền.
