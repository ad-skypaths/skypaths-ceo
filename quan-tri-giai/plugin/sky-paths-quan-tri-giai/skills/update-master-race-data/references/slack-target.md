# Đích gửi báo cáo Slack

- Mặc định: **DM cho CEO Đặng Đức** (ceo@racejungle.com) qua Slack connector.
- Nếu muốn kênh riêng: đặt tên kênh ở đây (vd `#rj-crm-updates`) và gửi vào kênh đó thay cho DM.
- Yêu cầu: Slack MCP đã được cấp quyền (authorize). Nếu chưa kết nối → lưu báo cáo ra file `BAO_CAO_UPDATE_<ngày>.md` trong folder snapshot mới và ghi log; KHÔNG coi là lỗi chặn.
- Định dạng: dùng bảng so sánh "Lần trước → Lần này (+Mới)" theo từng giải (giải có thay đổi lên đầu) + dòng TỔNG, kèm tên snapshot mới.
