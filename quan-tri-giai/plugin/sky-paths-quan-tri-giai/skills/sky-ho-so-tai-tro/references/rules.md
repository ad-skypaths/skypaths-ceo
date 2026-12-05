# Quy tắc bắt buộc khi dựng hồ sơ tài trợ RJ

## Không bịa
- Chỉ dùng **thông tin nhãn đã kiểm chứng** (từ trang web chính thức / tìm hiểu bằng Chrome) + **quyền lợi RJ thật sự làm được** + **số liệu RJ chuẩn** (credibility-stats, race-calendar). Không chắc → hỏi người dùng hoặc bỏ mục đó.
- KHÔNG bê số liệu từ bài chào hàng/PDF/Gamma cũ (chỉ tham khảo khung). Lịch giải/số vận động viên theo `race-calendar.md`.
- Gán đúng ngành sản phẩm của nhãn (lỗi hay gặp: gán "dinh dưỡng" cho nhãn lót giày).

## Mỗi báo giá 1 nhãn hàng
Không nhét nhãn hàng khác vào báo giá của một nhãn: không ghép logo hoặc sản phẩm của đối thủ vào phần đề xuất, phần quyền lợi, hay ảnh minh hoạ của nhãn đang chào.

**Ngoại lệ đã chốt (11/09/2026): ba trang "Hệ sinh thái đối tác" (màn 06-07-08).** Ba trang này cố ý liệt kê TOÀN BỘ nhà tài trợ và đối tác đã đồng hành, kể cả nhãn cùng ngành với nhãn đang chào — mục đích là chứng minh độ tin cậy, không phải so sánh sản phẩm. Không lọc, không bỏ bớt.

## Quy ước số
- Cam kết tối thiểu; KHÔNG dùng "~" hay "≈"; thay "≥" bằng dấu "+" sau số (ví dụ "600+", "2.000 người").
- Tiền: "triệu" / "tr" (ví dụ "800 triệu", "50tr/giải").
- Từ v6.4 bộ dựng **tự dò** dấu "~" và "≈" trong phần chữ hiển thị và cảnh báo khi chạy.

## Liên hệ (trang kết) — ĐÚNG 2 NGƯỜI, không hơn
Từ 23/07/2026 trang liên hệ chỉ còn **hai đầu mối**. Trương Hoài Dương và Kim Tuyền đã nghỉ — không được để tên họ trong bất kỳ hồ sơ nào.

| Vai trò | Tên | Thư điện tử | Điện thoại / Zalo / WhatsApp |
|---|---|---|---|
| Tổng giám đốc | Mr Đặng Đức | ceo@racejungle.com | {{SKY_SEC:SDT_TGD}} |
| Giám đốc tiếp thị | Ms Đông Anh | info@racejungle.com | {{SKY_SEC:SDT_CMO}} |

Số 333… chỉ là đường dây nóng cho vận động viên — KHÔNG dùng làm liên hệ trong hồ sơ tài trợ.

## Tông giao diện & thiết kế
- Bộ trang cuộn dọc, cuộn dừng đúng từng màn, mỗi màn tràn màn hình, song ngữ Anh/Việt hoặc chỉ tiếng Việt. Phông chữ: Anton (tiêu đề) + Be Vietnam Pro (thân). Khoảng cách dòng tiêu đề **1.18** (dấu tiếng Việt không đè nhau).
- Chọn tông giao diện theo nhãn hàng: **tối/cao cấp** (xám than + màu nhấn vàng/đồng) cho nhãn tài trợ tên giải cao cấp/thực phẩm bổ sung/phục hồi; **sáng/tươi** (trắng + xanh) cho nông nghiệp/thực phẩm sạch.
- Logo 2 bên ảnh đầu trang cân chiều cao; logo nền trắng phải gỡ nền (xem logos-and-images.md).
- ⚠️ **BẪY BẢN IN:** Chrome khi in xét `@media(max-width:...)` theo bề rộng **CỬA SỔ**, không theo khổ `@page`. Chrome chạy ngầm trên macOS ép cửa sổ tối thiểu **500 pixel**, nên mọi luật dành cho điện thoại LỌT vào bản in. Hậu quả đã gặp: 4 ảnh cảnh co nhỏ và lệch chiều cao trong tệp tài liệu di động. Bất cứ khi nào thêm luật `@media(max-width:...)` cho ảnh, PHẢI thêm luật đối ứng trong `@media print` kèm `!important`.
- ⚠️ **GHÉP LẠI BỘ DỰNG LÀM MẤT PHẦN SỬA RIÊNG CHO NHÃN.** Lịch giải, tiêu đề màn 10 và banner Training Camp phải khai ở **CONFIG NHÃN** (`RACES_OVERRIDE`, `SEASON_EYEBROW`, `SEASON_TITLE`, `SEASON_SUB`, `CAMP_LINE=""`), đừng sửa thẳng vào phần dữ liệu chuẩn — lần ghép sau là mất. Bộ dựng DỪNG nếu số giải không khớp tiêu đề.
- Điện thoại: khuôn mẫu bộ dựng đã có @media (hàng → cột). **Từ v6.4.1 khung ảnh trên điện thoại BÁM THEO TỈ LỆ ẢNH GỐC** thay vì ép chiều cao cố định, nên không còn cắt vào chủ thể. Bắt buộc soi bằng `scripts/mobile_check.py` trước khi giao — xem `image-rules.md` mục 4.
- **Khối ảnh GIỮ bo góc 14–16 pixel, viền 1 pixel và đổ bóng** (Tổng giám đốc chốt 11/09/2026). Các bản tài liệu trước ghi "khối ảnh để MỞ, bo góc 0" — câu đó SAI so với thiết kế đã duyệt, đã bỏ. Luật số 3 chỉ nói về BỀ RỘNG, không nói về bo góc.

## 3 lỗi Đức đã chê — PHẢI tránh
1. **Thiết kế lộn xộn** → bố cục sạch như Lecka.
2. **Ảnh hoặc định vị sai sản phẩm của khách** → đúng ngành, đúng sản phẩm, không chung chung.
3. **Bề rộng nội dung không đồng nhất giữa các màn** (lỗi gốc: trang kizunaekiden.com/sponsor).

### Luật số 3 nói chi tiết — MỘT BỀ RỘNG DUY NHẤT CHO CẢ TRANG
Mọi màn phải canh nội dung trong **cùng một khung `.fullwrap`** (`width:100%; max-width:1180px; margin:0 auto`) nằm trong `section{padding:64px 7vw}`. Không màn nào được rộng hơn hoặc hẹp hơn màn khác.

- Màn có nền màu thì cho **NỀN** tràn mép, nhưng **NỘI DUNG** vẫn nằm trong `.fullwrap`.
- Cụm logo ở màn mở đầu cũng phải nằm trong `.fullwrap`, không được canh theo mép lề trong.
- Bảng đặt trong khung `overflow:auto`; **KHÔNG** dùng `position:sticky` cho `<th>` khi bảng nằm trong khung cuộn (gây khoảng trắng và đè hàng đầu — lỗi Kizuna).

### CÁCH KIỂM ĐÚNG (cách cũ ghi trong tài liệu là SAI)
❌ **Cách SAI, đã dùng suốt nhiều bản:** đo `getBoundingClientRect().width` của các thẻ `<section>`. Mọi `<section>` đều rộng đúng 100 phần trăm cửa sổ nên phép đo này **LUÔN cho kết quả bằng nhau**, kể cả khi nội dung bên trong lệch 471 pixel. Đây là lý do lỗi lọt qua hàng chục lần nâng cấp.

✅ **Cách ĐÚNG:** đo khung **bên trong** từng màn, và đo ở màn hình **rộng hơn 1.372 pixel** (dưới ngưỡng đó lỗi không lộ ra):

```js
// Dán vào Console của Chrome khi đang mở bản dựng, cửa sổ rộng 1920 pixel.
const w=[...document.querySelectorAll('section')].map((s,i)=>{
  const inner=s.querySelector('.fullwrap')||s.querySelector('.row')||s.querySelector('.manif')||s.firstElementChild;
  const r=inner.getBoundingClientRect();
  return {trang:i+1, le_trai:Math.round(r.left), be_rong:Math.round(r.width)};
});
console.log('Số bề rộng khác nhau:', new Set(w.map(x=>x.be_rong)).size);
console.log('Số lề trái khác nhau:', new Set(w.map(x=>x.le_trai)).size);
console.table(w);
```

**Đạt = cả hai con số đều bằng 1.** (Trừ lớp `.bg` của màn mở đầu, vốn cố ý tràn toàn màn hình.)

Số đo thật của bản v6.4 so với bản cũ:

| Bề rộng cửa sổ | Bản cũ (v6.3) | Bản v6.4 |
|---|---|---|
| 1920 pixel | 4 bề rộng · 4 lề trái | **1 · 1** |
| 1440 pixel | 4 bề rộng · 4 lề trái | **1 · 1** |
| 1280 pixel | 3 bề rộng · 3 lề trái | **1 · 1** |

## Lưu đầu ra đúng chỗ
- Khi bắt đầu một nhãn mới, tạo `RJ Sponsor/(20xx) <NHÃN>/01 · Tiếp cận & Đề xuất/` và `RJ Sponsor/(20xx) <NHÃN>/_build/`.
- Bắt buộc có tệp `KHUNG PROPOSAL — <NHÃN> (<DANH VỊ>).md` trong `01 · Tiếp cận & Đề xuất/`, theo `brand-brief-template.md`.
- Tệp KHUNG là nguồn bàn giao: ghi nguồn tìm hiểu, đề bài, quyền lợi, Give–Get, điểm chưa chốt, đường dẫn deploy, ngày cập nhật và trạng thái thương vụ. Không để các quyết định này chỉ nằm trong bộ dựng/mã.
- HTML + PDF gửi khách để trong `01 · Tiếp cận & Đề xuất/`; bộ dựng, bộ ảnh và ảnh phát sinh để trong `_build/`.
- Bản dựng chép vào mã đường dẫn của trang đối tác, rồi **bàn giao skill `deploy-git-to-vercel`** để lên bản chạy thật (3 cổng: Tổng giám đốc soát trên máy → chốt phiên bản `vN.M` → đẩy lên Git). Skill này KHÔNG tự deploy. Sau khi `deploy-git-to-vercel` xong, cập nhật đường dẫn đang chạy + **số phiên bản** + ngày vào tệp KHUNG và CRM/ghi chú nếu có.
