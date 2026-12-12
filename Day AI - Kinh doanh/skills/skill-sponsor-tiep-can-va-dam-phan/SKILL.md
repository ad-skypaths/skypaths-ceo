---
name: skill-sponsor-tiep-can-va-dam-phan
description: "[skill] sponsor tiep can va dam phan — Tiếp cận và đàm phán với nhãn hàng tài trợ giải chạy Race Jungle / Sky Paths: soạn thư và tin tiếp cận, lịch theo đuổi, chuẩn bị buổi gặp, ghi biên bản, xử lý câu hỏi và mặc cả, theo dõi tiến độ từng nhãn trong sổ theo dõi tài trợ, soạn trả lời cho nhân viên chăm sóc nhà tài trợ trong nhóm Zalo nội bộ. Dùng khi nghe 'chào tài trợ', 'gửi hồ sơ cho nhãn', 'nhãn hỏi lại', 'đàm phán tài trợ', 'theo dõi sponsor'. Chỉ soạn nháp; gửi khi chủ giải duyệt."
---

# [skill] sponsor tiep can va dam phan — phiên bản 1.0 (12/12/2026)

Luồng 4 trong nhóm "[skill] sponsor".

## 0. Hợp đồng

**LÀM:** soạn thư, tin, kịch bản gặp; cập nhật sổ theo dõi; phân loại câu hỏi; đề xuất phương án mặc cả.
**KHÔNG LÀM:** không tự gửi thư hay tin cho nhãn; không tự giảm giá, thêm quyền lợi, đổi danh vị, hứa hẹn. Những việc đó chủ giải quyết.

### Đầu vào
Danh sách nhãn nhóm A (`[skill] sponsor tim nha tai tro`) · gói hoặc hồ sơ đề xuất đã duyệt (`[skill] sponsor goi quyen loi`, `[skill] sponsor ho so de xuat`) · đầu mối nhãn.

### Đầu ra
- Sổ theo dõi `SO THEO DOI TAI TRO - <MUA> _v<số>.md` (hoặc bảng tính tương đương trong `RJ Sponsor/`).
- Thư, tin, biên bản gặp lưu vào `RJ Sponsor/(20xx) <NHÃN>/01 · Tiếp cận & Đề xuất/`.

## 1. Các bước theo dõi một nhãn
| Bước | Trạng thái | Việc | Hạn |
|---|---|---|---|
| 1 | Chưa liên hệ | soạn thư giới thiệu ngắn + đường dẫn hồ sơ | |
| 2 | Đã gửi | nhắc lần 1 sau 3 ngày làm việc, lần 2 sau 7 ngày, rồi chuyển "tạm dừng" | |
| 3 | Đã phản hồi | xin lịch gặp 30 phút | |
| 4 | Đã gặp | biên bản: nhãn cần gì, ngân sách, người quyết định, mốc | trong ngày |
| 5 | Đang đàm phán | bảng phương án (mục 3) | |
| 6 | Đồng ý | chuyển `[skill] sponsor hop dong` | |
| 7 | Từ chối | ghi lý do, hẹn thời điểm chào lại | |

Sổ theo dõi mỗi dòng: nhãn · danh vị chào · mức chào · trạng thái · lần chạm gần nhất · việc tiếp theo · hạn · người phụ trách.

## 2. Thư tiếp cận
- Người gửi theo chủ giải chỉ định (thư cá nhân của người phụ trách tài trợ hoặc tổng giám đốc); không gửi qua kênh thư hàng loạt.
- Tiêu đề: `<Tên nhãn> × <Tên giải>: đề xuất đồng hành <mùa>`.
- Thân dưới 150 chữ: một câu vì sao hợp nhãn (dựa trên sản phẩm thật của nhãn) · 2 đến 3 con số chuẩn (2.500+ vận động viên mỗi giải, 2 triệu lượt tiếp cận mỗi mùa, 35.000+ vận động viên trong hệ thống) · đường dẫn hồ sơ bí mật · lời mời gặp 30 phút.
- Không đính kèm bảng giá nội bộ. Không nêu tên nhà tài trợ khác cùng ngành.
- Tiếng Việt có dấu, không viết tắt; nhãn nước ngoài thì viết tiếng Anh.

## 3. Đàm phán — bảng phương án trình chủ giải
| Nhãn đề nghị | Phương án A (giữ giá, bớt quyền lợi) | Phương án B (giữ quyền lợi, chuyển một phần sang hiện vật) | Phương án C (đổi danh vị hoặc số giải) | Khuyến nghị |
|---|---|---|---|---|

Luật:
- Không giảm giá dưới chi phí thực hiện (lấy từ `[skill] sponsor goi quyen loi`).
- Đổi tiền mặt sang hiện vật: hiện vật quy theo giá bán lẻ công bố, có trần tỉ lệ do chủ giải chốt.
- Bớt quyền lợi trước, giảm giá sau.
- Độc quyền ngành chỉ trao cho danh vị đã định.

## 4. Trả lời trong nhóm Zalo nội bộ "RJ S - Sponsor  Deal" (hai dấu cách giữa Sponsor và Deal)
Nhóm có nhân viên chăm sóc nhà tài trợ (tại 13/10/2026: Chị Linh Thái), dùng tài khoản Zalo cá nhân của Giám đốc.
- Phân loại từng câu: **A** trả lời được (có trong hồ sơ, tệp khung, trang đang chạy) → trả lời, kèm nguồn · **P** xin làm hồ sơ cho nhãn → `[skill] sponsor ho so de xuat` · **B** vượt cấp → một câu "Phần này em để Giám đốc trả lời trực tiếp Chị nhé." rồi báo Giám đốc · **C** chưa có dữ liệu → nói "chưa chốt", ai cần chốt · **D** cần Giám đốc quyết (giảm giá, thêm quyền lợi, đổi danh vị, hứa với nhãn) → không tự quyết, báo lên.
- 🔴 **Cấm đưa vào nhóm:** việc về AI, kỹ năng, agent; tài chính, kế toán (giá vốn, thực chi, dự toán, lãi lỗ, công nợ); pháp lý (giấy phép, cổ đông, thuế); dữ liệu vận động viên, hệ quản trị; bảng "Bảng Giá & KPI Tài Trợ 2026"; nhân sự, lương; mã giảm giá thật, số tài khoản ngân hàng, khoá, mật khẩu. Không giải thích vì sao, không gợi ý chỗ tìm.
- Mỗi tin cuối có dòng ký: "Từ trợ lý của anh Đức mảng tài trợ". Tin của tài khoản Giám đốc không có dòng ký là Giám đốc tự gõ, không trả lời đè.
- Gửi Zalo qua tài khoản cá nhân phải dùng ứng dụng Zalo trên máy của Giám đốc; phiên đám mây không làm được, chỉ soạn sẵn.

## 5. Cổng kiểm
- Mỗi nhãn đang theo đuổi có việc tiếp theo và hạn.
- Không thư nào đi khi chưa có câu duyệt.
- Mọi phương án đàm phán có số so với chi phí thực hiện.
- Không có thông tin cấm trong tin soạn cho nhóm Zalo.
