---
name: skill-sponsor-goi-quyen-loi
description: "[skill] sponsor goi quyen loi — Dựng bảng hạng tài trợ cho một giải hoặc một mùa giải Race Jungle / Sky Paths: danh vị (TITLE, PRESENTING, DIAMOND, GOLD, SILVER, đối tác sản phẩm theo ngành, DISTANCE TITLE), số lượng từng quyền lợi, giá, quyền độc quyền ngành, cách quy đổi hiện vật, và ước giá trị truyền thông; hoặc tích chọn gói riêng cho một nhãn. Dùng khi nghe 'gói tài trợ', 'bảng quyền lợi', 'báo giá tài trợ', 'danh vị', 'giá tài trợ bao nhiêu'. Chỉ thiết kế gói, không gửi cho nhãn."
---

# [skill] sponsor goi quyen loi — phiên bản 1.0 (12/12/2026)

Luồng 2 trong nhóm "[skill] sponsor". Đầu ra dùng cho `[skill] sponsor ho so de xuat` và `[skill] sponsor hop dong`.

## 0. Hợp đồng

**LÀM:** dựng bảng gói tài trợ chuẩn của giải, hoặc gói riêng cho một nhãn; tính giá trị; viết phần cho – nhận.
**KHÔNG LÀM:** không gửi giá cho nhãn, không hứa quyền lợi công ty chưa làm được.

🔴 Bảng giá và chỉ số tài trợ nội bộ là **tài liệu mật**: không đưa vào nhóm Zalo có người ngoài khối kinh doanh, không gửi nguyên bảng cho nhãn.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Nguồn |
|---|---|---|
| 1 | `GIAI` / `MUA` | lịch giải chuẩn: `skill-sponsor-ho-so-de-xuat/references/race-calendar.md` (kiểm lại với trang giải) |
| 2 | `BANG_GIA_KPI` | Drive: "Race Jungle - Bảng Giá & KPI Tài Trợ 2026" (đọc bản mới nhất; có từ hai bản trở lên thì hỏi bản nào đúng) |
| 3 | `DANH_MUC_QUYEN_LOI` | `skill-sponsor-ho-so-de-xuat/references/benefits-catalog.md` |
| 4 | `CHI_PHI_THUC_HIEN` từng quyền lợi | khối Tài chính, hoặc dự toán giải; không có thì hỏi |
| 5 | Nhãn cụ thể (nếu làm gói riêng) | từ `[skill] sponsor tim nha tai tro` |

### Đầu ra
- Gói chuẩn của giải: `GOI TAI TRO - <GIAI> - <năm tháng ngày>_v<số>.md` (và bảng tính).
- Gói riêng cho nhãn: ghi vào tệp `KHUNG PROPOSAL — <NHÃN> (<DANH VỊ>).md` của nhãn đó, mục "Give–Get" và "Quyền lợi đã chọn".
Không ghi đè; bản cũ vào `Old <chủ đề>/`.

## 1. Mười một nhóm quyền lợi (danh mục chuẩn)
1. Logo trên ấn phẩm (cổng xuất phát và về đích, phông nền sân khấu, biển đứng, sổ tay giải, biển chỉ dẫn, số đeo, bảng trao giải).
2. Album ảnh và đoạn phim riêng (đến 50 ảnh hậu kỳ, quyền dùng tiếp thị 12 tháng).
3. Cờ phướn thương hiệu (nhãn tự sản xuất, công ty bảo quản và dựng).
4. Người có ảnh hưởng (có mặt, đánh giá sản phẩm tại sự kiện).
5. Hiện diện trên đường chạy, trạm tiếp nước (trạm trải nghiệm, phát mẫu).
6. Báo chí (báo lớn và báo địa phương).
7. Bài trên trang Facebook của giải.
8. Thư và Zalo Official Account tới dữ liệu vận động viên.
9. Số đeo tham gia (suất mời theo cự ly).
10. Gian hàng bán hàng (mã ưu đãi dẫn về kênh bán của nhãn) · khu trải nghiệm.
11. Gắn tên giải hoặc tên cự ly (chỉ TITLE, DISTANCE TITLE).

Danh vị và khác biệt chính:
- **TITLE** (34 mục): gắn tên nhãn vào tên giải, logo cạnh logo giải trên mọi ấn phẩm, số lượng cao nhất.
- **DIAMOND** (35 mục): như TITLE nhưng không gắn tên giải; gian hàng 3 (thay vì 5); báo chí 2; bài Facebook 2; thư 2; người có ảnh hưởng 5; có thêm quyền lợi một lần (thư chào mừng tới toàn bộ dữ liệu...).
- **Đối tác sản phẩm theo ngành** (gói gọn, ví dụ 50 triệu một giải + sản phẩm): logo ấn phẩm, trạm trải nghiệm, mã giảm giá cho vận động viên, bài Facebook, album, đánh giá của người có ảnh hưởng, thư hoặc Zalo.
- **Báo giá kép**: một giải TITLE mức cao + các giải còn lại ở mức đối tác sản phẩm.

## 2. Các bước
1. Đọc bảng giá và chỉ số tài trợ hiện hành, lịch giải, danh mục quyền lợi.
2. **Chi phí thực hiện** từng quyền lợi (in ấn, nhân sự, gian hàng, suất số đeo quy ra giá vé, thư và tin Zalo quy ra tiền gửi).
3. **Giá trị truyền thông ước tính** từng quyền lợi, chỉ dùng số chuẩn (2 triệu lượt tiếp cận mỗi mùa; 2.500+ vận động viên mỗi giải; 35.000+ vận động viên trong hệ thống) và ghi rõ "ước tính". Không dùng "~" hay "≈"; dùng "600+", "2.000 người".
4. **Đặt số lượng** từng quyền lợi cho từng danh vị theo bảng giá và chỉ số hiện hành.
5. **Đặt giá** từng danh vị: giá ≥ chi phí thực hiện × hệ số lãi mà chủ giải chốt. Ghi riêng tiền mặt và hiện vật; hiện vật quy đổi theo giá bán lẻ công bố của nhãn, có trần tỉ lệ hiện vật trên tổng (hỏi chủ giải).
6. **Độc quyền ngành:** ghi rõ danh vị nào được độc quyền ngành nào.
7. **Gian hàng nhãn tự trả tiền** là mua dịch vụ riêng: ghi giá gốc và giá ưu đãi **theo mỗi giải, mỗi gian**, số gian, số giải, tổng; không liệt kê như quyền lợi tài trợ, không tính vào giá trị tài trợ.
8. **Gói riêng cho nhãn:** tích quyền lợi phù hợp ngành của nhãn, ghi phần cho (nhãn góp gì) và phần nhận (công ty trao gì), số lượng và chỉ số nghiệm thu từng quyền lợi. Mục chưa có dữ liệu ghi `CHƯA CHỐT`.
9. Soát chéo giá với khối Khách thuê tổ chức (lỗi đã mắc: báo giá quyền lợi trang Facebook 35 triệu ở một nơi, 65 triệu ở nơi khác).
10. Trình chủ giải duyệt.

## 3. Bảng gói chuẩn
| Quyền lợi | TITLE | PRESENTING | DIAMOND | GOLD | SILVER | Đối tác sản phẩm | Chi phí thực hiện | Chỉ số nghiệm thu |
|---|---|---|---|---|---|---|---|---|
| Giá (tiền mặt + hiện vật) | | | | | | | | |

## 4. Cổng kiểm
- Không danh vị nào có giá thấp hơn chi phí thực hiện.
- Mỗi quyền lợi có chỉ số nghiệm thu đo được (số lượng, nơi xuất hiện, bằng chứng gì).
- Số liệu uy tín đúng bảng chuẩn, không phóng đại.
- Gian hàng tự trả tiền tách riêng.
- Không có nhãn khác trong gói riêng của một nhãn.
