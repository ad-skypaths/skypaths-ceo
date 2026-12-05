# Đề xuất bỏ Brevo, chuyển toàn bộ thư hàng loạt sang Resend

Bản 2 · 05/12/2026 (bản 1 ghi nhầm là tên miền chưa xác minh) (giờ Việt Nam) · gửi người giữ plugin sky-paths-quan-tri-giai (anh Đức) sửa

**Quyết định đã chốt:** bỏ hẳn Brevo. Mọi thư hàng loạt (bản tin, nhắc hạn khuyến mại, chăm sóc khách, tin về đích) gửi qua Resend bằng skill `send-mass-mail`.

**Địa chỉ gửi:** tên miền skypaths.vn đã xác minh trên Resend từ trước. Thư gửi từ `support@skypaths.vn`, thay `support@racejungle.com` ở mọi skill (bảng mục 2B).

---

## 1. Những thứ Brevo đang làm mà Resend (bản skill hiện tại) CHƯA làm. Phải bù trước khi bỏ

| # | Brevo đang lo | Skill `send-mass-mail` hiện tại | Cần bù |
|---|---|---|---|
| 1 | Giữ **danh sách người nhận** trên Brevo (có `listId`, danh sách lớn nhất 37.394 hộp thư) | Không giữ danh sách; task phải tự đưa từng địa chỉ vào tệp JSON | Xuất toàn bộ danh sách và **danh sách chặn / huỷ đăng ký** khỏi Brevo về Google Drive **trước khi đóng tài khoản** |
| 2 | **Huỷ đăng ký** (unsubscribe): Brevo tự chèn đường dẫn và tự loại người đã huỷ | Không có | Thêm đường dẫn huỷ đăng ký vào mọi thư marketing; lọc danh sách chặn trước mỗi lượt gửi. Thiếu bước này là gửi vào người đã từ chối |
| 3 | Chế độ **chiến dịch** (một nội dung cho cả danh sách) và **hẹn giờ gửi** | Gửi lần lượt từng thư, nghỉ 0,6 giây mỗi thư | 37.394 thư × 0,6 giây ≈ **6 giờ 14 phút** chạy liên tục trên máy. Cần kiểm hạn mức gói Resend (số thư mỗi ngày, mỗi tháng) trước lượt lớn. **Tôi chưa biết gói Resend đang dùng là gói nào** |
| 4 | **Bản nháp** xem trên giao diện Brevo trước khi gửi | Chế độ chạy thử (không có `--yes`) chỉ đếm và kiểm, không có bản xem | Giữ luật: gửi thử một thư vào hộp người duyệt, chờ câu duyệt rõ ràng rồi mới chạy `--yes` |
| 5 | **Số liệu chiến dịch** (`globalStats`: mở thư, nhấp, trả về), dùng trong `rj-ket-thuc-chien-dich` | Chỉ có tệp báo cáo gửi được / lỗi | Lấy số từ Resend (trang Emails hoặc webhook). Cần thử xem Resend trả được những số nào |
| 6 | Mức "cấp tinh xảo" 1–3 và quy trình 7 bước có cổng kiểm (skill brevo dài 314 dòng) | Skill Resend chỉ 38 dòng | Chép các cổng kiểm của skill brevo sang skill `send-mass-mail` (nâng thành bản 2.0), không viết lại từ đầu |

Resend có sẵn tính năng gửi theo danh sách (Audiences / Broadcasts) và tự xử lý huỷ đăng ký. Dùng tính năng này thì bù được mục 1–3. **Tôi chưa kiểm tính năng này trên tài khoản Resend của công ty**, cần thử trước khi chọn.

---

## 2. Bảng sửa trong plugin (bản 0.4.2)

| # | Tệp | Dòng | Đang ghi | Sửa thành |
|---|---|---|---|---|
| 1 | `skills/send-mass-mail-brevo/` | cả thư mục | Skill gửi qua Brevo | **Gỡ khỏi plugin** (lưu bản cũ vào "Old send-mass-mail-brevo") |
| 2 | `skills/send-mass-mail/SKILL.md` | 3 | "Muốn gửi qua Brevo (marketing/bản tin/chăm sóc) → dùng skill send-mass-mail-brevo" | "Kênh thư hàng loạt duy nhất của công ty: bản tin, marketing, chăm sóc, thông báo" |
| 3 | `skills/send-mass-mail/SKILL.md` | 10 | Marketing dùng Brevo; Resend chỉ cho thư giao dịch | Bỏ đoạn này; thêm các mục bù ở phần 1 |
| 4 | `skills/send-mass-mail/SKILL.md` | 38 | "Anh em Brevo: send-mass-mail-brevo" | Xoá |
| 5 | `skills/rj-sale-orches/SKILL.md` | 30, 38, 50 | `send-mass-mail-brevo` | `send-mass-mail` |
| 6 | `skills/rj-livescore-orches/SKILL.md` | 34 | "send-oa-zns hoặc send-mass-mail-brevo" | "send-oa-zns hoặc send-mass-mail" |
| 7 | `skills/rj-business-director/SKILL.md` | 26 (khối Marketing) | `send-mass-mail-brevo` | `send-mass-mail` |
| 8 | `skills/rj-ket-thuc-chien-dich/SKILL.md` | 54 | Khoá Brevo `.brevo_key` | Khoá Resend `.resend_key`, kiểm bằng gọi danh sách tên miền |
| 9 | `skills/rj-ket-thuc-chien-dich/SKILL.md` | 99 (mục 2.3) | "Brevo — gọi được từ công cụ MCP trong phiên" | Resend: kiểm thư đã lên lịch hoặc chiến dịch còn treo |
| 10 | `skills/rj-ket-thuc-chien-dich/SKILL.md` | 221 | "Brevo `globalStats`" | Số liệu Resend (theo kết quả thử ở mục 1.5) |
| 11 | `skills/rj-kiem-ket-noi-may-moi/SKILL.md` | 26 (dòng 11 của bảng) | "Brevo (thư hàng loạt)" | Xoá dòng; kiểm khoá Resend ở dòng tương ứng |
| 12 | `skills/rj-dong-goi-plugin/SKILL.md` | 22 | `.brevo_key` trong danh sách bí mật phải gỡ | Xoá `.brevo_key`, giữ `.resend_key` |
| 13 | `skills/rj-dong-goi-plugin/SKILL.md` | 31 | "Resend, Brevo, Zalo Official Account…" | Bỏ "Brevo" |
| 14 | `skills/rj-tao-du-an-giai/references/khoi.json` | 68 (LIVESCORE), 145 (MARKETING), 173 (SUPPORT-AGENT) | `send-mass-mail-brevo` | `send-mass-mail` |
| 15 | `skills/rj-tao-du-an-giai/references/prompt-mo-luong-theo-mau-cpjp2026.md` | 57, 68, 72 | `send-mass-mail-brevo` | `send-mass-mail` |
| 16 | `skills/rj-tao-du-an-giai/references/So tay van hanh … .md` | 214, 354, 388 | `send-mass-mail-brevo` | `send-mass-mail` |
| 17 | Sổ tay, như trên | 493 | "Brevo, Zalo ZBS" | "Resend, Zalo ZBS" (giữ nguyên phần Zalo) |
| 18 | Sổ tay, như trên | 555 | Danh sách skill phải gộp có nhắc Brevo | Bỏ Brevo |
| 19 | Tài liệu Claude Docs "Sổ tay vận hành giải chạy Race Jungle - Sky Paths" (bản gốc trên tài khoản) | các chỗ như 16–18 | `send-mass-mail-brevo` | `send-mass-mail` |
| 20 | `README.md` và `.claude-plugin/plugin.json` | đầu tệp | Bản 0.4.2 | Nâng bản 0.4.3, ghi "Bỏ Brevo, gộp thư hàng loạt về Resend" |

### 2B. Đổi địa chỉ support@racejungle.com → support@skypaths.vn

| # | Tệp | Dòng | Việc |
|---|---|---|---|
| B1 | `skills/send-mass-mail/SKILL.md` | 18, 36 | Địa chỉ gửi mặc định |
| B2 | `skills/create-registration/scripts/create_registration.py` | 87 | Địa chỉ gửi thư xác nhận đăng ký |
| B3 | `skills/rj-support-hop-thu/SKILL.md` | 3 | Mô tả skill: hộp thư khách |
| B4 | `skills/rj-support-hop-thu/SKILL.md` | 34 | Tệp khoá Gmail phải được cấp quyền đọc và gửi trên hộp support@skypaths.vn (việc này tách riêng với Resend) |
| B5 | `skills/rj-support-hop-thu/SKILL.md` | 226 | Chữ ký cuối thư trả lời khách |
| B6 | `skills/sky-xuat-vat/SKILL.md` | 48, 134 | Hộp khách gửi chứng từ; hộp gửi danh sách cho kế toán |
| B7 | `skills/send-mass-mail-brevo/` | 24, 82, 226 | Không sửa vì gỡ cả skill |

**Ngoài plugin, cần làm thêm:**
- Lịch tự động (scheduled task) nào đang gọi `send-mass-mail-brevo` thì đổi sang `send-mass-mail`. Lịch tự động không nằm trong plugin; tôi không đọc được từ phiên này.
- Chiến dịch Brevo nào đang **hẹn giờ chưa gửi** thì huỷ hoặc chuyển sang Resend trước khi đóng tài khoản.
- Khoá Brevo (`.brevo_key` trong thư mục "RJ Marketing/Email & ZNS/RJ Birthday Mail/") xoá sau khi đã xuất xong danh sách.

---

## 3. Thứ tự làm đề xuất

1. (Đã xong) Tên miền skypaths.vn đã xác minh trên Resend.
2. Xuất danh sách và danh sách chặn từ Brevo, huỷ các chiến dịch đang hẹn giờ.
3. Thử Resend: gửi theo danh sách, huỷ đăng ký, số liệu, hạn mức gói.
4. Nâng skill `send-mass-mail` lên bản 2.0 (thêm các cổng kiểm chép từ skill brevo).
5. Sửa 20 chỗ ở bảng mục 2, nâng plugin lên 0.4.3.
6. Đổi lịch tự động, xoá khoá Brevo, đóng tài khoản Brevo.
