# Trùng vai: mở rộng con cũ, hay dựng con mới?

Đọc file này khi bảng kiểm phát hiện trợ lý đang tạo chồng lấn với một trợ lý đã có.

## Mặc định nên nghiêng về MỞ RỘNG

Một persona sống được ở nhiều channel với nhiều phạm vi khác nhau — vì persona (tính nết + skill)
và phạm vi (khối được đọc) là hai trục khác nhau. Nên khi phát hiện chồng lấn, câu hỏi không phải
"đặt tên con mới là gì" mà **"đây có thật là một vai mới, hay là một cửa mới vào cùng một vai?"**

**Ba lý do nghiêng về mở rộng:**

**Luật ở một chỗ thì không trôi.** Hai persona cùng khối nghĩa là hai bản luật. Sáu tháng sau chúng
sẽ khác nhau, và không ai biết bản nào đúng. Một persona hai channel thì luật nằm ở một file.

**Trả lời không lệch nhau.** Hai trợ lý cùng đọc một khối sẽ trả lời khác nhau cho cùng một câu hỏi
— khác về giọng, khác về chỗ nhấn, thỉnh thoảng khác về kết luận. Người dùng không biết tin con nào,
và niềm tin vào cả hệ thống giảm.

**Nếu có quyền gửi thì tránh được gửi trùng.** Đây là lý do nặng nhất khi trợ lý có hành động tốn
phí: hai con cùng quyền gửi trên một khối là **tính phí hai lần** và khách nhận hai tin. Trần chi
phí nằm ở một file thì siết được; nằm ở hai file thì một file bị nới là hở cả hai.

## Khi nào thì DỰNG MỚI mới đúng

**Tính nết thật sự khác.** Không phải "khác chút" — khác đến mức một tông duy nhất không phục vụ
được cả hai. Nếu một bên cần khô và chính xác còn bên kia cần gợi mở, hãy thử **tính nết hai tầng**
trong một persona trước ("khô ở X, gợi mở ở Y"); chỉ tách khi cách đó vẫn không đủ.

**Danh sách từ chối xung đột.** Nếu vai A phải được làm điều mà vai B bị cấm, thì không nhét chung
được — luật cấm mà có ngoại lệ theo channel là luật sẽ bị lách.

**Cần siết SKILL, không chỉ siết KHỐI.** Đây là ca tinh tế và đáng chú ý: `_ACCESS.yaml` siết được
*khối được đọc*, nhưng **không siết được skill nào được dùng**. Nếu điều cần chặn là "con này không
được gọi skill gửi tin" trong khi con kia được, thì phải là hai persona — vì `_PERSONA.md` là chỗ
duy nhất khai skill.

**Phạm vi khối khác nhau và không lồng nhau.** Nếu hai channel đọc hai khối không liên quan, đó là
hai vai.

## Ca thật đã xử — kho vận vào Product

**Đề bài:** cần trợ lý lo kho vận (racekit, áo, bib, đồ gửi vận động viên, giao nhận nhà cung cấp).
Đề nghị ban đầu: lập khối riêng "RJ K - Kho vận" + trợ lý thứ 10.

**Bảng kiểm phát hiện:** racekit và đồ gửi vận động viên **đã nằm trong phạm vi khối Product** —
skill của Product đã bao gồm gửi đồ, racekit, drop-bag. Đây là chồng lấn thật, không phải trùng tên.

**Quyết định của người quản lý:** không lập khối mới, không lập trợ lý thứ 10. **Kho vận nằm trong
khối Product; Trợ lý Product mở rộng lên hai channel** — một cho tổ chức sản xuất, một cho kho vận.
Cùng mẫu với trợ lý tài chính sống ở hai channel.

**Cái được:** giữ số trợ lý ở 9 thay vì 10 · luật kho vận nằm cùng file với luật sản xuất, nên khi
tính số áo theo cự ly thì không phải bàn giao chéo · một chỗ để sửa.

**Cái mất, và phải nói ra:** hai mảng dùng chung một bộ nhớ luật, nên file persona dài hơn và phải
có mục riêng cho mảng kho vận. Chấp nhận được — dài hơn một mục vẫn tốt hơn hai file trôi khỏi nhau.

**Điều đáng học nhất:** đề bài đến ở dạng *"tôi muốn thêm một trợ lý"*, nhưng câu trả lời đúng là
*"anh không cần thêm trợ lý, anh cần thêm một cửa vào trợ lý đã có"*. Đừng nhận đề bài theo nghĩa
mặt chữ — hỏi lại xem vai có thật là mới không.

## Cách trình cho người quản lý quyết

Đừng tự chọn. Trình hai phương án, mỗi phương án một dòng được–mất, và nêu **đề xuất của mình** để
họ chỉ cần đồng ý hoặc bác:

> **A — mở rộng con cũ lên 2 channel** *(đề xuất)*: luật một chỗ, không lệch nhau, không gửi trùng.
> Đổi lại file persona dài hơn.
>
> **B — dựng con thứ N**: tính nết tách hẳn, siết được skill riêng. Đổi lại hai bản luật phải giữ
> đồng bộ tay, và nếu cả hai có quyền gửi thì có rủi ro tính phí hai lần.
