# CHUỖI SKY — chuỗi giải để runner tập luyện và tính điểm

Tài liệu DẠY AI · bản 1 · 05/12/2026 (giờ Việt Nam)

> Cách đọc: phần ghi **[ĐÃ CHỐT]** là lời anh nói; phần ghi **[ĐỀ XUẤT — CHƯA CHỐT]** là em soạn để anh duyệt. AI học tài liệu này **chỉ được làm theo phần đã chốt**; gặp phần chưa chốt thì hỏi chủ giải, không tự áp.

---

## 1. Chuỗi Sky là gì [ĐÃ CHỐT]

1. Chuỗi Sky là **một chuỗi giải để runner tập luyện và tính điểm**.
2. **Mỗi giải trong chuỗi làm tinh gọn, nhưng vẫn đầy đủ công việc của một giải chuyên nghiệp.**
3. **Sau mỗi giải → hệ thống tính điểm** (cộng dồn qua các giải của chuỗi).

---

## 2. Danh sách giải trong chuỗi [CHƯA CHỐT — anh cho danh sách]

Plugin hiện chỉ có mùa giải lớn 2026–2027 (Trại tập Fansipan 08/8/2026 → Cao Bằng → Cúc Phương → Hà Giang → chung kết Fansipan Sky Paths 17–18/4/2027). Anh chưa nói Chuỗi Sky có dùng các giải này hay là các giải nhỏ riêng. Bảng để điền:

| Chặng | Tên giải | Ngày | Địa điểm | Cự ly | Số runner dự kiến | Ghi chú |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| … | | | | | | |
| Chung kết (nếu có) | | | | | | |

---

## 3. "Tinh gọn nhưng đầy đủ" — gói việc cho MỘT giải của chuỗi

### 3.1 Nguyên tắc [ĐÃ CHỐT]
Không bỏ việc nào mà một giải chuyên nghiệp phải có; chỉ gọn về quy mô và số người.

### 3.2 Gom khối [ĐỀ XUẤT — CHƯA CHỐT]
Giải lớn tạo 25 ô (mục 2 tài liệu "Flow plugin" bản 3). Giải của chuỗi đề xuất gom còn **8 ô**, mỗi ô vẫn giữ đủ việc của các khối được gom:

| Ô (giải chuỗi) | Gom các khối của giải lớn | Việc bắt buộc giữ nguyên | Skill dùng lại |
|---|---|---|---|
| 1. ĐIỀU PHỐI | Race Director + Business Director | Lịch mốc, bảng trạng thái, duyệt mọi thứ gửi ra ngoài | rj-race-director, rj-business-director, rj-luat-lam-viec |
| 2. ĐƯỜNG ĐUA + AN TOÀN | COURSE, SAFE | Tuyến, trạm, giờ COT, y tế, cứu hộ, bảo hiểm, đăng ký DNF tại trạm | rj-course-maker, rj-course-service, rj-safe-quet-an-toan-ngay-dua, rj-bao-cao-an-toan-dnf |
| 3. GIẤY PHÉP | LICENSE | Giấy phép địa phương, công văn | (chưa có skill) |
| 4. BÁN VÉ + DỮ LIỆU | SALE, DATA, SUPPORT-AGENT | Trang đăng ký, mã khuyến mại, danh sách chốt, hộp thư hỗ trợ | create-registration, create-discount-code, get-race-data, rj-support-hop-thu |
| 5. TÍNH GIỜ + KẾT QUẢ | TIMING, LIVESCORE | Bib, chip, trang Live, kết quả chính thức | rj-timing-bib-chip, rj-timing-live-quan-tri, rj-livescore-orches |
| 6. HẬU CẦN + KIT | LOGISTIC, STAFF, RACEKIT, DROPBAG, PURCHASE | Kho, xe, đội làm việc, kit, kiểm đồ bắt buộc | rj-logistic-tach-do-hai-chang, rj-the-giao-viec-truong-nhom, rj-dropbag-van-hanh |
| 7. TRUYỀN THÔNG + THIẾT KẾ + ẢNH | MARKETING, DESIGN, MEDIA, POSM, CEREMONY | Key Visual, bài đăng, thư, ảnh, trao giải | rj-design-orches, rj-social-post-design, send-mass-mail, rj-photo-index |
| 8. TIỀN + TÀI TRỢ | FINANCE, SPONSOR | Dự toán, tạm ứng, hoá đơn, nhà tài trợ chuỗi | rj-de-xuat-tam-ung, sky-xuat-vat, rj-sponsor-proposal |

Luật chung (`rj-luat-lam-viec`) áp nguyên vẹn cho mọi ô.

---

## 4. Hệ thống tính điểm sau mỗi giải

### 4.1 Luồng việc sau giải [ĐỀ XUẤT — CHƯA CHỐT về người làm; nối đúng các skill đã có]

```
Ngày đua ─► (5) TÍNH GIỜ: kết quả tạm trên trang Live
        ─► (5) KẾT QUẢ: hết thời hạn khiếu nại → KẾT QUẢ CHÍNH THỨC (có DNF, DSQ, phạt giờ)
        ─► (4) DỮ LIỆU: ghép runner với hồ sơ chuỗi
        ─► Tính điểm chặng + cộng dồn → BẢNG XẾP HẠNG CHUỖI (bản nháp)
        ─► Agent soát độc lập (bắt buộc, luật số liệu)
        ─► Chủ giải duyệt
        ─► (7) TRUYỀN THÔNG: công bố bảng xếp hạng + tin "điểm của bạn" cho từng runner
        ─► (nếu giải có ITRA/UTMB) rj-itra-utmb tải kết quả lên
```

### 4.2 Quy tắc bắt buộc của luồng tính điểm [ĐỀ XUẤT — CHƯA CHỐT]
1. Chỉ tính điểm từ **kết quả chính thức**, không từ trang Live.
2. **Ghép runner qua nhiều giải bằng nhiều khoá** (bài học "đếm suất bằng một mã hồ sơ → sót người"): mã tài khoản + thư điện tử + số điện thoại + ngày sinh. Không ghi căn cước, hộ chiếu vào bảng điểm.
3. Người dẫn tốc độ, người quét cuối **không** vào bảng điểm (giống luật bảng xếp hạng của LIVESCORE).
4. Mỗi lần cập nhật là một tệp mới `BANG DIEM CHUOI SKY_<ngày>_vN`, bản cũ vào `Old Bang diem Chuoi Sky`; không ghi đè.
5. Công bố công khai không có số điện thoại, thư điện tử.

### 4.3 Luật tính điểm [ĐỀ XUẤT — CHƯA CHỐT, anh chọn hoặc gửi luật của anh]

**Phương án A — điểm hoàn thành + điểm thứ hạng** (khuyến khích tập luyện, ai về đích cũng có điểm)
- Điểm hoàn thành theo cự ly: ví dụ 10 km = 10 điểm, 21 km = 20, 42 km = 40, trên 42 km = 60.
- Thưởng thứ hạng trong cự ly (nam, nữ riêng): hạng 1 = +30, hạng 2 = +25, hạng 3 = +20, hạng 4–10 = +10.
- DNF = 0 điểm; DSQ = 0 điểm của chặng đó.

**Phương án B — điểm theo thứ hạng thuần** (thiên về thi đấu)
- Hạng 1 = 100, hạng 2 = 90, hạng 3 = 82 … giảm dần; mỗi cự ly một bảng riêng.

**Phương án C — điểm tham gia + điểm tập luyện**
- Như A, cộng thêm điểm cho buổi tập / trại tập (nếu chuỗi có buổi tập).

Câu hỏi đi kèm mọi phương án: tính bao nhiêu chặng tốt nhất; chung kết có nhân hệ số không; xếp theo nhóm tuổi không; điểm bằng nhau thì xét gì; giải thưởng cuối mùa.

---

## 5. Việc anh cần chốt trước khi AI dùng tài liệu này

1. Danh sách giải của Chuỗi Sky (mục 2).
2. Gom 8 ô có đúng ý "tinh gọn nhưng đầy đủ" không (mục 3.2).
3. Luật tính điểm (mục 4.3) — chọn A / B / C hay gửi luật của anh.
4. Ai giữ bảng điểm chuỗi (ô Dữ liệu hay ô Kết quả) và ai duyệt.
5. AI dùng tài liệu này để làm gì là chính: trả lời runner, tính điểm, truyền thông, hay bán tài trợ chuỗi.
