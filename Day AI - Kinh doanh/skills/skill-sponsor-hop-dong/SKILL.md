---
name: skill-sponsor-hop-dong
description: "[skill] sponsor hop dong — Soạn hợp đồng tài trợ cho giải chạy Race Jungle / Sky Paths từ khuôn hợp đồng đã dùng: thông tin hai bên, danh vị, phạm vi giải, giá trị tiền mặt và hiện vật, phụ lục quyền lợi có chỉ số nghiệm thu, lịch thanh toán, độc quyền ngành, quyền dùng hình ảnh và thương hiệu, điều khoản huỷ, hoãn giải; kèm bảng so sánh với khuôn. Dùng khi nghe 'soạn hợp đồng tài trợ', 'phụ lục quyền lợi', 'nhãn đồng ý rồi làm hợp đồng'. Chỉ soạn nháp; không ký, không gửi."
---

# [skill] sponsor hop dong — phiên bản 1.0 (12/12/2026)

Luồng 5 trong nhóm "[skill] sponsor".

## 0. Hợp đồng của kỹ năng

**LÀM:** soạn bản nháp hợp đồng và phụ lục từ khuôn; đánh dấu mọi chỗ khác khuôn; liệt kê điểm cần chủ giải và pháp lý xem.
**KHÔNG LÀM:** không ký, không gửi cho nhãn, không tự sửa điều khoản pháp lý cốt lõi của khuôn. Đây không phải tư vấn pháp lý; bản cuối cần người phụ trách pháp lý xem.

🔴 Không ghi số tài khoản ngân hàng, số căn cước vào kỹ năng, tin nhắn hay bản nháp gửi qua trò chuyện. Ô tài khoản ngân hàng để trống `[ĐIỀN TỪ HỒ SƠ CÔNG TY]`; người phụ trách điền tay trên bản cuối.

### Đầu vào — thiếu thì DỪNG và hỏi
| # | Tham số | Nguồn |
|---|---|---|
| 1 | `PHAP_NHAN_BEN_A` | hỏi chủ giải: pháp nhân nào đứng tên hợp đồng tài trợ của giải này (tên đầy đủ, mã số thuế, người đại diện); không tự đoán |
| 2 | Thông tin Bên B (nhãn) | tên pháp nhân, mã số thuế, địa chỉ, người đại diện, chức vụ — lấy từ nhãn, không đoán |
| 3 | Tệp khung đề bài đã chốt của nhãn | `RJ Sponsor/(20xx) <NHÃN>/01 · Tiếp cận & Đề xuất/KHUNG PROPOSAL — ...md` |
| 4 | Khuôn hợp đồng | xem mục 1 |
| 5 | Kết quả đàm phán | biên bản từ `[skill] sponsor tiep can va dam phan` |

### Đầu ra
- `HD TAI TRO - <GIAI> - <NHÃN> - <năm tháng ngày>_v<số>.docx` (bản nháp).
- `HD TAI TRO - <GIAI> - <NHÃN> - so sanh khuon_v<số>.md`: bảng điều nào khác khuôn, vì sao.
Lưu vào `RJ Sponsor/(20xx) <NHÃN>/02 · Hợp đồng/`. Không ghi đè; bản cũ vào `Old Hop dong <NHÃN>/`.

## 1. Khuôn hợp đồng đã có trên Drive (đọc bản gần nhất cùng loại)
| Loại | Ví dụ trên Drive |
|---|---|
| Tài trợ sản phẩm | `[Coolmate x HGDM26]_ HĐ Tài Trợ sản phẩm (LD) .docx` (2026) |
| Tài trợ tiền và quyền lợi | `CPJP20230310 Columbia - hđ tài trợ.docx`, `CPJP20230306 Salonpas - hđ tài trợ.docx`, `20230308_CPJP2023 Onest- hđ tài trợf final.docx`, `CPJP20230310 Play Nutrition - hđ tài trợ.docx` |
| Đồng tổ chức với cơ quan báo chí | `HĐ đồng tổ chức với Báo TTVH.docx` |
| Thư mục | "HỢP ĐỒNG NHÀ TÀI TRỢ" (14/11/2026), "Hợp đồng tài trợ", "HD Tài Trợ" |

Có nhiều khuôn cùng loại → hỏi chủ giải dùng khuôn nào.

## 2. Các phần bắt buộc
1. Thông tin hai bên.
2. Đối tượng: giải, ngày tổ chức, địa điểm (lấy từ lịch giải chuẩn, kiểm lại trang giải).
3. Danh vị và tên gọi chính thức (TITLE thì ghi đúng tên giải ghép nhãn).
4. Giá trị: tiền mặt (chưa và đã gồm thuế giá trị gia tăng) + hiện vật (danh mục, số lượng, đơn giá bán lẻ, thời điểm giao).
5. Lịch thanh toán: đợt, tỉ lệ, mốc (ví dụ ký hợp đồng, trước giải, sau nghiệm thu), hoá đơn.
6. **Phụ lục quyền lợi:** bảng mỗi quyền lợi một dòng — mô tả · số lượng · nơi và thời điểm thực hiện · bằng chứng nghiệm thu · bên nào chịu chi phí sản xuất.
7. Độc quyền ngành (nếu có): ngành, phạm vi giải, thời hạn.
8. Quyền dùng thương hiệu và hình ảnh hai chiều: logo, tên giải, ảnh và phim (thời hạn 12 tháng theo danh mục quyền lợi), duyệt mẫu trước khi in.
9. Nghĩa vụ hai bên: giao logo đúng định dạng, đúng hạn (mốc chốt in ấn), giao hiện vật, cử người gian hàng.
10. Hoãn, huỷ giải, bất khả kháng, thay đổi cung đường: quy đổi quyền lợi, hoàn tiền.
11. Bảo mật, giải quyết tranh chấp, hiệu lực.

## 3. Các bước
1. Chọn khuôn, tải bản gần nhất.
2. Điền thông tin từ tệp khung và biên bản đàm phán; không tự thêm quyền lợi ngoài tệp khung.
3. Dựng phụ lục quyền lợi từ tệp khung (đúng số lượng, đúng chỉ số nghiệm thu).
4. So từng điều với khuôn, lập bảng so sánh.
5. Kiểm nhất quán: tổng tiền chữ và số khớp; số quyền lợi phụ lục khớp tệp khung; ngày giải khớp lịch; danh vị khớp ma trận quyền lợi của giải.
6. Trình chủ giải cùng bảng so sánh và danh sách điểm cần pháp lý xem.
7. Sau khi ký: ghi vào sổ theo dõi tài trợ (giá trị, lịch thanh toán, đầu mối), báo khối Tài chính để xuất hoá đơn, chuyển phụ lục quyền lợi sang `[skill] sponsor thuc hien quyen loi`.

## 4. Cổng kiểm
- Không còn ô trống ngoài ô tài khoản ngân hàng có chủ đích.
- Phụ lục quyền lợi khớp tệp khung từng dòng.
- Gian hàng nhãn tự trả tiền là hợp đồng dịch vụ riêng hoặc mục riêng, không lẫn vào quyền lợi tài trợ.
- Có bảng so sánh khuôn.
