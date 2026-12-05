---
name: sky-tao-tro-ly
description: Tạo hoặc sửa một trợ lý AI (nhân cách/agent) cho hệ CEO-Brain — phỏng vấn người quản lý rồi sinh tệp `_PERSONA.md` cùng dòng cấp quyền `_ACCESS.yaml`, và phát hiện các xung đột phân quyền trước khi bật. Dùng skill này bất cứ khi nào có ai nói tới việc thêm/bớt/đổi một trợ lý, một trợ lý tự động theo bộ phận, một agent cho kênh, "tạo trợ lý Marketing/Sale/HR/Finance", "gán khối cho kênh", "con trợ lý này nên tính nết thế nào", "trợ lý được đọc gì", hoặc muốn đưa một doanh nghiệp mới vào dùng CEO-Brain — kể cả khi họ không gọi tên skill và chỉ mô tả bằng lời như "tôi muốn một con lo phần chăm khách".
---

# Tạo trợ lý cho CEO-Brain

## Skill này giải quyết việc gì

Trong CEO-Brain, một trợ lý **không phải mã chương trình**. Nó là hai mảnh dữ liệu:

1. `_PERSONA/<ten-tro-ly>.md` — tính nết (nhân cách), danh sách từ chối, skill lõi, ranh giới sơ chế
2. một dòng trong `_ACCESS.yaml` — kênh nào, đọc khối nào

Động cơ đọc hai mảnh đó rồi chạy. Nên tạo trợ lý = **viết cấu hình + phát hiện xung đột**, không deploy, không khởi động lại, không lập trình.

Việc khó ở đây **không phải viết tệp** — mà là (a) moi ra được những luật ngầm mà người quản lý biết nhưng không nghĩ tới việc nói ra, và (b) **bắt được các xung đột phân quyền trước khi bật**, vì bật rồi mới phát hiện là dữ liệu đã rò.

## Nguyên tắc nền — hiểu rồi mọi bước sau tự nhiên

**Nhân cách không phải phạm vi.** Nhân cách = tính nết + skill (dùng chung). Phạm vi = khối nào được đọc (do **kênh** quyết định). Một nhân cách sống ở nhiều kênh với nhiều phạm vi khác nhau. Đừng nhét phạm vi vào tệp nhân cách như một sự thật cố định — nó chỉ là bản khai để người đọc hiểu; thực thi nằm ở `_ACCESS.yaml`.

**Danh sách từ chối quan trọng hơn danh sách kỹ năng.** Một trợ lý hữu ích được định nghĩa bằng những gì nó *không* làm nhiều hơn bằng những gì nó làm. Mỗi dòng từ chối tốt nhất nên truy được về **một lỗi đã xảy ra thật** — luật sinh ra từ vết thương thì người ta tuân thủ, luật sinh ra từ tưởng tượng thì người ta lách.

**Luật chung nằm một chỗ, nhân cách chỉ được THÊM.** Nếu mỗi nhân cách diễn giải lại luật chung, sáu tháng sau sẽ có vài con trôi mất một luật và không ai biết con nào. Vì vậy mọi tệp nhân cách khai `chi_duoc_them: true`, và bộ kiểm từ chối tệp nào mâu thuẫn luật chung.

**Sửa hình thức, không sửa sự thật.** Trợ lý được vá định dạng và trường thiếu; không được tự sửa số liệu hay câu chữ đã duyệt. Sửa số là tự phong mình làm nguồn sự thật — và khi số của máy cũng sai thì không còn ai chịu trách nhiệm.

## Quy trình

### Bước 1 — Đọc bối cảnh trước khi hỏi

Đừng hỏi những gì đã có trên đĩa. Tra trước:

- `_ACCESS.yaml` — các khối đang có, các dòng cấp quyền hiện tại, và **danh sách khối "vĩnh viễn ceo-only"** nếu có
- `_BLOCK.md` của khối liên quan — phạm vi, chủ khối, luật khối, tiêu chuẩn tiền kiểm
- `_PERSONA/` — các trợ lý đã có, để không trùng vai và để giữ giọng nhất quán
- Kích thước khối (số tệp, số ký tự) — quyết định trợ lý có cần định tuyến theo tệp hay không, và có phải gắn cờ khối trống hay không

Vào cuộc phỏng vấn với hiểu biết sẵn sẽ tiết kiệm thời gian người quản lý và làm câu hỏi sắc hơn.

### Bước 2 — Phỏng vấn

Mười câu dưới đây đủ cho phần lớn ca. Hỏi gọn, đừng đọc như biểu mẫu; nếu câu trả lời đã lộ ra ở bước 1 thì bỏ qua và xác nhận lại thay vì hỏi lại.

1. Trợ lý này lo phần việc gì? Ai trong nhóm sẽ nói chuyện với nó nhiều nhất?
2. Nó sống ở kênh nào? (kênh đó đã **riêng tư** chưa?)
3. Nó được đọc khối/ngăn nào? Có khối nào **rõ ràng không được** đọc?
4. **Ai nghiệm thu kết quả trong khối này** — hay mọi thứ phải lên người quản lý?
5. Giọng nó nên thế nào: khô và chính xác, hay gợi mở và đưa nhiều phương án?
6. **Ba việc nó tuyệt đối không được làm là gì?** *(câu quan trọng nhất — nếu người trả lời do dự, hỏi tiếp: "đã có lần nào ai làm sai việc gì trong phần này chưa?" — câu trả lời cho câu đó chính là danh sách từ chối)*
7. Nó dùng công cụ/skill nào? Có skill nào bị cấm với riêng nó?
8. Nó **làm hộ trước** được phần nào của một task, để người chỉ phải xác nhận? Và phần nào **không được** làm hộ?
9. Nó thường cần dữ liệu từ bộ phận nào, và bộ phận nào thường cần dữ liệu từ nó?
10. Có con số hay bảng nào mà **sai là chết** — cần ghim cứng, không được để hệ thống tự quyết có lấy hay không?
11. *(chỉ khi trợ lý có hành động tốn tiền: gửi tin, gửi mail, đặt hàng)* **Một lô tối đa bao nhiêu người nhận?** Đơn giá bao nhiêu, hạn mức nhà cung cấp bao nhiêu một ngày?

### Bước 3 — Chạy bảng kiểm xung đột

Đây là phần tạo ra giá trị thật của skill, vì mỗi xung đột dưới đây đã từng gây hậu quả ở đâu đó. Chạy hết, và **báo cáo cả những mục không phát hiện gì** để người đọc biết đã kiểm.

| Kiểm | Cách kiểm | Nếu phát hiện |
|---|---|---|
| **Kênh công khai** | `_ACCESS.yaml` hoặc API loại kênh | 🔴 **DỪNG.** Gán khối cho kênh công khai là gán cho cả không gian làm việc. Yêu cầu đổi sang riêng tư trước, hoặc lập kênh riêng tư mới. Không cấp trước rồi siết sau |
| **Khối đang bị khoá** | tìm "ceo-only" / "vĩnh viễn" trong `_ACCESS.yaml` | Nêu xung đột, **để người quản lý nới luật tường minh**. Đừng tự nới, đừng tự bỏ qua |
| **Khối gần trống** | đếm ký tự/số tệp | Gắn cờ `khoi_trong: true` và viết vào nhân cách rằng nó *sẽ* nói "không có dữ liệu" cho phần lớn câu hỏi — và **đó là đúng**. Đề xuất một task nạp dữ liệu |
| **Dữ liệu cá nhân** | khối có hồ sơ khách/nhân sự? | Gắn cờ `du_lieu_ca_nhan: true` + thêm luật **"được đọc không có nghĩa được dán ra"**: trả lời bằng số tổng hợp, cần danh sách thì xuất tệp trả đường dẫn |
| **Tranh chấp pháp lý đang mở** | khối có kiện tụng/nợ/tranh chấp lao động? | Gắn cờ `tranh_chap_dang_mo: true` + luật **im và báo người quản lý**, không tóm tắt, không sơ chế. Đề nghị gán chủ khối **trước khi bật** |
| **Văn bản đối ngoại** | khối có hồ sơ đề xuất/hợp đồng/nội dung gửi khách? | Siết ranh giới sơ chế: **cấm tự sửa câu chữ đã duyệt giọng văn** |
| **Khối quá lớn** | > ~50.000 ký tự | Trợ lý này bắt buộc phải có định tuyến theo tệp; nêu kích thước bản đồ trong nhân cách |
| **Trùng vai** | so với `_PERSONA/` đã có | Hỏi: **con mới, hay mở rộng phạm vi con cũ?** Mặc định nên nghiêng về mở rộng — xem `references/mo-rong-thay-vi-dung-moi.md` |
| **Hành động tốn tiền thật** | trợ lý có gửi tin/mail/mua/đặt hàng? | Đặt chế độ chạy thử mặc định **và** đặt **trần chi phí cho một lô**. Xem `references/tran-chi-phi.md` — một lệnh sai cho cả danh sách có thể là hoá đơn hàng chục triệu |
| **Tên skill** | so với bảng tên skill chuẩn | Nếu tên trong tài liệu khác tên đang chạy, **ghi cả hai kèm cảnh báo**, đừng tự chọn — gọi sai tên là gọi vào chỗ không tồn tại |

### Bước 4 — Sinh tệp

Dùng `assets/_PERSONA_template.md` làm khung. Chín mục, giữ đủ, đừng thêm mục mới trừ khi có lý do.

Vài điều dễ làm sai:

- **Khai `tier` (bậc năng lực), không khai tên mô hình.** Tên mô hình đổi liên tục; nếu 40 tệp skill ghi tên mô hình thì đến ngày một mô hình bị khai tử phải sửa 40 chỗ. Khai bậc thì sửa một bảng ánh xạ duy nhất. Ba bậc: `re-nhanh` (phân loại, rút trích, kiểm định dạng, sơ chế đơn giản) · `can-bang` (trả lời có dẫn nguồn, soạn báo cáo, tiền kiểm) · `suy-luan-sau` (lên kế hoạch, chia task, phát hiện mâu thuẫn).
- **Cấp kèm khối GỐC.** Nếu trợ lý đọc một ngăn con, nó phải được cấp cả khối gốc — vì luật khối nằm ở đó. Cấp ngăn mà không cấp gốc là để trợ lý làm việc mà không biết luật.
- **Tệp ghim cứng phải ghi tên cụ thể trong nhân cách.** "Bảng giá quan trọng" là vô dụng; `bang-gia-dai-ly-2026.md` mới dùng được.
- **Mục từ chối viết bằng ví dụ cụ thể**, không viết bằng nguyên tắc trừu tượng. "Không nội suy giá theo giai đoạn kế bên" mạnh hơn "phải chính xác".

Rồi soạn dòng cấp quyền, nhưng **đừng tự ghi vào `_ACCESS.yaml`**. Trình ra để người quản lý chốt — cấp quyền là cho dữ liệu chảy ra, đó là quyết định của người, không phải của máy.

### Bước 5 — Bàn giao

Trả về ba thứ, đúng thứ tự này:

1. **Tệp `_PERSONA.md`** — đã viết xong
2. **Dòng cấp quyền đề xuất** cho `_ACCESS.yaml` — chưa áp dụng
3. **Danh sách xung đột và câu hỏi còn treo** — mỗi mục kèm đề xuất của mình để người quản lý chỉ cần đồng ý hoặc bác

Nếu có mục nào ở (3) thuộc loại chặn (kênh còn công khai, khối đang khoá, tranh chấp pháp lý), nói rõ **chưa bật được** cho tới khi giải.

## Tự đánh giá trước khi bàn giao

Đọc lại tệp vừa viết và hỏi năm câu:

- Mục từ chối có **ít nhất ba dòng cụ thể**, mỗi dòng truy được về một rủi ro thật?
- Ranh giới sơ chế có nói rõ **cái gì KHÔNG được sửa**, không chỉ cái được sửa?
- Nếu trợ lý có hành động tốn tiền — có **một con số trần** cụ thể, và chi phí được báo **trước** khi hỏi xác nhận?
- Có khai `tier` thay vì tên mô hình?
- Có **kiểm hết** bảng ở Bước 3 và báo cáo cả mục không phát hiện gì?
- Dòng cấp quyền có **để người chốt**, không tự ghi vào tệp quyền?

Thiếu mục nào thì quay lại sửa trước khi trình.

## Tài liệu kèm

- `assets/_PERSONA_template.md` — khung chuẩn, sao ra rồi điền
- `references/vi-du-tro-ly.md` — hai ví dụ tương phản (một con khô nặng luật số, một con sáng tạo nhiều khối) và bảy bài học rút ra khi viết chúng. Đọc khi cần thấy một tệp hoàn chỉnh trông thế nào, hoặc khi bí ở mục danh sách từ chối
- `references/co-dac-biet.md` — ba cờ đặc biệt (`khoi_trong`, `du_lieu_ca_nhan`, `tranh_chap_dang_mo`) và luật riêng đi kèm từng cờ. Đọc khi Bước 3 phát hiện một trong ba tình huống đó
- `references/mo-rong-thay-vi-dung-moi.md` — khi nào mở rộng nhân cách cũ lên nhiều kênh, khi nào mới nên dựng con mới, và cách trình hai phương án cho người quản lý quyết. Đọc khi bảng kiểm báo trùng vai
- `references/tran-chi-phi.md` — trần chi phí cho một lô, báo tiền trước khi xin xác nhận, hạn mức nhà cung cấp, chống gửi trùng. Đọc khi trợ lý có quyền gửi tin/mail/đặt hàng
