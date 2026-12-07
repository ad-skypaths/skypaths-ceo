# Khung nhân sự triển khai giải (tạm chốt 06/12/2026, còn cập nhật)

Nguồn: chủ giải tạm duyệt đề xuất ngày 06/12/2026, rồi tạm chốt cả các điểm mặc định và 4 leader bổ sung (bản 1.1.5). Đây là khung chung. Số thật của từng giải tính bằng bảng số chung (tuyến, trạm, giờ, số vận động viên). Race Director dùng khung này để dựng **Sổ tay triển khai <MÃ GIẢI>** (sky-race-director mục 6B). Khối Nhân lực dựng thẻ theo sky-the-giao-viec-truong-nhom mục 9.

## 1. Sơ đồ chỉ huy

```
Race Director (+ Vice RD)
├── TUYẾN
│   ├── Leader đường đua (điều phối toàn tuyến)
│   │   ├── Zone-leader: mỗi người 3–4 trạm (đi xe máy giữa các trạm)
│   │   │   └── CP-leader: mỗi trạm 1 người
│   │   │       └── Người địa phương của trạm
│   │   ├── Route-marker (kiêm zone-marker): mỗi người 15–18 km đường mòn
│   │   │   └── 1 người dẫn đường địa phương
│   │   └── Đội quét cuối: 2 người mỗi cự ly, đi sau người cuối
│   └── Leader y tế và cứu hộ (khối An toàn): y tế trạm, xe cứu thương
└── KHU XUẤT PHÁT, ĐÍCH VÀ HẬU PHƯƠNG
    ├── Leader hậu cần: ăn, ở, xe đi lại, nước cho nhân sự
    ├── Leader kho bãi: kho tổng, xuất nhập, biên bản
    ├── Leader logistic: chở đồ ra trạm, dựng và thu trạm (kèm tổ bốc xếp)
    ├── Leader tính giờ và trọng tài
    ├── Leader racekit và gửi đồ
    ├── Leader dinh dưỡng đích
    ├── Leader an ninh đích (kiêm khu xuất phát nếu xuất phát trùng đích)
    ├── Leader khu xuất phát (chỉ khi có điểm xuất phát khác đích)
    ├── Leader lễ (khai mạc, từ thiện, trao giải)
    ├── Leader media (ảnh, phim)
    └── Leader trực tổng đài và bộ đàm (trung tâm điều hành, 2 ca)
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
| **Đội quét cuối** (dưới Leader đường đua) | 0 | Đi sau người cuối của từng cự ly; báo qua trạm; báo CP-leader đóng trạm; đưa người bỏ cuộc về trạm gần nhất | **2 người mỗi cự ly**, thay người theo đoạn nếu cự ly trên 50 km |
| **Leader khu xuất phát** | 1 mỗi điểm xuất phát khác đích (xuất phát trùng đích thì Leader an ninh đích kiêm) | Cổng xuất phát, xếp hàng theo cự ly, kiểm số đeo, loa, phối hợp trọng tài kiểm đồ | **4 + 1 mỗi 500 vận động viên xuất phát tại điểm đó** |
| **Leader lễ** | 1 | Lễ khai mạc, lễ từ thiện, lễ trao giải: sân khấu, dẫn khách, kịch bản, hậu đài | 4 (người dẫn chương trình, âm thanh, ánh sáng thuê ngoài không tính) |
| **Leader media** | 1 | Ảnh, phim tại xuất phát, trạm, đích; nộp kho ảnh theo sky-danh-muc-kho-anh | 2 ở đích + 1 mỗi 3 trạm (làm tròn lên). Đơn vị quay chụp thuê trọn gói thì chỉ giữ leader |
| **Leader trực tổng đài và bộ đàm** | 1 | Trung tâm điều hành: đường dây nóng, bộ đàm, đọc nhóm Zalo trạm, y tế, quét cuối; ghi sổ sự cố; ca đêm không bỏ trống | **2 ca × 2 người = 4** |

## 3. Ví dụ tính cho một giải mẫu (số giả định, để anh nhìn quy mô)

Giả định: đường phải đánh dấu 100 km; 10 trạm (3 trạm nước, 5 trạm chính, 2 trạm đồ gửi); 4 cự ly; 1.500 vận động viên; xuất phát trùng đích; 2 xe tải chạy cùng lúc; media không thuê trọn gói.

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
| Đội quét cuối | 0 | 8 | 4 cự ly × 2 |
| Leader khu xuất phát | 0 | 0 | xuất phát trùng đích, Leader an ninh đích kiêm |
| Leader lễ | 1 | 4 | |
| Leader media | 1 | 6 | 2 + 10 ÷ 3 = 3,3 → 4 |
| Leader trực tổng đài và bộ đàm | 1 | 4 | 2 ca × 2 |
| **Cộng** | **31** | **131** | **162 người** (chưa tính đơn vị tính giờ, tài xế, công an, đơn vị thuê trọn gói) |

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

Độ dài, cách hình hoá, chuẩn thẻ và cách ghi chỗ thiếu thông tin: theo `chuan-so-tay-trien-khai.md` (phần sổ tay 35 đến 40 trang; bộ thẻ là tệp riêng, số thẻ bằng số leader thật; chưa có số thì đề xuất chờ duyệt hoặc chữ đỏ `……`).

1. Sơ đồ chỉ huy (mục 1), bản đồ vùng và chặng (trạm nào thuộc zone nào, chặng km nào của route-marker nào).
2. Bảng định biên theo mục 2, tính bằng số thật của giải.
3. Lịch tổng từ N−7 tới ngày gỡ dấu.
4. Kênh báo cáo: CP-leader báo zone-leader mỗi giờ. Zone-leader, route-marker và đội quét cuối báo Leader đường đua. Leader đường đua báo Race Director. Các leader khu đích và hậu phương báo thẳng Race Director. Leader trực tổng đài và bộ đàm ghi sổ sự cố cho mọi kênh và chuyển ngay ca khẩn cho Race Director và khối An toàn.
5. Bộ thẻ việc: mỗi leader một thẻ theo khuôn `sky-the-giao-viec-truong-nhom` (một trang A4: người của đội, kinh phí dự kiến, việc của đội, cách làm việc, ô ký). Thêm phần riêng cho từng vai:
   - CP-leader: giờ mở và giờ đóng, giờ COT, giờ người nhanh nhất và người cuối, thực đơn, danh sách đồ nhận, sổ qua trạm;
   - zone-leader: các trạm của vùng, lộ trình đi vòng, thứ tự cuốn;
   - route-marker: chặng km từ … đến …, điểm nguy hiểm, vật liệu đánh dấu, điểm thoát hiểm.
6. Tình huống và cách xử lý theo cấp: trạm, vùng, tuyến, Race Director.

## 6. Điểm đã tạm chốt (06/12/2026, bản 1.1.5) — còn cập nhật
1. Định mức người địa phương mỗi loại trạm: trạm nước 3, trạm chính 5, trạm đồ gửi 8; trạm mở quá 12 giờ cộng 1 ca.
2. Quét cuối: giữ đội quét riêng (2 người mỗi cự ly) đi sau người cuối, như chuẩn Cao Bằng 2026. Route-marker hỗ trợ trong chặng mình.
3. Route-marker là người của Ban Tổ chức, mỗi người kèm 1 người dẫn đường địa phương.
4. Thêm 4 leader: khu xuất phát (khi xuất phát khác đích), lễ, media, trực tổng đài và bộ đàm.
5. Số thật của từng giải chưa có: Race Director tính khi dựng sổ tay triển khai, ghi công thức và số gốc, agent soát độc lập.
6. Định mức nào chủ giải sửa thì sửa tệp này trước (bản plugin mới, ghi ngày), rồi mới sửa sổ tay và thẻ.
