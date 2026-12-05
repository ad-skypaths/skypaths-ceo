---
name: "rj-bao-cao-an-toan-dnf"
description: "Ngày đua: quét an toàn một vòng (Zalo trạm, y tế, quét cuối, dữ liệu Running Connect), lập bảng DNF và người đáng lo đủ thông tin, rồi nhờ Running Connect cập nhật."
---

# Báo cáo an toàn và bỏ cuộc (DNF) trong ngày đua

Dùng khi anh Đức bảo "check an toàn một vòng", "báo cáo DNF", "nhờ Timing cập nhật trên RC". Dựng từ Ultra Trail Cao Bằng 2026 (28/11/2026).

Chữ dùng: DNF = bỏ cuộc (không hoàn thành) · DNS = không xuất phát · RC = Running Connect, đơn vị tính giờ (hệ thống Timing Connect) · người quét cuối = SWEEP.

## 0. Luật
- Không viết tắt khi báo anh Đức; giải thích chữ tắt ở lần đầu.
- Mọi tin gửi Zalo mở đầu `[Trợ lý khối Tính giờ của anh Đức]`. Chỉ gửi khi anh Đức đã bảo gửi.
- KHÔNG tự sửa trên Timing Connect. Việc đổi trạng thái (DNF, DNS) nhờ RC làm trong nhóm tính giờ.
- Không tự quyết DNS hay dừng một vận động viên: ghi "chờ anh Đức chốt".
- Số điện thoại chỉ đưa vào bảng báo anh Đức và nhóm nội bộ (y tế, tính giờ). Không đưa số căn cước, địa chỉ.
- Một tab Zalo, đóng ngay khi xong.

## 1. Nguồn dữ liệu (đọc đủ cả 5 — THIẾU MẪU DNF LÀ CHƯA XONG)
0. **Bảng trả lời mẫu đăng ký DNF — ĐỌC ĐẦU TIÊN, mọi lượt**: Google Sheet "UTCB2026 - Bieu mau dang ky DNF - Race Data control & ranking_20261121_v1 (Câu trả lời)", mã `11SWyeLRGk8vFYpu0Y8KMJIioSBTPPB_WFiad_COP6U0`, trang "Câu trả lời biểu mẫu 1" (đọc `A1:Z200` bằng Google Sheets). Cột: dấu thời gian, đã cắt chip, đã báo tình nguyện viên, số đeo, họ tên, số giấy tờ (KHÔNG chép ra ngoài), điện thoại, thư, cự ly, trạm đăng ký DNF, cách về. Bỏ dòng thử (bib 9999, ngày trước giải). Giải khác: tìm trên Drive `title contains 'DNF'` loại biểu mẫu và bảng "(Câu trả lời)".
   - Đối chiếu số đeo với tên và cự ly trên RC: người chạy hay ghi nhầm dải số (28/11: chị Nguyễn Thị Dự ghi 9154, đúng là 8154 cự ly 100KM). Lấy bib theo RC, ghi rõ "mẫu ghi X".
   - Số điện thoại trong mẫu dùng thay số hỏng trên RC.
   - "Cách về = xe Ban Tổ chức" → báo y tế (Sơn) điều xe nếu chưa thấy trong nhóm trạm.
   - Người bỏ cuộc báo trên Zalo mà không có trong mẫu → ghi "chưa điền mẫu", nhắc trạm cho điền.
1. **Dữ liệu RC mới nhất**: tệp `~/Downloads/<MÃ GIẢI>_rc_export_<số>.json` (do quy trình Live 60 phút xuất; cũ hơn 75 phút thì chạy lại theo skill rj-timing-live-quan-tri mục 1). Đọc bằng python trên máy anh Đức qua osascript. Khoá: `at`, `runners[]` với `bib, name, cat, g, age, st, stt, reason, phone, eph, cp[[trạm, giờ]]`.
2. **Zalo nhóm trạm** (thẻ `CHECKPOINT.<GIẢI>`): quét danh sách hội thoại, lấy nhóm có tin trong 90 phút; đọc 6–8 tin cuối. Tin DNF thường do y tế (Sơn) hoặc trưởng vùng báo, kèm ảnh số đeo.
3. **Nhóm y tế** (`UTCB.Y tế giải 2026`), **nhóm người quét cuối** (`Utcb: sweeper`), **nhóm tính giờ** (`Utcb: Tính giờ Cổng Đích`), nhóm vận động viên từng cự ly.
4. **Hệ quản trị Race Jungle** khi cần số người thân, nhóm máu: script chỉ đọc trong `RJ Marketing/Support/He support v3/` (mẫu `_zSW_tra_2_bib_sau_quet_<ngày>.py`: `/bibs` → `registrationId` → `/registrations`).

## 2. Phép kiểm trên dữ liệu RC
- Vận động viên `st != running` (DNF, DNS, DSQ) kèm `reason`.
- Người ở sau người quét cuối: lấy trạm xa nhất của SWEEP từng cự ly; vận động viên đang chạy chưa có lượt đọc ở trạm đó hoặc xa hơn.
- Chỉ có giờ `S-…` (xuất phát mặc định) mà không có lượt đọc nào sau đó trong khi người quét cuối đã qua trạm đầu → nghi không xuất phát hoặc mất chip.
- DNF báo trên Zalo hoặc trong mẫu DNF mà RC vẫn `running` → cần nhờ RC ghi (giờ lấy theo dấu thời gian của mẫu).
- DNF đã ghi nhưng có thêm lượt đọc sinh lúc bấm ghi (ví dụ CP1 lượt 2 giờ lạ) → nhờ RC xoá (bẫy đã gặp 28/11).
- Số điện thoại hỏng: `8.40…E+11` = số lỗi; 9 chữ số → thêm số 0; `84…` → `0…`.
- Vị trí người quét cuối mỗi cự ly (trạm, giờ) để báo kèm.

## 3. Bảng báo anh Đức (bắt buộc đủ cột)
| Bib | Họ tên | Cự ly | Trạng thái trên RC | Có trong mẫu DNF (giờ, bib mẫu ghi) | Thực tế (nguồn, giờ) | Trạm, giờ | Lý do | Điện thoại / người thân | Cách về | Đã xử lý | Việc cần làm |

Nhóm dòng: (1) DNF mới chưa có trên RC, (2) DNF đã có trên RC nhưng còn lỗi, (3) người đáng lo (sau người quét cuối, không có lượt đọc), (4) DNS đã có. Thêm một dòng vị trí người quét cuối từng cự ly. Ghi rõ giờ của dữ liệu RC.

## 4. Nhờ RC cập nhật (gửi vào nhóm tính giờ)
Mẫu, mỗi ý một dòng, xuống dòng bằng Shift+Enter:
```
[Trợ lý khối Tính giờ của anh Đức] Nhờ Running Connect cập nhật trên hệ thống (số liệu lúc HH:MM ngày DD/MM):
- Bib X Họ tên (cự ly): DNF tại <trạm> khoảng HH:MM, <lý do>. Nhờ ghi DNF, không thêm lượt đọc ở trạm nào
- Bib Y …: lượt đọc <trạm> lúc HH:MM:SS là sai (sinh khi ghi DNF), nhờ xoá
- Bib Z …: <vấn đề>. Nhờ kiểm … Chưa đổi trạng thái khi anh Đức chưa chốt
- Làm xong nhờ báo lại trong nhóm giúp anh
```
Kiểm tên nhóm ở ô soạn tin (placeholder "tin nhắn tới …") trước khi gõ; kiểm đủ số dòng trước khi Enter; chụp lại tin đã gửi.

## 5. Sau khi gửi
- Lượt kiểm sau (30–60 phút): xuất lại dữ liệu RC, đối chiếu từng dòng đã nhờ; dòng chưa xong thì nhắc lại.
- Người đáng lo chưa liên lạc được quá 30 phút: báo anh Đức đề xuất gọi số người thân và báo đội y tế, người quét cuối.

## 5b. Khi có người ghi nhầm — cảnh báo NGAY trên HAI nhóm (luật anh Đức 28/11/2026)
Ghi nhầm gồm: số đeo trong mẫu DNF không khớp tên/cự ly trên RC; số đeo trạm báo trên Zalo sai; dòng ghi tay trên Timing Connect sai (trạm, giờ, lượt đọc sinh thêm).
- Gửi cảnh báo vào CẢ HAI nhóm: nhóm tính giờ (`Utcb: Tính giờ Cổng Đích`) VÀ nhóm Running Connect (`UTCB, UTHG x RunningConnect`). Không cần chờ hỏi lại — anh Đức đã cho phép sẵn cho loại tin này.
- Mẫu:
```
[Trợ lý khối Tính giờ của anh Đức] CẢNH BÁO GHI NHẦM:
- Nguồn: <mẫu DNF / nhóm trạm / ghi tay Timing Connect>, lúc HH:MM:SS ngày DD/MM
- Đã ghi: bib X — <tên, cự ly, trạm>
- Đúng là: bib Y — <tên, cự ly> (đối chiếu theo <tên / cự ly / ảnh>)
- Nhờ: ghi/sửa cho bib Y, KHÔNG ghi cho bib X
```
- Không nói chắc "bib X là người khác" khi chưa tra; chỉ nêu dải số của cự ly.
- Ghi dòng cảnh báo vào bảng báo anh Đức (cột "Đã xử lý": đã cảnh báo 2 nhóm lúc HH:MM); lượt sau kiểm RC đã sửa chưa.

## 6. Lỗi đã gặp
- Ghi DNF trên Timing Connect tự thêm lượt check-in ở trạm đã chọn (8091 bị thêm CP1 lượt 2 lúc 00:10:51).
- Hồ sơ thiếu số 0 đầu số điện thoại → RC báo "gọi không được vì số sai".
- Đọc Zalo bằng mã: tin của chính mình không có tên người gửi, đừng gán nhầm tên.
- Tìm nhóm theo tên: kết quả đầu có thể là liên hệ cá nhân trùng tên (CP5, M4) → kiểm tên nhóm trước khi gõ.