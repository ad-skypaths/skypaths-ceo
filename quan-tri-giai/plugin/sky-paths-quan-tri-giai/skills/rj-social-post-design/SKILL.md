---
name: rj-social-post-design
description: "(version 6) THIẾT KẾ (chỉ thiết kế, KHÔNG làm nội dung) poster / bài đăng mạng xã hội cho các giải chạy Race Jungle theo hệ khung thiết kế đã được Tổng giám đốc duyệt. Gồm: chọn ảnh gốc theo 2 tiêu chí, luật GIỮ FULL BODY (không cắt mất bàn chân), chia khối ngầm để đặt thành phần, bố cục theo kích thước (ngang/vuông/dọc), luật căn đối xứng, danh sách thành phần thông điệp, xử lý ảnh (xoá watermark/logo chìm, không đè lên nhân vật). Dùng khi cần dựng poster/post cho Ultra Trail Cao Bằng, Cúc Phương Jungle Paths, Cát Tiên Jungle Paths, Ultra Trail Hà Giang, Fansipan Sky Paths — kể cả poster ưu đãi cá nhân hoá cho VĐV/KOL/đại lý."
---

# rj-social-post-design (v6) — Thiết kế post/poster Race Jungle

## 0. Phạm vi
- Kỹ năng này CHỈ THIẾT KẾ, **KHÔNG LÀM NỘI DUNG**. Nội dung (chữ, caption, thông điệp) do bên khác cung cấp; kỹ năng nhận nội dung đã có làm đầu vào và dựng thiết kế.
- Task gắn với kỹ năng: **RJ M - Design** (giữ nguyên tên như Tổng giám đốc gõ).

## 1. Nguyên tắc chung (theo yêu cầu Tổng giám đốc)
- KHÔNG viết tắt trong chữ hiển thị cho người đọc.
- File mới đặt phiên bản ở cuối tên, KHÔNG ghi đè file cũ; file cũ chuyển vào folder "Old + tên chủ đề".
- Hỏi trước khi giả định; chỉ làm đúng phạm vi được duyệt; KHÔNG tự đăng fanpage.
- ⛔ **KHÔNG CHE NHÂN VẬT (luật quan trọng nhất về bố cục):** không khối/thành phần nào của poster được đè lên người trong ảnh — chi tiết + bước kiểm tra bắt buộc ở **LUẬT TỐI CAO mục 3**.
- ⛔ **GIỮ FULL BODY:** ảnh có đủ người thì không được cắt mất bàn chân — chi tiết ở **mục 3b**.
- ⛔ **Kiểm tra đè khối bằng MÁY (Playwright + ô đỏ), cấm canh bằng mắt** — chi tiết ở **mục 3c**.
- ⛔ **KHÔNG để khoảng trắng vô nghĩa** và **không lặp mãi một kiểu nền tối** — chi tiết ở **mục 5d**.
- Xuất PNG; trình Tổng giám đốc duyệt trước khi gửi. Dựng thử 1 ảnh cho duyệt trước khi làm cả bộ; soát từng ảnh bằng mắt.

## 2. Chọn ảnh gốc — 2 tiêu chí quan trọng
1. **ĐẸP**: hùng vĩ, cảnh sắc; nhân vật đẹp và chuyên nghiệp trong cách ăn mặc hoặc trong hành động được quay/chụp lại.
2. **CHÍNH XÁC & ĐA DẠNG**: sát với nội dung poster được cung cấp; đa dạng ảnh sử dụng; có thể phối NHIỀU ảnh cắt ghép vào chung 1 poster; giảm độ lặp lại của những ảnh đã từng dùng trước đó.
- Với poster cá nhân hoá (VĐV/KOL/đại lý): quét kho ảnh theo số bib + tên người ở các giải (dùng chéo giải khi quảng bá giải khác). Tìm nhanh: folder KOL/VĐV theo bib trong "Highlight KOLs VDVs" (có thể là .zip cần giải nén); Google Drive fullText search theo số bib (OCR bắt bib trong ảnh); tra RJ_CRM_Data_MASTER.xlsx lấy số bib từng giải. Mỗi poster MỘT bối cảnh khác nhau; lập BẢNG CHỌN (contact sheet đánh số M01, M02...) trình Tổng giám đốc chọn TRƯỚC khi render.
- **Quy trình duyệt ảnh tiết kiệm (đã dùng 31/08/2026):** kho ảnh giải thường là `.jfif` (JPEG đổi đuôi, PIL/ImageMagick đọc bình thường). Dựng CONTACT SHEET đánh số (chữ vàng ở góc mỗi ô, ghi kèm NGANG/DỌC + kích thước px) → xuất file NHỎ để CEO duyệt nhanh, tiết kiệm; CEO trả về danh sách ảnh OK; chỉ kéo FULL-RES những ảnh được duyệt để canh crop. **Lưu ý staging (máy CEO → container):** file phải nằm trong FOLDER ĐÃ KẾT NỐI (vd Downloads) mới `device_stage_files` được — KHÔNG stage được từ thư mục scratch `$HOME` (ngoài `mnt/`) của máy. Chuyển `.jfif` → `.jpg` và hạ kích thước (cạnh dài ~2200px) bằng PIL ngay trên máy CEO trước khi stage để nhẹ.
- Bối cảnh nền: ưu tiên rừng/địa hình/đêm đa dạng; **tránh ảnh chạy đường bê tông** (theo chỉ đạo CEO) trừ khi được yêu cầu.

## 3. Xử lý ảnh trước khi dựng
- **Xoá watermark/logo chìm có sẵn trong ảnh gốc** (vd "CH Alpha ULTRA TRAIL CAO BANG" góc dưới) bằng cách clone vùng nền sạch lân cận đè lên, có feather cho tự nhiên — trước khi đặt thành phần.
- ⛔ **LUẬT TỐI CAO — KHÔNG CHE NHÂN VẬT:** TUYỆT ĐỐI KHÔNG để BẤT CỨ khối nào của poster (panel, card, bảng giá, cụm GIẢM %, logo, mã, CTA, dải nền mờ...) đè/che lên NHÂN VẬT trong ảnh (nhân vật chính VÀ người phụ rõ mặt). Mọi khối chữ/logo/bảng CHỈ được đặt trên VÙNG NỀN TRỐNG (trời, rừng, đường, nền không có người).
  - Với ảnh có người: **crop để dồn nhân vật hẳn về MỘT PHÍA**, phía đối diện là nền trống để đặt khối. Ưu tiên ảnh 1 nhân vật chính + một bên nền trống; ảnh nhiều người rải khắp khung thì phải crop tách hoặc BỎ ảnh đó.
  - **BƯỚC KIỂM TRA BẮT BUỘC (làm trước khi xuất từng poster):** nhìn kỹ đúng vùng sẽ đặt khối (vd panel trái, card góc) — nếu có BẤT KỲ người nào (kể cả tay/chân/gậy/thiết bị của họ) trong vùng đó → crop lại cho tới khi vùng đó SẠCH người, rồi mới render. Render xong soát lại bằng mắt lần nữa. KHÔNG bỏ qua bước này.
- **LUẬT CẮT ẢNH (crop) NHÂN VẬT — bắt buộc:**
  1. Cắt phải **ĐỦ NGƯỜI, ĐỦ TOÀN THÂN** — KHÔNG cắt cụt đầu/chân/thân nhân vật; crop xấu (zoom lẹm, cắt ngang người) là KHÔNG chấp nhận.
  2. Nếu là **ĐÁM ĐÔNG** thì phải giữ được **PHẦN LỚN đám đông**, không cắt lẻm vài người.
  3. Nhân vật (hoặc cụm nhân vật chính) nên **chiếm ~1/2 bức ảnh** — đủ lớn, rõ, cân đối; không để nhân vật quá nhỏ hoặc quá sát mép.
  4. **Nếu nhân vật ở TRUNG TÂM khung** (không dồn được về một phía mà vẫn đủ toàn thân) → KHÔNG dùng panel/card che ngang người; phải chuyển sang **STYLE KHỐI TRÊN / DƯỚI / LỆCH** (thông điệp ở dải trên + dải dưới, hoặc lệch góc), chừa GIỮA cho người. Panel/card một bên CHỈ dùng khi nhân vật đã dồn hẳn về phía đối diện và còn đủ toàn thân.

## 3b. LUẬT GIỮ FULL BODY & CẮT ẢNH (CEO chốt 01/09/2026 — BẮT BUỘC)
- ⛔ **Khi ảnh gốc có TOÀN BỘ nhân vật (full body) thì poster PHẢI giữ nguyên full body.** Không được cắt mất bàn chân; không được cắt hay che mất BẤT KỲ bộ phận nào của nhân vật (đầu, tay, chân, bàn chân, gậy trekking đang cầm).
- Ảnh bị cắt cụt ngang ống chân / mắt cá / bàn chân là LỖI, nhìn rất xấu — CEO đã bác nhiều lần.
- Nếu khung buộc phải cắt (ảnh cận, hoặc khung không chứa nổi toàn thân): **chỉ được cắt từ BỤNG TRỞ LÊN** (giữ nguyên đầu + thân trên), và phải hạn chế tối đa. TUYỆT ĐỐI không cắt ở đoạn đầu gối → bàn chân.
- **Cách làm đúng (bắt buộc, không canh bằng mắt):** phủ LƯỚI TOẠ ĐỘ lên ảnh gốc (đường dọc mỗi 250px + đường ngang mỗi 200px, có nhãn số), đọc ra `y_đỉnh_đầu` và `y_bàn_chân`, `x_trái` và `x_phải` của nhân vật (tính cả gậy và tay giơ). Vùng cắt phải chứa trọn `[y_đỉnh_đầu − lề, y_bàn_chân + lề]`, trong đó **lề dưới ≥ 3% chiều cao khung đích** để còn thấy mặt đất dưới chân.
- **Watermark chìm nằm ở GÓC DƯỚI TRÁI** (khoảng x 30–500, y ở 10% cuối ảnh). Cách xoá đúng: **cắt theo trục X — bắt đầu crop từ L ≥ 520**. KHÔNG được cắt bớt CHIỀU CAO để giấu watermark, vì làm vậy sẽ cắt mất bàn chân.
- Nếu một ảnh KHÔNG THỂ vừa giữ đủ bàn chân vừa bỏ được watermark (nhân vật hoặc gậy lấn sang trái quá x=520) → **BỎ ảnh đó, chọn ảnh khác**. Không thoả hiệp bằng cách cắt cụt chân.

## 3c. CÁCH KIỂM TRA "KHÔNG ĐÈ LÊN NHÂN VẬT" — ĐO BẰNG MÁY, CẤM CANH BẰNG MẮT (CEO chốt 01/09/2026)
Canh bằng mắt đã làm sai nhiều lần (thẻ kính đè lên tay giơ của VĐV). Quy trình BẮT BUỘC gồm 3 bước, làm TRƯỚC khi xuất file:

**Bước 1 — Lấy toạ độ THẬT của mọi khối.** Sau khi dựng HTML, chạy Playwright và đọc `getBoundingClientRect()` của từng khối phủ lên ảnh (panel, card, band, dải chéo, hộp kính, cột chữ...):
```python
boxes = pg.evaluate('''() => {
  const out=[];
  document.querySelectorAll('div,table,span').forEach(el=>{
    const c = el.className;
    if (typeof c !== 'string') return;
    if (!/\b(card|band|pnl|col|rib|gl|tag|strip|pf)\b/.test(c)) return;
    const r = el.getBoundingClientRect();
    if (r.width < 8 || r.height < 8) return;
    out.push({c, x:Math.round(r.x), y:Math.round(r.y), w:Math.round(r.width), h:Math.round(r.height)});
  });
  return out; }''')
```

**Bước 2 — Vẽ các khối đó thành Ô ĐỎ mờ đè lên ẢNH NỀN (chưa có chữ) rồi NHÌN.** Chỉ cần một ảnh kiểm tra cho cả bộ:
```python
ov = Image.new("RGBA", bg.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
for b in boxes:
    d.rectangle([b["x"], b["y"], b["x"]+b["w"], b["y"]+b["h"]],
                fill=(255,0,0,95), outline=(255,0,0,255), width=5)
Image.alpha_composite(bg.convert("RGBA"), ov).save("check.jpg")
```
Nếu bất kỳ ô đỏ nào chạm vào người (kể cả ĐẦU NGÓN TAY, gậy, giày) → chưa đạt.

**Bước 3 — Sửa bằng SỐ, không sửa bằng cảm giác.** Đọc từ ảnh kiểm tra ra `x_phải_nhân_vật` (hoặc `x_trái`), rồi tính lại tham số crop:
- Khối bên PHẢI bắt đầu tại `X_khối` ⇒ yêu cầu `x_phải_nhân_vật ≤ X_khối − 36px`.
- Khối bên TRÁI kết thúc tại `X_khối` ⇒ yêu cầu `x_trái_nhân_vật ≥ X_khối + 36px`.
- Dịch nhân vật sang trái `Δ` pixel trên poster ⇒ tăng `L` thêm `Δ / tỉ_lệ` pixel trên ảnh gốc (tỉ_lệ = 1350 / size).
- Nếu dịch hết cỡ mà vẫn không đủ chỗ (nhân vật dang tay rất rộng) → THU HẸP KHỐI (giảm chiều rộng thẻ/panel) hoặc ĐỔI SANG ẢNH KHÁC. KHÔNG được để chạm.
- Lặp lại Bước 1–2 sau mỗi lần sửa cho tới khi SẠCH.

**Ghi nhớ:** bố cục nào mà ảnh và khối nằm ở hai vùng tách hẳn nhau (viền tạp chí, split sáng, ảnh trên · dải dưới, giấy kem + polaroid) thì KHÔNG THỂ đè lên nhân vật — ưu tiên các bố cục này khi nhân vật dang tay rộng hoặc chiếm gần hết khung.

## 4. Chia KHỐI NGẦM để đặt thành phần
Khi design, chia ngầm bức ảnh thành các khối để dễ đặt thành phần. **Các nét chia KHÔNG hiển thị ra** — chỉ để căn.

### 4a. Poster NGANG hoặc VUÔNG — chia lưới ô (3x3, 4x4, hoặc 5x5 cho vuông)
- **Nhân vật bên trái**: kéo bức ảnh sang trái để nhân vật chiếm trung tâm NỬA TRÁI; cụm ưu đãi + GIẢM + tài trợ sang PHẢI; bảng giá giữ ở dưới-phải. Các thành phần này nằm trên nền ảnh hùng vĩ (không có nhân vật).
- **Ảnh mà phía bên trái của nhân vật đẹp và kích thích cảm xúc**: làm NGƯỢC lại — đẩy các thành phần sang bên TRÁI, để nhân vật chiếm trung tâm NỬA PHẢI.
- **Ảnh khung cảnh / flycam trên cao / hùng vĩ (không có nhân vật rõ)**: căn các thành phần thông điệp vào GIỮA.

### 4b. Poster DỌC (bất kể kích thước)
- Nhân vật hoặc khung cảnh đẹp nằm ở TRÊN.
- Các thành phần quan trọng dàn ngang ở TRÊN CÙNG, dưới dãy logo giải — chiếm **không quá 20%** chiều dọc trên cùng.
- **30% dưới cùng**: các thông điệp và mô tả CTA của poster.
- **50% ở giữa-trên**: phải là NHÂN VẬT.

## 5. Luật căn ĐỐI XỨNG (chọn cách căn khi đặt thành phần)
- **Căn giữa các khối** được ưu tiên hàng đầu (khối trái đối với khối phải).
- Từng phần trong mỗi khối cũng cần cân đối.
- Các khối trên–dưới: nội dung nên đối xứng ở trung tâm (đối xứng qua điểm, hoặc qua đường trung tuyến chia đôi poster theo chiều dọc/ngang).
- Nhân vật đối xứng với cảnh và với thông điệp trong các khối.

## 5b. STYLE THIẾT KẾ POSTER — BẮT BUỘC chọn & nêu rõ 1 style trước khi dựng
Mỗi poster PHẢI theo 1 trong các style dưới đây (khi trình duyệt phải NÊU RÕ đang dùng style nào). Bộ style đã được Tổng giám đốc duyệt (31/08/2026); có thể làm nhiều style cho một chiến dịch để chọn:

- **Style 1 — Card đáy giữa:** ảnh nền tràn khung; cụm hero (kicker + THÔNG ĐIỆP CHÍNH trong vệt cọ vàng + tên giải + dàn tài trợ + "và nhiều nhà tài trợ khác") căn GIỮA phía trên; **card frosted ở ĐÁY GIỮA** chứa mã + bảng giá co gọn + CTA + dòng phụ (Zalo OA...). An toàn, cân đối, dễ đọc — hợp ảnh flycam/hùng vĩ căn giữa.
- **Style 2 — Đối xứng qua tâm:** cụm ưu đãi (kicker + THÔNG ĐIỆP CHÍNH + tài trợ) ở **GÓC TRÁI-TRÊN** (thu nhỏ); **card giá ở GÓC PHẢI-DƯỚI**; chừa khoảng giữa cho cảnh/nhân vật. Đối xứng qua điểm trung tâm — hợp ảnh có nhân vật/điểm nhấn ở giữa hoặc một phía.
- **Style 3 — Panel dọc bên trái:** một **panel màu (xanh đậm/tối) trong mờ phủ ~46% bên TRÁI** chứa toàn bộ chữ + bảng + CTA + tài trợ; ảnh chiếm phần PHẢI. Kiểu tạp chí, sang trọng — hợp ảnh dọc hoặc nhân vật lệch phải.
- **Style 4 — Editorial:** THÔNG ĐIỆP CHÍNH (vd "GIẢM 29%") cỡ **RẤT LỚN ở đỉnh** trên gradient tối; **bảng giá GỌN, CĂN GIỮA ở đáy (KHÔNG full-width — full-width làm cột giãn, thừa khoảng trắng)** + 2 nút CTA sát bảng; dàn tài trợ ngay trên bảng. Nổi bật, mạnh — hợp ảnh có chiều sâu/đường dẫn ở giữa.

Nguyên tắc chung mọi style: KHÔNG đè thành phần lên nhân vật chính (mục 3); căn đối xứng (mục 5); đủ bộ thành phần thông điệp (mục 6); **bảng biểu co gọn, nền mờ** (mục 6.6). Có thể phối/biến tấu nhưng phải giữ các nguyên tắc này.

## 5c. BỐ CỤC ẢNH NHÂN VẬT — 3 kiểu KHÔNG-CHE-NHÂN-VẬT (đã dựng & duyệt 31/08/2026)
Khi poster dùng ẢNH NGƯỜI THẬT (vận động viên chạy), chọn 1 trong 3 bố cục dưới; luôn tuân LUẬT TỐI CAO mục 3.

- **Panel TRÁI (chủ thể dồn PHẢI):** panel tối trong mờ phủ ~41% bên trái, chứa toàn bộ chữ + bảng giá gọn + mã + CTA + tài trợ; người nằm rõ nửa phải trên nền ảnh. Dùng khi ảnh có người lệch phải, trái là nền trống.
- **Panel PHẢI (chủ thể dồn TRÁI):** gương của panel trái (gradient đảo chiều, đáy chú thích đảo về trái); người nằm rõ nửa trái, panel phải. Dùng khi cảnh đẹp/người lệch trái.
- **Band TRÊN (chủ thể GIỮA-DƯỚI):** dải tối trong mờ ~42% trên cùng, bố cục ĐỐI XỨNG: **cụm thông điệp ở TRÁI-TRÊN** (kicker + GIẢM % trong vệt cọ + mã KM29 + dòng mùa giải + Zalo OA) và **bảng giá so sánh giai đoạn ở PHẢI-TRÊN**. Bảng để **TRONG SUỐT (không nền)**, chữ SÁNG có đổ bóng đặt thẳng trên nền tối tự nhiên của ảnh — TUYỆT ĐỐI KHÔNG dùng dòng giá tuyệt đối kiểu "Chỉ từ X → Y" (xem **LUẬT HIỂN THỊ GIÁ mục 6.7**). Người ở giữa-dưới, nền trên tối. Hợp ảnh ĐÊM (đèn pin) / trời đêm sẵn hoặc ảnh có trời/đường trống phía trên. ĐÁY để trống — KHÔNG che chân; địa danh/cự ly + tài trợ (kèm "và nhiều nhà tài trợ khác") đặt ở hai góc đáy chỗ KHÔNG có người.

- **ẢNH CHÂN DUNG CẬN (nhân vật chiếm gần hết bề ngang khung) — kiểu POLAROID, đã duyệt 01/09/2026:** với loại ảnh này TUYỆT ĐỐI KHÔNG dùng panel dọc, KHÔNG dùng band, KHÔNG cắt vuông — mọi mép cắt dọc đều rơi trúng ĐẦU/MẶT nhân vật, còn cắt vuông thì mất bố cục ảnh. Luật: **GIỮ NGUYÊN KHỔ ẢNH (contain, KHÔNG cắt thêm một pixel nào)**, đặt ảnh trong **khung trắng kiểu polaroid** (viền trắng dày, chú thích tên giải ở dải trắng dưới, xoay nhẹ ~2–3°, đổ bóng sâu) nằm bên PHẢI; toàn bộ chữ + bảng giá + tài trợ dồn thành CỘT bên TRÁI. Nền poster = chính ảnh đó làm MỜ mạnh + tối (~40% sáng) để ăn màu. Canvas vẫn VUÔNG 1350×1350.

CÁCH CANH CROP (bắt buộc, để không vi phạm mục 3):
- Xem ẢNH GỐC FULL trước, xác định toạ độ người (đầu, chân, TAY GIƠ, GẬY); chọn tâm crop đẩy người hẳn một phía. Mép panel/band phải NẰM NGOÀI điểm xa nhất của người (kể cả tay giơ, gậy) + chừa lề an toàn (~8–10%). Render xong SOI LẠI từng ảnh trước khi gửi.
- ⚠️ **CHỐNG MÉO ẢNH:** luôn cắt vùng ảnh nguồn ĐÚNG TỈ LỆ của ô ảnh đích rồi mới resize. Nếu vùng cắt bị kẹp về khung vuông mà vẫn resize ra khung ngang/dọc thì nhân vật BỊ KÉO GIÃN. Render xong phải kiểm kích thước ảnh nền có khớp ô đích không.
- Ảnh DỌC: crop vuông = full chiều ngang → KHÔNG đẩy người sang ngang được → bắt buộc dùng **band trên/dưới**, không dùng panel.
- Ảnh NHÓM đông (nhiều mặt rõ rải hai bên): cả hai phía đều vướng người → panel/band đều che mặt người phụ → **BỎ ảnh**, ưu tiên ảnh 1 chủ thể.
- Một bộ nên phối ≥2 kiểu bố cục (vd 3 panel + 1 band) và đa dạng gương mặt (nam/nữ); **nghiêm cấm 2 poster nền giống nhau**.

## 5d. LUẬT KHOẢNG TRẮNG & ĐA DẠNG STYLE (CEO chốt 01/09/2026 — BẮT BUỘC)
- ⛔ **Cấm khoảng trắng vô nghĩa.** Khối thông tin phải ÔM SÁT nội dung: dùng `height:auto` + căn giữa theo trục dọc, KHÔNG dùng `flex:1` / `margin-top:auto` để đẩy dải logo nhà tài trợ xuống đáy rồi để hở một mảng trống lớn ở giữa. Khoảng trống lớn không mang chức năng (điển hình là **phía trên dải logo nhà tài trợ**) là LỖI.
- Nếu còn thừa chỗ: tăng cỡ chữ, tăng cỡ ảnh, hoặc thu nhỏ chiều cao khối — không để trống.
- ⛔ **Cấm lạm dụng một kiểu nền tối đặc.** Không được ra cả bộ poster mà tấm nào cũng là "panel nền đen / xanh đen đặc chiếm nửa poster" — CEO đã bác vì "nhìn nặng và lặp".
- Mỗi bộ poster phải ĐA DẠNG style, ưu tiên hướng SÁNG và LẤY ẢNH LÀM CHÍNH. Bộ 8 style đã được duyệt 01/09/2026 (script mẫu `build_mh8b.py`):
  1. **Thẻ kính nổi** — thẻ bo tròn trong suốt (`backdrop-filter: blur`) nổi trên ảnh, chữ trắng.
  2. **Thẻ trắng** — thẻ trắng đặc bo tròn, chữ mực đậm, đổ bóng sâu, nổi trên ảnh.
  3. **Viền tạp chí** — nền giấy kem, ảnh nằm trong khung ở trên, chữ mực đậm ở dải dưới. Không khối nào chạm ảnh.
  4. **Dải chéo vàng** — ảnh tràn viền, dải vàng nghiêng ~6° đặt ở nửa trống, hộp kính chứa mã + bảng giá ở góc dưới.
  5. **Tối giản trên ảnh** — không có panel; một cột chữ trắng bên nền trống, phủ gradient tối theo CHIỀU NGANG (chỉ tối bên có chữ, không tối lên nhân vật).
  6. **Giấy kem + Polaroid** — nền giấy kem, ảnh trong khung polaroid trắng nghiêng nhẹ, cột chữ mực đậm bên trái.
  7. **Split sáng** — cột nền kem bên trái + ảnh bên phải, ngăn bằng chỉ màu cam.
  8. **Dải trắng đáy** — ảnh chiếm phần TRÊN, dải trắng đặc chiếm phần DƯỚI (viền trên màu cam). Ảnh và dải KHÔNG chồng nhau.
- Bảng giá trên nền sáng: chữ mực đậm, cột KM29 màu cam đậm; trên nền ảnh/kính: chữ trắng có đổ bóng, cột KM29 màu vàng.

## 6. Các thành phần NỘI DUNG THÔNG ĐIỆP (đủ bộ, theo thứ tự ưu tiên)
1. Logo chủ thể; logo bên tổ chức hoặc sở hữu chính; logo đối tác chính phối hợp.
2. Logo các nhà tài trợ chính (đặt ngay DƯỚI cụm THÔNG ĐIỆP CHÍNH).
3. **1 THÔNG ĐIỆP CHÍNH** (vd: giảm giá, sắp hết thời gian, mới mở, đang sắp hết, KOLs nào cũng tham gia...).
4. Đối tượng tác động (vd: nhóm nào, ai cần, điều kiện gì...).
5. Thời gian tác động (từ lúc nào đến lúc nào, giờ cụ thể nếu có).
6. Các mô tả hoặc so sánh (vd: bảng giá, cách dùng) — **BẢNG BIỂU CO GỌN (bắt buộc)**: chỉ giữ các cột thật cần thiết; chiều cao hàng nhỏ (padding dọc tối thiểu, ~1.5–2px); cỡ chữ vừa đủ đọc chứ không to (số ~11–14px); tổng thể bảng chiếm ÍT diện tích, KHÔNG lấn/che ảnh; **nền bảng trong mờ (frosted)** thay vì nền solid; chỉ tô nổi bật CỘT ưu đãi chính (giá sau khi giảm). **KHÔNG dàn bảng full-width trong card/panel rộng** (làm các cột giãn ra, thừa khoảng trắng vô lý giữa cột) — thu hẹp card/panel ÔM SÁT bảng (hoặc để bảng width auto căn giữa) và giảm padding ngang của ô để các cột sát nhau. **KHUNG/CARD chứa bảng phải ÔM SÁT bảng (width theo nội dung), KHÔNG bọc chung bảng + các cụm chữ thông điệp (CTA, Zalo OA, ghi chú...) trong 1 khung RỘNG HƠN bảng** — vì khi đó chữ thông điệp rộng hơn bảng, trông mất cân đối. Các cụm chữ phải ĐÚNG BẰNG bề ngang bảng và CÂN ĐỀU hai bên với bảng (cùng trục giữa, cùng lề trái–phải). Nếu bảng QUÁ NHỎ so với các khối khác (khó cân đối) → **PHÓNG TO chữ trong bảng** (số + nhãn to lên) cho bảng cân với hero — vừa cân đối vừa làm khoảng trắng trong ô nhỏ đi (thay vì thu nhỏ mọi thứ theo bảng bé). Câu CTA / dòng chữ dài trong khung: **chủ động NGẮT DÒNG (`<br>`) theo cụm ý** (vd tách ở dấu "—"), KHÔNG để tự wrap gãy chữ giữa cụm (kiểu "ghi danh / ngay!"). Giữ nguyên cấu trúc cụm mã riêng nếu có.
7. Mô tả phụ hoặc ghi chú cần thiết khác.
- Poster cá nhân hoá KHÔNG được lược bỏ thành phần nào của bộ chuẩn (tài trợ + "và nhiều nhà tài trợ khác", bảng giá, mã riêng + thời hạn, địa danh + cự ly).

## 6.7. LUẬT HIỂN THỊ GIÁ (bắt buộc — CEO chốt 01/09/2026)
- ⛔ **KHÔNG KHOE / KHÔNG SHOW GIÁ TUYỆT ĐỐI trần trụi trên poster.** CẤM dòng kiểu **"Chỉ từ X đ → Y đ"** (giá thấp nhất → cao nhất). Khoe giá tuyệt đối vừa phản cảm vừa lộ giá trần.
- ✅ CHỈ được thể hiện ưu đãi theo 1 trong 2 cách: **(a) SO SÁNH GIỮA CÁC GIAI ĐOẠN** — bảng đối chiếu cột GIÁ WEB / EARLY BIRD / KM29 (−29%), tô nổi cột KM29 để thấy KM29 rẻ hơn cả Early Bird; hoặc **(b) GHI % GIẢM** (vd "GIẢM 29%"), không kèm con số tiền cụ thể nào ngoài bảng so sánh.
- Bảng so sánh vẫn theo luật bảng co gọn (mục 6.6): trong suốt/frosted, chữ vừa đủ, chỉ tô nổi cột ưu đãi. Trên nền ảnh tối (bố cục band) → bảng TRONG SUỐT hẳn, chữ SÁNG đổ bóng đặt thẳng trên nền ảnh.

## 7. Tìm thông tin thiếu
- Tự tìm các thông tin còn thiếu bằng cách **scan trước context ở các task khác** (bộ nhớ dự án, file liên quan).
- Nếu vẫn chưa rõ hoặc không có → **HỎI RÕ** các thông tin còn thiếu, chưa đủ để làm poster. **KHÔNG tự đoán.**

## 8. Frame system cố định + dữ kiện giải
- Góc trái trên: logo giải + "ORGANIZED BY" + logo Race Jungle. Góc phải trên: ngày giải / tag series.
- Ngày giải hiện hành: Ultra Trail Cao Bằng 27–29.11.2026 · Cúc Phương Jungle Paths 25–27.12.2026 · Ultra Trail Hà Giang 12–14.03.2027 (Mèo Vạc, Tuyên Quang).
- Đáy post (bản cảnh quan): ghim vị trí + tên địa danh (font script) + danh sách cự ly chữ nghiêng đậm trắng. UTCB: "Ultra trail: 160KM | 100KM / Trail: 70KM | 42KM | 25KM | 10KM". CPJP: "JUNGLE PATHS 100km | 75km | 42km | 25km / JUNGLE FUN: 10km". UTHG 2027: "ULTRA TRAIL: 125KM / TRAIL: 75KM | 55KM | 42KM | 25KM / FUN 6MIX".
- Ảnh nền chất lượng cao; tiêu đề condensed bold; vệt cọ (brush) vàng sau cụm chữ quan trọng.
- Bảng màu: UTCB vàng cỏ cháy/cam + xanh đêm, nhấn vàng. CPJP xanh rừng + cam + kem, khung ảnh hình thoi viền cam-vàng. UTHG 2027 chữ cam texture, logo mới trắng/đỏ.
- Font chính: Montserrat.

## 9. Nguồn tham chiếu (đọc trước khi làm)
- Bộ nhớ dự án: `task-rj-m-design.md`.
- Kho mẫu phong cách chuẩn: `Shared drives/03-RJ CMO/RJ Media Lưu Trữ/2026 RJ Media/Social Post - Minh Thi/`.
- Thành phẩm 2026 theo giải: `Shared drives/03-RJ CMO/Design/{CTJP2026, CPJP2026, FSP2026, UTCB2026, RJ}`.
- Kho ảnh nguồn: `Shared drives/03-RJ CMO/RJ Media Lưu Trữ/` và kho ảnh giải theo bib trong "Highlight KOLs VDVs".
- Logo: Race Jungle `03-RJ CMO/RJ Design/Kho logo RJ/Logo racejungle/`; logo giải `.../Logo giải/`; logo tài trợ/đối tác `03-RJ CMO/RJ Visual/Logo đối tác/`.
- Kho thành phẩm design đang cập nhật: Google Drive folder id `1JMU67fvbp08DWHPtbpUORUd5yLcriQ-c` ("RJ Design (update)").

## 10. Quy trình một bài
1. Nhận: giải + loại bài + phần chữ đã chốt. Thiếu thông tin → scan context / hỏi (mục 7).
2. Chọn ảnh gốc theo mục 2; xử lý ảnh theo mục 3.
3. Chia khối ngầm (mục 4) + căn đối xứng (mục 5) + đủ thành phần (mục 6) + đúng frame/màu (mục 8).
4. Xuất PNG (vuông 1:1 hoặc theo yêu cầu; bộ 4–6 ảnh nếu là album). Dựng thử 1 ảnh trình duyệt trước.
5. Trình Tổng giám đốc duyệt; KHÔNG tự đăng fanpage. Lưu thành phẩm đặt version ở cuối tên, không ghi đè.

## 11. Trạng thái cần nhớ
- Ổ cứng thiết kế (file gốc .psd/.ai, font script/brush) sẽ được bổ sung — cập nhật skill khi có.
