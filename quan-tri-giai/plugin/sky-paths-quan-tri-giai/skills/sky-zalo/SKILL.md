---
name: sky-zalo
description: "Làm việc trên Zalo bản trình duyệt (chat.zalo.me) qua Chrome, bằng tài khoản Race Jungle hoặc tài khoản cá nhân của chủ giải: gửi tin nhắn, gửi ảnh và tệp PDF (kể cả khi không có công cụ nạp tệp), thu hồi tin cũ, đọc hội thoại, thả cảm xúc, gửi hàng loạt vào các nhóm đại lý. Dùng khi cần \"gửi Zalo\", \"gửi file vào nhóm\", \"thu hồi bản cũ\", \"nhắn nhóm đại lý\", \"gửi poster qua Zalo\", \"đọc nhóm Zalo\", \"thả tim Zalo\"."
---

# sky-zalo (phiên bản 1.2) — Làm việc trên Zalo qua Chrome

> **Phiên bản 1.2 (07/12/2026)** thêm ba mục chạy thật cho UTHG2027: tài khoản cá nhân của chủ giải (mục 3B), gửi tệp PDF khi không có công cụ nạp tệp (mục 10B), thu hồi tin cũ (mục 10C).

> **Phiên bản 1.1 (05/09/2026)** sửa bốn lỗi của bản 1.0, phát hiện khi chạy thử thật: bộ chọn tin nhắn sai, mở hội thoại không ăn, khái niệm "tin của mình" sai khi đổi tài khoản, và `navigate` chiếm thẻ của người dùng.

## 0. Nguyên tắc

- Zalo **không có giao diện lập trình chính thức** cho nhóm trò chuyện cá nhân. Mọi việc qua trình duyệt.
- Đường chạy được: **tiện ích Claude in Chrome** (`mcp__claude-in-chrome__*`) — đọc được cấu trúc trang nên nhanh và chính xác.
- Zalo trên Chrome của Tổng giám đốc Đặng Đức **mặc định dành cho Claude làm việc**. Đóng thẻ Zalo không cần xin phép — tin nhắn đã đồng bộ trên máy chủ.
- Câu chữ Tổng giám đốc đưa thì **giữ nguyên từng chữ**. Không viết tắt.

## 1. Bước 1 — Dọn phiên Zalo đang mở

Zalo chỉ cho **một phiên trình duyệt hoạt động mỗi tài khoản**. Còn phiên khác đang giữ thì thẻ mới hiện hộp thoại **"Bạn đang mở Zalo trên một Tab khác"** kèm nút **Kích hoạt**.

⛔ **Nút Kích hoạt không bấm được bằng mã.** Đã thử ba cách đều hỏng: bấm theo toạ độ, tìm nút theo chữ rồi `.click()`, bắn chuỗi sự kiện chuột tổng hợp. Zalo chỉ nhận cú bấm thật.

**Thứ tự:**

1. Mở thẻ mới trước (bước 2). Không thấy hộp thoại thì bỏ qua cả bước 1.
2. Thấy hộp thoại thì dọn: `computer_resolve_access` + `computer_request_access` cho `com.google.Chrome`, rồi `computer_request_full_control`. Trong Chrome bấm **Cmd + Shift + A**, gõ `Zalo`, đóng các thẻ tiêu đề bắt đầu bằng `Zalo`. Xong `computer_release_full_control` ngay.
3. Nhắc người dùng đóng cả **ứng dụng Chrome dạng Zalo** nếu có — nó dùng chung hồ sơ Chrome nên vẫn tranh phiên.

## 2. Bước 2 — Mở chat.zalo.me trong THẺ MỚI

⛔ **Luôn `tabs_create_mcp` trước, rồi `navigate` kèm `tabId`.** Gọi `navigate` không kèm `tabId` sẽ **chiếm một thẻ đang có của người dùng** — đã lỡ đẩy thẻ zBusiness của Tổng giám đốc sang Zalo. Lỡ thì `navigate` với `url: "back"` để trả về.

Trang tải rất chậm. **Chờ ít nhất 5 giây**, rồi kiểm bằng số phần tử:

```javascript
await new Promise(s=>setTimeout(s,5000));
JSON.stringify({
  tieuDe: document.title,
  canKichHoat: /Kích hoạt/.test(document.body.innerText),
  soHoiThoai: document.querySelectorAll('[class*="conv-item"]').length
})
```

`soHoiThoai` bằng 0 nghĩa là **chưa tải xong**, không phải không có hội thoại. Chờ rồi đọc lại. Lỗi này lặp đi lặp lại — đừng vội kết luận.

## 3. Bước 3 — Xác minh đúng tài khoản Race Jungle

**Bắt buộc.** `document.title` phải là **"Zalo - Race Jungle"**. Ra "Zalo - Dang Duc" là tài khoản cá nhân. Đối chiếu thêm bằng ảnh chụp: ảnh đại diện góc trên bên trái phải là biểu tượng Race Jungle.

Không khớp thì dừng, chụp màn hình, hỏi Tổng giám đốc. **Không tự đăng nhập, không tự đổi tài khoản.**

## 3B. Khi chủ giải bảo gửi bằng Zalo của chính họ

Chrome của mỗi chủ giải có thể đăng nhập tài khoản Zalo CÁ NHÂN, không phải Race Jungle. Ví dụ ngày 07/12/2026, `document.title` ra "Zalo - <tên chủ giải>". Khi đó:
- Được làm tiếp nếu chủ giải đã nói rõ gửi từ tài khoản của họ, và tên nhóm khớp với tên họ nói. Ghi vào bộ nhớ dự án: chủ giải gọi nhóm nào bằng tên gì (ví dụ "nhóm Lead MKT" là nhóm Zalo "Lead MKT SP").
- Không tự đổi tài khoản, không tự đăng nhập.

## 4. Bộ chọn ĐÚNG (bản 1.0 sai chỗ này)

| Thứ cần lấy | Bộ chọn đúng | Bản 1.0 |
|---|---|---|
| Dòng hội thoại thanh bên | `[class*="conv-item"]` | đúng |
| **Dòng tin nhắn** | `[class*="chat-message"]` | ~~`chat-item`~~ → luôn ra 0 |
| Bong bóng tin | `[class*="message-frame"]` | thiếu |
| Tên người gửi | `.truncate` trong dòng tin | đúng |
| Cảm xúc đã có | `[class*="reacts-list"]` | thiếu `[class*=]` |
| Bảng chọn cảm xúc | `[class*="reaction-emoji-icon"]` | thiếu `[class*=]` |
| Giờ gửi | `[class*="sendTime"]` | thiếu |
| Ô soạn tin | `#richInput` | đúng |
| Ô tìm kiếm | `#contact-search-input` | đúng |

```javascript
window.__rj = {
  items: () => [...document.querySelectorAll('[class*="conv-item"]')]
    .filter(el => !el.parentElement.closest('[class*="conv-item"]')),
  rows: () => [...document.querySelectorAll('[class*="chat-message"]')]
    .filter(el => !el.parentElement.closest('[class*="chat-message"]')),
  ten(el){ const L = el.innerText.normalize('NFC').split('\n').map(s=>s.trim()).filter(Boolean);
    return L.find(x => /^[(\[]/.test(x)) || L[0]; },
  gio(el){ const L = el.innerText.normalize('NFC').split('\n').map(s=>s.trim()).filter(Boolean);
    return L.find(x => /phút|giờ|ngày|Vài giây/.test(x)) || ''; },
  phut(el){ const g = this.gio(el);
    let m = g.match(/(\d+)\s*phút/); if (m) return +m[1];
    m = g.match(/(\d+)\s*giờ/);    if (m) return +m[1]*60;
    if (/Vài giây/.test(g)) return 0;
    return 99999; },
  nguoiGui(){ const rs = this.rows(); let ht = null; const out = [];
    for (const el of rs){ const t = el.querySelector('.truncate');
      if (t && t.textContent.trim()) ht = t.textContent.trim().normalize('NFC');
      out.push({el, nguoi: ht || '?'}); }
    return out; },
  coCamXuc: el => !!el.querySelector('[class*="reacts-list"]'),
  thoiGian(el){ const t = el.querySelector('[class*="sendTime"]'); return t ? t.textContent.trim() : ''; },
  laNhom: n => /Gom\s*Nh|Nhóm VIP RJ/i.test(n),
  NHANSU: /^(D\s|Dang Duc|Đặng Đức|RJ\b)/
};
```

⚠️ **Chuẩn hoá chữ tiếng Việt ở CẢ HAI VẾ.** Zalo trả về dạng tổ hợp. Quên `.normalize('NFC')` thì `Nhóm` không khớp `Nhóm`, `VỰA BIB` không khớp `VỰA BIB`, `Sương Nguyễn` không khớp `Sương Nguyễn`. Đã mắc **ba lần trong một phiên**, kể cả với chuỗi do chính mình gõ ra.

## 5. Lọc rẻ trước khi mở nhóm

**Đọc giờ trên thanh bên trước, đừng mở từng nhóm.** Mỗi dòng có sẵn nhãn thời gian ("35 phút", "4 giờ"). Với việc kiểu "ai mới trả lời trong 2 tiếng", cách này rút **27 nhóm xuống còn 1**.

Danh sách dựng ảo. **Cuộn cho tới khi số nhóm ngừng tăng VÀ đã chạm đáy**, không thì gom thiếu (lần đầu chỉ ra 17 trên 27):

```javascript
const R = window.__rj;
R.box = [...document.querySelectorAll('div')].find(d =>
  d.scrollHeight > d.clientHeight + 100 && d.clientWidth > 300 && d.clientWidth < 400 && !d.className);
const gom = new Map(); let truoc = -1, dung = 0;
R.box.scrollTop = 0; await new Promise(s=>setTimeout(s,700));
for (let i = 0; i < 90; i++){
  R.items().forEach(el => { const n = (R.ten(el)||'').normalize('NFC');
    if (n && R.laNhom(n)) gom.set(n, {n, gio: R.gio(el), phut: R.phut(el)}); });
  if (gom.size === truoc) dung++; else { dung = 0; truoc = gom.size; }
  R.box.scrollTop += 250; await new Promise(s=>setTimeout(s,260));
  if (R.box.scrollTop + R.box.clientHeight >= R.box.scrollHeight - 5){
    if (dung >= 3) break;
    await new Promise(s=>setTimeout(s,700));
  }
}
R.box.scrollTop = 0;
```

## 6. Mở đúng hội thoại

⛔ **Bấm bằng sự kiện chuột tổng hợp KHÔNG mở được hội thoại.** Bản 1.0 dùng cách đó trong vòng lặp; kết quả là mọi nhóm đọc lại đúng nhóm cũ, cả vòng 10 nhóm báo "không ai trả lời" trong khi thực tế có.

⛔ **Toạ độ đọc bằng `getBoundingClientRect()` bị cũ** sau khi danh sách đổi. Phải chụp màn hình mới rồi đọc toạ độ từ ảnh.

Mỗi nhóm:

1. Gõ **không dấu** vào `#contact-search-input` (dùng bộ đặt giá trị gốc của `HTMLInputElement` + phát sự kiện `input`).
2. **Chụp màn hình**, đọc toạ độ dòng kết quả.
3. Bấm bằng `mcp__claude-in-chrome__computer` → `left_click` tại toạ độ vừa đọc.
4. Chờ 3 giây, **chụp màn hình kiểm tên nhóm trên thanh tiêu đề**.
5. Đọc `rows()`. Ra 0 thì chờ thêm rồi đọc lại — mở xong vẫn cần thời gian dựng tin.

## 7. "Tin của mình" KHÔNG dùng được khi đổi tài khoản

⛔ Lỗi nặng nhất của bản 1.0. Các tin đẩy poster trong nhóm đại lý do **tài khoản cá nhân Đặng Đức** gửi. Nhìn từ **tài khoản RJ Hotline**, chúng hiện như tin của người khác, tên `Dang Duc`. Nên mốc "tin poster của mình" **không tồn tại** ở tài khoản này, và hàm `cuaToi()` của bản 1.0 luôn trả về sai.

**Thay bằng mốc thời gian.** Hỏi Tổng giám đốc khoảng thời gian (ví dụ "2 tiếng đổ lại"), lọc theo `phut()` ở thanh bên rồi đối chiếu `thoiGian()` của từng dòng tin.

Loại người nhà Race Jungle bằng `NHANSU` — tên bắt đầu bằng `D ` hoặc `Dang Duc`. Lưu ý cùng một người có thể hiện tên khác nhau ở từng nhóm (`D Lê Tiến Đức Runner` ở nhóm này, `Tiến Đức Lê` ở nhóm khác). Nghi ngờ thì chụp màn hình xem cho chắc.

## 8. Thả cảm xúc

```javascript
window.__rj.thaTim = async function(el){
  const r = el.getBoundingClientRect();
  for (const t of ['mouseover','mousemove','mouseenter'])
    el.dispatchEvent(new MouseEvent(t,{bubbles:true,view:window,clientX:r.x+60,clientY:r.y+10}));
  await new Promise(s=>setTimeout(s,600));
  const tim = [...el.querySelectorAll('[class*="reaction-emoji-icon"]')]
    .find(e => /\/-heart/.test(e.textContent||''));
  if (!tim) return 'khong thay nut';
  const b = tim.getBoundingClientRect();
  for (const t of ['pointerover','pointerenter','mouseover','pointerdown','mousedown','pointerup','mouseup','click'])
    tim.dispatchEvent(new MouseEvent(t,{bubbles:true,cancelable:true,view:window,
      clientX:b.x+b.width/2, clientY:b.y+b.height/2}));
  await new Promise(s=>setTimeout(s,1000));
  return 'da bam';
};
```

Mã cảm xúc: **tim là `/-heart`**, **thích là `/-strong`**. Tổng giám đốc dùng lẫn hai chữ này — **hỏi rõ trước khi làm hàng loạt**.

⛔ **KHÔNG GỠ ĐƯỢC.** Bấm lại chỉ **cộng thêm**, không phải bỏ đi. Đã đo: một thành hai thành ba. Vì vậy:

- **Luôn kiểm `coCamXuc()` trước.** Đã có thì bỏ qua.
- Bắn nhầm thì **dừng ngay**, báo người dùng gỡ tay. Đừng bấm chữa.
- Mỗi lần thả xong phải **chụp màn hình xác nhận** đúng tin.

## 9. Gõ tiếng Việt có dấu

```javascript
const ed = document.getElementById('richInput');
ed.focus();
document.execCommand('insertText', false, 'nội dung có dấu đầy đủ');
```

Giữ nguyên dấu. Gõ bằng công cụ bàn phím thì hay mất dấu. Gửi bằng phím `Return` qua `mcp__claude-in-chrome__computer`. **Soi ô nhập trước khi bấm gửi.**

## 10. Gửi ẢNH hiện trong khung trò chuyện

Ô đính tệp sẵn có của Zalo ra **thẻ tệp**, người nhận phải bấm tải. Muốn ảnh hiện thật thì tự dựng ô chọn tệp rồi bắn sự kiện dán:

```javascript
document.querySelectorAll('#rjpick').forEach(e => e.remove());
const inp = document.createElement('input');
inp.type='file'; inp.id='rjpick'; inp.multiple=true; inp.accept='image/*';
inp.setAttribute('aria-label','RJ chon anh de dan');
inp.style.cssText='position:fixed;top:120px;left:400px;z-index:99999;width:320px;height:40px;background:#fff;border:2px solid red';
document.body.appendChild(inp);
```

2. `mcp__claude-in-chrome__find` với `file input labelled RJ chon anh de dan` để lấy mã tham chiếu.
3. `mcp__claude-in-chrome__file_upload` nạp tệp vào mã đó. Đường dẫn trong `/mnt/user-data/outputs/...`. Tối đa **10 MB mỗi lượt**.
4. Đọc ngược ra rồi dán:

```javascript
const files = [...document.getElementById('rjpick').files];
const dt = new DataTransfer(); files.forEach(f => dt.items.add(f));
const ed = document.getElementById('richInput'); ed.focus();
ed.dispatchEvent(new ClipboardEvent('paste',{bubbles:true,cancelable:true,clipboardData:dt}));
await new Promise(s=>setTimeout(s,3500));
document.getElementById('rjpick').remove();
```

5. Chụp màn hình thấy đủ ảnh trong khung xem trước → `focus()` ô nhập → `Return`.
6. Bốn tệp cỡ 1,2 MB mất khoảng một phút. Chờ và kiểm tra đã gửi xong.

Muốn gửi **tệp gốc** (đại lý tải về đăng lại, không bị nén) thì dùng ô đính tệp sẵn có qua `find` + `file_upload`.

## 10B. Gửi TỆP (PDF) khi phiên làm việc KHÔNG có `file_upload`

Phiên chạy trên máy chủ đám mây có thể không có công cụ nạp tệp vào Chrome. Đường đã chạy thật ngày 07/12/2026 (tệp PDF 120 KB, đúng mã băm SHA-256 sau khi chuyển):

1. Mã hoá tệp thành base64. Ghi thành CSV một cột, dòng đầu là `g`, mỗi dòng sau 40.000 ký tự, mọi ô trong ngoặc kép.
2. Đưa CSV lên Google Drive qua trình kết nối Drive, vào một thư mục RIÊNG TƯ. Drive tự đổi thành Google Trang tính. Không chia sẻ công khai.
3. Mở trang tính đó trong một thẻ `docs.google.com`. Chạy `fetch('/spreadsheets/d/<ID>/gviz/tq?tqx=out:csv')`, bỏ ngoặc kép, ghép các dòng, giải base64, so SHA-256 với tệp gốc.
4. Chèn một nút vào trang. Bấm nút bằng `computer` → `left_click`, vì trình duyệt chỉ cho mở cửa sổ khi có cú bấm thật. Nút chạy `window.open('https://chat.zalo.me/')` rồi cứ 1,5 giây `postMessage({rjpdf:1,b64,name},'*')` trong 60 giây.
5. Trong thẻ Zalo mới, gắn `addEventListener('message',…)` để nhận dữ liệu. Mở nhóm theo mục 6.
6. Dựng `new File([bytes], name, {type:'application/pdf'})`, cho vào `DataTransfer`, rồi phát sự kiện `paste` trên `#richInput`.
7. Chụp màn hình thấy "1 file" ở khung xem trước, rồi bấm mũi tên gửi.
8. Đóng cả thẻ Zalo lẫn thẻ trang tính.

Lưu ý: tên tệp phải là tên sạch, đúng như người dùng muốn người nhận thấy. Mỗi lần gửi, ghi vào bộ nhớ dự án giờ gửi, tên nhóm và bản số mấy.

## 10C. Thu hồi tin hoặc tệp đã gửi

Chỉ làm khi người dùng yêu cầu rõ ("thu hồi bản cũ"). Thu hồi xong là mất với mọi người trong nhóm, không lấy lại được.

1. Gửi bản mới TRƯỚC, kiểm bản mới đã lên nhóm rồi mới thu hồi bản cũ.
2. Rê chuột (`hover`) lên bong bóng tin cũ. Hiện ba nút nhỏ bên trái bong bóng; bấm nút `…`.
3. Trong menu, bấm **"Thu hồi"** (chữ đỏ). KHÔNG bấm "Xóa chỉ ở phía tôi", vì nút đó chỉ xoá ở máy mình, người khác vẫn thấy.
4. Chụp màn hình thấy dòng "Tin nhắn đã được thu hồi" đúng chỗ tin cũ.

## 11. Bước cuối — Dọn dẹp

**Đóng thẻ Zalo** bằng `tabs_close_mcp` ngay khi xong. Có xin quyền điều khiển màn hình thì `computer_release_full_control` trước khi kết thúc. **Không đụng vào các thẻ khác của người dùng.**

## 12. Báo cáo

Báo theo nhóm: làm gì, ở đâu, lúc mấy giờ, nhóm nào bỏ qua và vì sao. Sai chỗ nào nói thẳng chỗ đó, kèm việc người dùng cần làm tay.

## 13. Những đường đã thử và KHÔNG dùng

- **Thư viện không chính thức (zca-js).** Độc chiếm phiên đăng nhập — mở Zalo trên trình duyệt là ngắt, và ngược lại. Tài liệu của chính nó cảnh báo có thể bị khoá tài khoản. Tài khoản Race Jungle là đường dây nóng, không đánh đổi.
- **Zalo Official Account.** Chính thức nhưng chỉ nhắn được với người đã tương tác với Official Account, **không vào được nhóm trò chuyện cá nhân**.
- **Điều khiển máy tính vào ứng dụng Chrome.** Chạy nền không bấm được vào trong trang (cả trang chỉ là một khối vẽ với hệ trợ năng macOS); chế độ chiếm màn hình thì người dùng không làm việc được, chậm gấp ba, và tệp ra dạng thẻ chứ không thành ảnh.
- **Ứng dụng Chrome để tách tài khoản.** Không tách được — nó dùng chung hồ sơ Chrome nên chung dữ liệu đăng nhập, chung tiện ích, và với Claude vẫn là **một** trình duyệt. Muốn tách thật phải tạo **hồ sơ Chrome riêng** rồi cài tiện ích Claude trong hồ sơ đó.