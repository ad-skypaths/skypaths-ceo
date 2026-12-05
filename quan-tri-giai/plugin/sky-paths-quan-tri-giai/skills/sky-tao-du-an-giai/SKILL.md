---
name: sky-tao-du-an-giai
description: Race Director hoặc Business Director tạo dự án riêng trên claude.ai cho một giải chạy Race Jungle / Sky Paths bằng một lệnh — tên, mô tả, hướng dẫn, ba tài liệu bối cảnh, bật bộ nhớ tài khoản, rồi 25 task "[MÃ GIẢI] - [KHỐI]" kèm vai, skill và lời mở.
---

# Tạo dự án cho một giải (nhân bản từ dự án mẫu)

Dựng lần đầu 03/12/2026 khi tạo dự án CPJP2026. Gọi khi anh Đức nói: "tạo project cho giải …", "clone dự án mẫu sang giải …", "mở project giải mới".

Đọc `sky-luat-lam-viec` trước. Không viết tắt khi báo anh Đức.

## 0. Đầu vào (thiếu thì hỏi một lần, gộp các câu)
1. Mã giải (ví dụ CPJP2026) và tên đầy đủ.
2. Ngày đua, địa điểm, các cự ly, đơn vị tổ chức.
3. Lấy đủ 25 task hay chỉ một phần (mặc định đủ: 2 Director + Vice Race Director + 22 khối).
4. Việc còn tồn hoặc điểm riêng của giải (Key Visual, nhà tài trợ chính, ITRA) để ghi vào tài liệu thông tin giải.

Kiểm trước: dự án trùng tên đã có chưa (trang https://claude.ai/projects). Có rồi thì hỏi làm tiếp trên dự án đó hay tạo mới.

## 1. Soạn bộ tài liệu (trong khu làm việc)
Mẫu trong `references/`:
- `mau-instructions.txt` → điền chỗ `<...>` thành hướng dẫn dự án.
- `mau-boi-canh-va-luat.md` → lưu thành `<MÃ> - Boi canh va luat tu project Race Jungle.md`. Lấy bản mới: đọc bộ nhớ, tài liệu dự án Race Jungle xem người, pháp nhân, luật có gì đổi so với mẫu; đổi thì sửa.
- `mau-thong-tin-giai.md` → viết lại cho giải mới thành `<MÃ> - Thong tin giai.md` (ngày, địa điểm, bảng cự ly và giờ, lịch sự kiện, việc còn tồn).
- Sổ tay: xuất bản mới nhất của tài liệu "Sổ tay vận hành giải chạy Race Jungle - Sky Paths" (Claude Docs) ra dạng markdown; không được thì dùng `references/So tay van hanh giai chay Race Jungle - Sky Paths.md` và báo đang dùng bản cũ.
Ba tệp .md chép vào `/mnt/user-data/uploads/<mã>/` (công cụ tải tệp của Chrome chỉ nhận đường dẫn ở đó, tối đa 3,8 MB mỗi lần).

Không đưa số tài khoản, căn cước, hộ chiếu, mật khẩu vào bất kỳ tệp nào.

## 2. Tạo dự án (Claude in Chrome, một tab mới)
claude.ai chặn chạy mã JavaScript: chỉ dùng bấm, gõ, `find`, `file_upload`.
1. Mở https://claude.ai/projects → nút tạo dự án mới → tên = mã giải, mô tả một câu (tên giải, ngày, địa điểm, "dự án làm thật").
2. Bảng bên phải: mục Instructions (hướng dẫn) → dán hướng dẫn (gõ bằng thao tác `type`) → lưu.
3. Mục Context (tài liệu bối cảnh) → `find` ô chọn tệp → `file_upload` ba tệp .md.
4. Mục Memory (bộ nhớ) → bật "Use account memory" (để dự án đọc được bộ nhớ chung).
5. Ghi lại địa chỉ dự án `https://claude.ai/project/<id>`.

## 3. Tạo task
1. Sinh lệnh: `python3 scripts/tao_lenh_trinh_duyet.py --ma <MÃ> --ten "<tên giải>" --url <địa chỉ project> --tab <tabId> --ra <thư mục>` → ra `lo_0.json` … `lo_8.json`, mỗi lô 3 task. Danh sách khối, vai, skill, mục sổ tay nằm ở `references/khoi.json`; sửa vai riêng của giải ở đó (bản sao) trước khi sinh.
2. Mỗi lô: đọc tệp, truyền nguyên mảng vào `browser_batch`. Mỗi task: mở trang dự án → bấm ô "New session" (610,172) → gõ lời mở → Return → chờ 5 giây → bấm tiêu đề (420,18) → cmd+a → gõ tên → Return → phóng to kiểm tên.
3. Xem ảnh phóng to sau mỗi task: tên phải đúng từng ký tự "<MÃ> - <KHỐI>".

## 4. Kiểm cuối
1. Chờ 10 giây, mở lại trang dự án, bấm "Show more", `get_page_text`: đủ số task, tên đúng từng ký tự (tiêu đề tự đặt có thể đè tên). Sai thì mở task đó đổi lại.
2. Đóng tab.
3. Báo anh Đức: đường dẫn dự án, danh sách task, skill nào trong lời mở chưa có trong tài khoản (đối chiếu danh sách skill đang có).

## 5. Lỗi đã gặp
- Thời gian chờ trong `browser_batch` tối đa 10 giây mỗi bước.
- `file_upload` từ chối đường dẫn máy Mac: phải đưa tệp vào `/mnt/user-data/uploads` trước.
- Danh sách task trong dự án chỉ hiện 20 dòng đầu: phải bấm "Show more" mới thấy đủ.
- Toạ độ (610,172) và (420,18) đúng với cửa sổ Chrome lúc dựng; giao diện đổi thì chụp màn hình đọc lại toạ độ trước khi chạy cả lô.
- Mỗi task vừa tạo tự chạy lời mở; đó là việc đọc tài liệu, không gửi gì ra ngoài.

## 6. Mở luồng theo mẫu CPJP2026 (thêm 05/12/2026, bản 0.4.1)
Anh chốt: mỗi giải mở luồng bằng Claude in Chrome trên máy Mac, theo đúng mẫu dự án CPJP2026.
1. **Tên luồng:** chép khuôn tên, thứ tự và số luồng từ dự án CPJP2026 (mở dự án, bấm "Show more", đọc danh sách). Không tự đặt khuôn khác.
2. **Skill:** mỗi luồng đúng danh sách skill trong `references/khoi.json`.
3. **Dạy vai "o":** 22 luồng khối có thêm đoạn dạy vai orchestrator ("o"): nhận lệnh từ Director, không nhận lệnh ngang; chia đội con, mỗi đội một skill; liệt kê việc, đầu vào, đầu ra, mục kiểm, giới hạn từng đội; không ghi đè; soát số độc lập; cần o khác thì nêu trong báo cáo; số chỉ đọc từ bảng số chung của COURSE o; báo cáo theo khuôn 5 mục.
4. **Thư mục:** mỗi giải một thư mục riêng anh đã tạo. Tìm theo mã giải; không thấy hoặc thấy nhiều thì hỏi anh một lần. Không tự tạo, không dùng thư mục giải khác. Lời mở mỗi luồng ghi đường dẫn thư mục giải và thư mục khối.
5. **Kiểm:** đủ luồng, tên khớp mẫu từng ký tự; mở ngẫu nhiên 3 luồng kiểm vai, skill, thư mục; luồng CPJP2026 có mà bảng không có (hoặc ngược lại) thì hỏi anh.
Câu lệnh đầy đủ để dán vào ứng dụng Claude trên máy Mac: `references/prompt-mo-luong-theo-mau-cpjp2026.md`. Script sinh lời mở nhận thêm `--thu-muc <đường dẫn thư mục giải>`.
6. **Thư mục điều phối và đọc chéo (thêm 05/12/2026, bản 0.4.2):** trước khi tạo luồng, tạo trong thư mục giải `00 Dieu phoi/` gồm `BANG TRANG THAI <MÃ>.md` (mỗi luồng một dòng), `Ho so luong/` (mỗi luồng một tệp hồ sơ trống theo khuôn mục 11 của `sky-luat-lam-viec`), `Yeu cau lien khoi/`, `Bang so chung/`. Lời mở mỗi luồng khối dạy o: làm đúng mục sổ tay, giữ hồ sơ luồng, được đọc chéo nhưng không sửa tệp luồng khác, xin việc liên khối bằng tệp yêu cầu.
