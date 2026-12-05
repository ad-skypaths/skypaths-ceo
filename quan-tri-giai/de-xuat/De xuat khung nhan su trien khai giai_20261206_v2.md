# Đề xuất khung nhân sự triển khai giải (bản 2, 06/12/2026) — ANH ĐÃ TẠM DUYỆT, CÒN CẬP NHẬT; đã đưa vào plugin 1.1.4

Dùng cho plugin 1.1.4: khi điều kiện tổ chức đã gần đủ, Race Director dựng **Sổ tay triển khai <MÃ GIẢI>** kèm bộ thẻ việc theo khung này. Số người dưới đây là **định mức đề xuất**, anh duyệt hoặc sửa từng dòng. Số thật của từng giải tính theo bảng số chung (tuyến, trạm, giờ, số vận động viên).

## 1. Sơ đồ chỉ huy

```
Race Director (+ Vice RD)
├── TUYẾN
│   ├── Leader đường đua (điều phối toàn tuyến)
│   │   ├── Zone-leader: mỗi người 3–4 trạm (đi xe máy giữa các trạm)
│   │   │   └── CP-leader: mỗi trạm 1 người
│   │   │       └── Người địa phương của trạm
│   │   └── Route-marker (kiêm zone-marker): mỗi người 15–18 km đường mòn
│   │       └── 1 người dẫn đường địa phương
│   └── Leader y tế và cứu hộ (khối An toàn): y tế trạm, xe cứu thương
└── KHU XUẤT PHÁT, ĐÍCH VÀ HẬU PHƯƠNG
    ├── Leader hậu cần: ăn, ở, xe đi lại, nước cho nhân sự
    ├── Leader kho bãi: kho tổng, xuất nhập, biên bản
    ├── Leader logistic: chở đồ ra trạm, dựng và thu trạm (kèm tổ bốc xếp)
    ├── Leader tính giờ và trọng tài
    ├── Leader racekit và gửi đồ
    ├── Leader dinh dưỡng đích
    └── Leader an ninh đích (kiêm khu xuất phát nếu xuất phát trùng đích)
```

## 2. Vai và định mức người

| Vai | Số leader | Việc chính | Người leader tự tuyển (định mức đề xuất) |
|---|---|---|---|
| **CP-leader** | 1 mỗi trạm | Dựng trạm, nhận đồ theo biên bản, chạy trạm từ giờ mở tới giờ đóng, ghi sổ qua trạm, giữ giờ COT, báo zone-leader mỗi giờ, đóng trạm khi người quét cuối qua | Người địa phương theo loại trạm: **trạm nước 3** · **trạm chính 5** (kể cả 1 đầu bếp) · **trạm đồ gửi, ngủ, sưởi 8** (2 ca × 4). Trạm mở quá 12 giờ thì cộng 1 ca. Y tế trạm do khối An toàn cử, không tính vào đây |
| **Zone-leader** | 1 mỗi 3–4 trạm: số trạm ÷ 3,5, làm tròn lên | Đi vòng 3–4 trạm của vùng: báo tình hình, **cuốn** (đóng và thu dọn trạm, gom rác, gom đồ sau khi người quét cuối qua), xử lý tình huống, thay CP-leader khi cần | 1 người lái xe máy hoặc người địa phương biết đường (tuỳ chọn) |
| **Route-marker** (kiêm zone-marker, an toàn, cứu hộ chặng) | 1 mỗi 15–18 km đường mòn: km đường phải đánh dấu ÷ 17, làm tròn lên. **100 km → 6 người** | Trước giải: đánh dấu chặng mình. Ngày đua: đi tuần chặng, sửa dấu bị mất, sơ cứu và cứu hộ đầu tiên trong chặng, báo người lạc. Sau giải: gỡ dấu | 1 người dẫn đường địa phương mang vật liệu, cùng đi tuần ngày đua |
| **Leader đường đua** | 1 | Giữ bảng chặng và vùng, điều phối zone-leader và route-marker, nhận báo cáo tuyến, báo Race Director | 0 |
| **Leader hậu cần** | 1 | Ăn, ở, xe đi lại cho nhân sự, phiếu ăn, nước uống | 2 |
| **Leader kho bãi** | 1 | Kho tổng và kho sự kiện, xuất nhập theo biên bản, tồn kho sau giải | 2 thủ kho phụ |
| **Leader logistic** | 1 | Xe tải, lịch chở đồ ra trạm, dựng và thu trạm cùng CP-leader, thu đồ về kho | Tổ bốc xếp: **mỗi xe chạy cùng lúc 4 người** (tài xế đi kèm xe thuê, không tính) |
| **Leader tính giờ và trọng tài** | 1 | Làm việc với đơn vị tính giờ (người của đơn vị đó không tính), trọng tài, kiểm đồ bắt buộc, phạt, khiếu nại | Trọng tài: 2 ở xuất phát (kiểm đồ bắt buộc) + 2 ở đích |
| **Leader racekit và gửi đồ** | 1 | Phát bộ số đeo, nhận và trả đồ gửi | Phát: **1 làn mỗi 500 vận động viên, mỗi làn 2 người** + 2 kiểm đồ bắt buộc. Gửi đồ: 4 ở điểm nhận + 2 ở đích trả. Người ở trạm đồ gửi tính trong trạm |
| **Leader dinh dưỡng đích** | 1 | Nước, đồ ăn, khu hồi sức sau đích | **4 + 1 mỗi 500 vận động viên** |
| **Leader an ninh đích** | 1 | Cổng đích, hàng rào, khu xuất phát, phối hợp công an và dân quân | **4 + 1 mỗi 500 vận động viên** (bảo vệ thuê, ngoài lực lượng công an) |
| **Leader y tế và cứu hộ** | 1 (khối An toàn) | Bác sĩ đích, y tế trạm, xe cứu thương, đội tìm người | Theo phương án y tế: 2 ở đích + 1 mỗi trạm chính và trạm đồ gửi |

## 3. Ví dụ tính cho một giải mẫu (số giả định, để anh nhìn quy mô)

Giả định: đường phải đánh dấu 100 km; 10 trạm (3 trạm nước, 5 trạm chính, 2 trạm đồ gửi); 1.500 vận động viên; xuất phát trùng đích; 2 xe tải chạy cùng lúc.

| Vai | Leader | Người tuyển thêm | Cách tính |
|---|---|---|---|
| CP-leader | 10 | 50 | 3×3 + 5×5 + 2×8 |
| Zone-leader | 3 | 0 | 10 ÷ 3,5 = 2,9 → 3 |
| Route-marker | 6 | 6 | 100 ÷ 17 = 5,9 → 6; mỗi người 1 dẫn đường |
| Leader đường đua | 1 | 0 | |
| Leader hậu cần | 1 | 2 | |
| Leader kho bãi | 1 | 2 | |
| Leader logistic | 1 | 8 | 2 xe × 4 |
| Leader tính giờ và trọng tài | 1 | 4 | 2 + 2 |
| Leader racekit và gửi đồ | 1 | 14 | 3 làn × 2 + 2 kiểm đồ + 4 nhận + 2 trả |
| Leader dinh dưỡng đích | 1 | 7 | 4 + 1.500 ÷ 500 |
| Leader an ninh đích | 1 | 7 | 4 + 1.500 ÷ 500 |
| Leader y tế và cứu hộ | 1 | 9 | 2 đích + 7 trạm |
| **Cộng** | **28** | **109** | **137 người** (chưa tính đơn vị tính giờ, tài xế, công an) |

So sánh: lịch ca của Cao Bằng 2026 có 54 người, 13 tổ, và chưa chia theo vùng và chặng.

## 4. Khi nào dựng Sổ tay triển khai ("điều kiện gần đủ")

Race Director chỉ dựng khi đã có đủ 6 điều kiện. Thiếu điều kiện nào thì ghi "chưa có" và nêu câu hỏi, không tự điền.
1. Bảng số chung đã chốt: tuyến, trạm, ki lô mét, giờ mở, giờ đóng, giờ COT.
2. Số vận động viên theo cự ly (chốt khoảng N−30).
3. Danh sách trạm có chủ nhà hoặc điểm đặt; loại trạm (nước, chính, đồ gửi).
4. Công văn huy động địa phương đã gửi; có đầu mối xã.
5. Kho, xe tải, xe máy đã có lịch.
6. Phương án y tế và cứu hộ đã có.

## 5. Sổ tay triển khai gồm

1. Sơ đồ chỉ huy (mục 1), bản đồ vùng và chặng (trạm nào thuộc zone nào, chặng km nào của route-marker nào).
2. Bảng định biên theo mục 2, tính bằng số thật của giải.
3. Lịch tổng từ N−7 tới ngày gỡ dấu.
4. Kênh báo cáo: CP-leader báo zone-leader mỗi giờ; zone-leader và route-marker báo Leader đường đua; Leader đường đua báo Race Director. Các leader khu đích báo thẳng Race Director.
5. Bộ thẻ việc: mỗi leader một thẻ theo khuôn `sky-the-giao-viec-truong-nhom` (một trang A4: người của đội, kinh phí dự kiến, việc của đội, cách làm việc, ô ký). Thêm phần riêng cho từng vai:
   - CP-leader: giờ mở và giờ đóng, giờ COT, giờ người nhanh nhất và người cuối, thực đơn, danh sách đồ nhận, sổ qua trạm;
   - zone-leader: các trạm của vùng, lộ trình đi vòng, thứ tự cuốn;
   - route-marker: chặng km từ … đến …, điểm nguy hiểm, vật liệu đánh dấu, điểm thoát hiểm.
6. Tình huống và cách xử lý theo cấp: trạm, vùng, tuyến, Race Director.

## 6. Cần anh chốt

1. Định mức người địa phương mỗi loại trạm (3, 5, 8) và luật cộng ca khi trạm mở quá 12 giờ.
2. Quét cuối: route-marker từng chặng đi sau người cuối của chặng mình (quét tiếp sức), hay vẫn giữ đội quét riêng đi theo người cuối từ đầu tới đích?
3. Route-marker là người của Ban Tổ chức hay thuê người địa phương có kinh nghiệm? Có kèm 1 người dẫn đường địa phương không?
4. Có thêm leader nào ngoài danh sách không? Ví dụ: leader khu xuất phát riêng, leader lễ, leader media, trực tổng đài và bộ đàm.
5. Áp ngay cho giải nào trước: CPJP2026 hay UTHG? Cho tôi số thật (km đường đánh dấu, số trạm theo loại, số vận động viên) để tính bản thật.
