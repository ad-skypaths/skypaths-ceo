# Trần chi phí cho trợ lý có hành động tốn tiền thật

Đọc tệp này khi trợ lý đang tạo có quyền **gửi tin nhắn tính phí, gửi mail hàng loạt, đặt hàng,
tạo mã giảm giá, hoặc bất cứ hành động nào biến thành hoá đơn**.

## Vì sao mục này tồn tại

Vòng thử skill đã lộ ra một lỗ mà bảng kiểm ban đầu không có: **Để chạy thử làm mặc định là chưa đủ.**

Con số cụ thể từ một ca thật: gửi tin nhắn thương hiệu (ZNS) khoảng **800đ/tin**. Danh sách khách
**33.000 người**. Nghĩa là **một lệnh xác nhận sai cho toàn bộ danh sách là hoá đơn ~26,4 triệu
đồng** — và nó đã được xác nhận đúng cách, đúng cú pháp, đúng quyền. Chế độ chạy thử không chặn được, vì
người vận hành *có ý định* gửi; họ chỉ không định gửi cho **33.000 người**.

Cùng ca đó còn một cạm bẫy thứ hai: gói mail đang dùng giới hạn **300 mail/ngày**. Nghĩa là kế hoạch
"gửi mail cho 33.000 khách" **không chạy được như hình dung** — nhưng không ai phát hiện ở bước
thiết kế, chỉ phát hiện khi lô gửi đứt giữa đường và một phần khách nhận, một phần không.

Bài học: **200 tin và 33.000 tin hiện đi qua cùng một câu xác nhận.** Đó là chỗ hỏng.

## Bốn thứ phải viết vào nhân cách

**1. Trần cho một lô.** Một con số cụ thể, viết trong tệp. Ví dụ: *"một lô ≤ 500 người nhận;
vượt trần thì trợ lý dừng và xin duyệt riêng, kể cả khi đã có `--yes`."* Trần là để **cái sai lớn
không đi qua cùng cửa với cái sai nhỏ**.

**2. Báo chi phí dự kiến TRƯỚC khi hỏi xác nhận** — số người nhận × đơn giá = tổng tiền. Người
duyệt phải thấy con số tiền, không phải thấy chữ "gửi?". Xác nhận mà không biết mình đang duyệt bao
nhiêu tiền thì không phải xác nhận.

**3. Ghi rõ hạn mức của nhà cung cấp** (bao nhiêu tin/mail mỗi ngày, mỗi tháng) và luật:
**nếu lô lớn hơn hạn mức ngày thì phải chia lô có kế hoạch**, không gửi tràn rồi để đứt giữa đường.
Lô đứt giữa đường tệ hơn lô chưa gửi, vì nó tạo ra tình trạng một nửa khách biết một nửa không.

**4. Chống trùng lặp.** Nếu đã có tiến trình tự động gửi (tiến trình hỏi định kỳ, tác vụ hẹn giờ, nhận báo tự động từ hệ thống khác), trợ lý phải kiểm
xem người nhận **đã được gửi trong khoảng thời gian gần chưa**. Gửi tay chồng lên gửi tự động là
tính phí hai lần và khách nhận hai tin giống nhau. Ca thật: hai tiến trình chạy 10 phút/lần và một
người gửi tay cùng lúc.

## Cạm bẫy đi kèm: hai trợ lý cùng có quyền gửi

Nếu bảng kiểm "trùng vai" phát hiện hai trợ lý cùng đọc một khối **và cùng có quyền gửi**, đó không
chỉ là chuyện trả lời lệch nhau — **nó là gửi trùng và tính phí hai lần.** Trong ca đó, mở rộng một
nhân cách lên hai kênh an toàn hơn dựng hai nhân cách, vì trần chi phí và luật chống trùng nằm ở
**một** tệp thay vì hai tệp có thể trôi khỏi nhau.

## Kiểm tra trước khi bàn giao

- Có **một con số trần** cụ thể trong tệp, không phải chữ "cẩn thận"?
- Chi phí dự kiến được báo **trước** khi hỏi xác nhận?
- Hạn mức nhà cung cấp có được ghi, kèm luật chia lô?
- Có luật chống gửi trùng với tiến trình tự động?
- Nếu có hai trợ lý cùng quyền gửi trên một khối — đã nêu rủi ro tính phí hai lần?
