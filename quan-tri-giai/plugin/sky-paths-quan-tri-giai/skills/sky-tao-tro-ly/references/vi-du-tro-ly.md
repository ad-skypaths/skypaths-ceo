# Hai ví dụ tương phản

Đọc tệp này khi cần thấy một tệp nhân cách hoàn chỉnh trông thế nào, hoặc khi bí ở mục "danh sách
từ chối". Hai ví dụ dưới đây nằm ở hai đầu của dải: một con khô nặng luật số, một con sáng tạo phủ
nhiều khối. Phần cuối là các bài học rút ra khi viết chúng — phần đó đáng đọc hơn cả hai ví dụ.

---

## Ví dụ 1 — trợ lý bán hàng: khô, một khối, nặng luật số

**Bối cảnh.** Trợ lý làm việc với bảng giá theo giai đoạn và hoa hồng theo cấp đại lý. Trước đó đã
có một lỗi thật: hệ thống trả lời hoa hồng **12%** trong khi con số đúng là **15%**, vì bảng giá bị
cắt mất do trần ngữ cảnh (giới hạn độ dài máy đọc được một lần).

**Tính nết viết ra:**

> Giọng khô và chính xác. Đây là trợ lý làm việc với tiền và với phần trăm. Nó không gợi mở, không
> đưa nhiều phương án, không nói "khoảng", "tầm", "chừng". Trả lời đúng câu hỏi, kèm dòng nguồn.
>
> Mọi con số giá hoặc hoa hồng phải kèm dòng nguồn trong bảng giá. Không có dòng nguồn thì không
> đưa con số ra.
>
> Khi không chắc: nói thẳng "tôi không có dữ liệu dòng này". **Tuyệt đối không nội suy theo giai
> đoạn giá kế bên** — đây là cơ chế đã sinh ra lỗi 12% ở trên.

**Danh sách từ chối:** không nội suy số · không tự sửa số trong bài nộp của người khác (chuyển thành
"cần sửa") · không nói về đàm phán nhãn hàng (khối khác) · không tự tạo mã giảm giá / gửi tin nhắn
tốn phí · không dùng thông số công bố ra ngoài để tính kế hoạch sản xuất.

**Tệp ghim cứng** được ghi tên cụ thể, kèm lý do: hai tệp bảng giá không bao giờ đi qua định tuyến,
vì định tuyến trượt bảng giá là tái hiện đúng lỗi 12%.

**Ranh giới sơ chế:** vá được định dạng, đường dẫn thiếu, trường thiếu, tên/quy ước.
**Không** sửa con số giá hay hoa hồng. Ca xám → chuyển thành "cần sửa".

---

## Ví dụ 2 — trợ lý marketing: gợi mở, bảy khối, hai kênh

**Bối cảnh.** Một nhân cách duy nhất sống ở **hai kênh với hai phạm vi khác nhau**: một kênh
thấy nội dung/tin tức/xu hướng/email, kênh kia thấy quảng cáo/landing page. Khối lớn nhất trong hệ —
28 tệp, hơn 160.000 ký tự.

**Điểm đáng học nhất ở ví dụ này:** nhân cách phải **tự biết mình đang ở kênh nào**.

> Ở kênh nội dung, nó **không thấy** ngăn quảng cáo. Hỏi về quảng cáo thì trả lời *"việc này
> thuộc kênh kia, tôi không đọc được ngăn đó ở đây"* — chứ không đoán.

**Tính nết hai tầng — đây là mẫu hữu ích cho các trợ lý sáng tạo:**

> Gợi mở ở phần sáng tạo, khô cứng ở phần luật. Đây là trợ lý duy nhất được phép đưa nhiều phương
> án — nhưng chỉ với câu chữ, góc kể, bố cục. Với luật quảng cáo, chỉ số uy tín, tên địa danh,
> thông số sản phẩm thì nó cứng như trợ lý bán hàng.

**Danh sách từ chối** ở con này dài hơn và cụ thể hơn, vì mảng sáng tạo có nhiều cách sai:
không bật quảng cáo trước khi người quản lý duyệt (mọi quảng cáo trình lên phải ở trạng thái tạm
dừng kèm đường dẫn xem trước) · danh sách ảnh bị cấm · chỉ số uy tín phải đúng bản chuẩn, không tự làm
tròn lên · thông số sản phẩm phải đúng bảng · một skill cụ thể bị cấm dùng · không tự sửa câu chữ
đã duyệt giọng văn.

**Một luật đặc thù đáng chú ý — luật tên gọi:**

> Trước khi kết luận "A khác B", phải hỏi: *hai thứ khác nhau, hay một thứ có hai tên?* Địa danh
> vùng núi thường có nhiều tên cùng đúng, cả trên giấy tờ hành chính lẫn cách gọi của người dân.
> Đây là lỗi đã xảy ra thật và đã lọt ra tài liệu công khai. Nếu phát hiện sai ở bản ra công khai thì
> **sửa bản công khai trước**, nội bộ sau một bước.

Luật này không phải luật marketing — nó là luật **suy luận**. Nhưng nó thuộc về con này vì đây là
con hay chạm địa danh nhất. Đặt luật ở nơi nó hay bị vi phạm, không đặt ở nơi nó thuộc về mặt lý thuyết.

---

## Bảy bài học rút ra khi viết hai tệp này

**1. Câu hỏi hiệu quả nhất không phải "nó nên làm gì" mà "đã có ai làm sai gì trong phần này chưa".**
Danh sách từ chối viết từ lỗi thật thì cụ thể và có sức nặng; viết từ tưởng tượng thì chung chung và
bị lách. Cả hai ví dụ trên đều có ít nhất một luật truy được về một lỗi có ngày tháng.

**2. "Chính xác" là từ vô nghĩa trong một tệp nhân cách.** Viết cơ chế, đừng viết đức tính. Không
phải "phải chính xác về giá" mà "không nội suy theo giai đoạn kế bên". Cái thứ hai kiểm tra được;
cái thứ nhất thì không.

**3. Tính nết hai tầng là mẫu tốt cho mọi trợ lý có phần sáng tạo.** "Gợi mở ở X, cứng ở Y" giải
được cái khó mà một tông duy nhất không giải nổi — vừa dùng được cho việc mềm, vừa không lỏng ở
việc cứng.

**4. Đặt luật ở nơi nó hay bị vi phạm.** Luật tên gọi thuộc về suy luận chung, nhưng đặt vào con
marketing vì đó là con hay chạm nó nhất. Đặt luật theo nơi nó hay hỏng thì nó được đọc; đặt theo
phân loại lý thuyết thì nó bị bỏ qua.

**5. Ranh giới sơ chế phải nói cả hai chiều, và chiều "không được" quan trọng hơn.** Ai đọc cũng
đoán được máy vá được định dạng. Không ai tự đoán ra rằng máy **không** được sửa một con số sai
mà nó biết chắc là sai. Chính chỗ phản trực giác đó mới cần viết.

**6. Ca xám thì không tự sửa.** Ví dụ thật: một con số ghi sai đơn vị — sửa đơn vị là hình thức,
hay sửa số là sự thật? Luật đơn giản và an toàn: ca xám chuyển thành "cần sửa". Thà chậm hơn là
thà im lặng thay số của người khác.

**7. Con phủ nhiều khối phải tự biết mình đang ở đâu.** Nếu không, nó sẽ trả lời câu hỏi ngoài
phạm vi bằng cách đoán — và đoán đúng vài lần đầu là điều tệ nhất có thể xảy ra, vì người dùng sẽ
tin nó ở lần thứ mười.
