---
name: sky-gom-drive-to-chuc
description: "Gom toàn bộ Google Drive cá nhân của một tổ chức Google Workspace về một Shared Drive duy nhất theo 4 bước: cấp quyền, gỡ chia sẻ chéo, chuyển tệp nội bộ, nhân bản tệp ngoài miền — kèm sổ quyền để cấp lại đúng người khi cần làm tiếp việc dang dở. Dùng khi cần dọn My Drive nhiều tài khoản, hợp nhất kho tài liệu, hoặc chuẩn bị dữ liệu cho hệ tri thức (brain)."
---

# sky-gom-drive-to-chuc — Gom Drive cả tổ chức về một bộ nhớ dùng chung

## 0. Khi nào dùng skill này

Dùng khi người giao việc yêu cầu một trong các việc sau:

- Dọn sạch My Drive của nhiều tài khoản trong cùng một tổ chức Google Workspace.
- Hợp nhất tài liệu rải rác ở nhiều tài khoản về một Shared Drive (bộ nhớ dùng chung).
- Chuẩn bị chỉ mục tài liệu tập trung để nạp vào một hệ tri thức (brain).
- Xử lý cảnh báo hết hạn mức dung lượng của tổ chức.
- **Cấp lại quyền truy cập đã gỡ** cho người cần làm tiếp một việc dang dở (xem mục 5).

**KHÔNG dùng** khi chỉ cần di chuyển một vài tệp lẻ, hoặc khi tổ chức không có Shared Drive đích.

---

## 1. Nguyên liệu và nguồn dữ liệu

Trước khi chạy bước 1, phải có đủ **sáu** thứ. Thiếu bất kỳ thứ nào thì DỪNG và hỏi người giao việc, không tự suy đoán.

| # | Nguyên liệu | Nguồn lấy | Cách kiểm tra đã có |
|---|---|---|---|
| 1 | Tài khoản dịch vụ (service account) có **uỷ quyền toàn miền** (domain-wide delegation) | Google Cloud Console → IAM → Service Accounts; quản trị viên bật uỷ quyền trong Admin console | Gọi `about().get(fields="user")` dưới danh nghĩa 2 tài khoản khác nhau, cả hai đều trả về đúng tài khoản đó |
| 2 | Phạm vi quyền (scope): `drive`, `drive.readonly` không đủ | Cùng nơi bật uỷ quyền | Gọi thử `files().update` trên một tệp nháp |
| 3 | Danh sách tài khoản trong miền | Directory API `users().list()` | Đếm số tài khoản, đối chiếu với người giao việc |
| 4 | Mã bộ nhớ dùng chung đích (driveId, dạng `0A...`) | Người giao việc cung cấp, hoặc `drives().list()` | `drives().get(driveId=...)` trả về đúng tên |
| 5 | Hạn mức dung lượng của tổ chức **sở hữu bộ nhớ dùng chung** | `about().get(fields="storageQuota")` | Xem mục 2.4 — đây là bẫy hay mắc nhất |
| 6 | **Địa chỉ thư của người có thẩm quyền duyệt cấp lại quyền** (Tổng giám đốc hoặc người được chỉ định) | Hỏi người giao việc ngay ở bước 0 | Ghi vào đầu sổ quyền, mục 5.1 |

**Kỹ thuật dùng xuyên suốt:** Google Drive API v3 (`files.list`, `files.update`, `files.copy`, `files.create`, `permissions.list`, `permissions.create`, `permissions.delete`), Google Admin SDK Directory API, thư viện `google-api-python-client`.

**Nơi chạy:** máy có môi trường ảo Python (venv) chứa thư viện. Việc dài phải chạy nền (`nohup ... &`) rồi đọc nhật ký, vì cầu nối tới máy thường cắt ở khoảng 60 giây.

---

## 2. Tám nguyên tắc cứng — vi phạm là hỏng việc

Áp dụng ở **mọi bước, mọi tài khoản, mọi lần chạy**, không có ngoại lệ.

### 2.1 KHÔNG BAO GIỜ xoá vĩnh viễn
Mọi thao tác loại bỏ chỉ được là `files().update(body={"trashed": True})`. Xoá vĩnh viễn (`files().delete`, dọn sạch thùng rác) là việc của **con người**, không phải của agent. Nếu người giao việc yêu cầu, hãy nói rõ ranh giới này và hướng dẫn họ tự bấm.

### 2.2 Đếm tệp phải đếm CẢ tệp người khác sở hữu
Câu truy vấn `q="'me' in owners and trashed=false"` **chỉ đếm tệp do chính tài khoản đó sở hữu** và sẽ bỏ sót toàn bộ tệp của người khác nằm trong My Drive của họ. Dùng nó rồi kết luận "Drive đã rỗng" là **sai**.

- ĐÚNG: `q="trashed = false"`, `spaces="drive"`, đọc thêm trường `ownedByMe` và `owners`, rồi tách hai nhóm.
- Kiểm chứng: tổng hai nhóm phải khớp số mục nhìn thấy trên giao diện web.

### 2.3 Vòng thử lại phải bắt MỌI ngoại lệ, không chỉ `HttpError`
Lỗi mạng (`socket.timeout`, `Unable to find the server`, `ConnectionReset`) **không phải** `HttpError`. Nếu chỉ bắt `HttpError` thì mỗi lỗi mạng làm gãy nguyên một nhánh đệ quy.

```python
def thu_lai(ham):
    cho = 3
    for lan in range(10):
        try:
            return ham()
        except HttpError as e:
            ma = getattr(e, "status_code", None) or e.resp.status
            if ma in (404, 400):          # khong the sua bang cach thu lai
                raise
            if lan < 9:
                time.sleep(cho); cho = min(cho * 2, 120); continue
            raise
        except Exception:                  # BAT CA loi mang
            if lan < 9:
                time.sleep(cho); cho = min(cho * 2, 120); continue
            raise
```

### 2.4 Dung lượng tính trên tổ chức SỞ HỮU bộ nhớ dùng chung
Nếu bộ nhớ dùng chung thuộc tổ chức B mà các tài khoản thuộc tổ chức A, thì mọi thứ chuyển vào **cộng vào hạn mức của B**, và dọn dẹp bên A không giúp gì cho B. Phải xác định điều này TRƯỚC khi bắt đầu, bằng `drives().get(driveId=..., useDomainAdminAccess=True)` — trả về **404** nghĩa là bộ nhớ dùng chung **không thuộc quyền quản trị** của miền đang dùng.

Trường `about().storageQuota.usage` trong Workspace dùng kho gộp trả về **tổng của cả tổ chức**, không phải của riêng một người, và cập nhật trễ 24–48 giờ. Chỉ tin con số TỔNG, không bao giờ tin con số của từng người.

### 2.5 Mọi việc dài phải có tệp trạng thái để chạy lại
Ghi từng mục đã xử lý xuống một tệp `.jsonl` ngay sau khi thành công (`flush()` mỗi dòng). Lần chạy sau đọc tệp đó và bỏ qua mục đã xong. Không có tệp trạng thái thì một lần đứt mạng là làm lại từ đầu.

### 2.6 KHÔNG dùng `pgrep` để nối các bước
`pgrep -f "<mẫu>"` bên trong một script mà dòng lệnh của chính nó chứa `<mẫu>` sẽ **khớp với chính nó** và chờ vĩnh viễn. Nối các bước bằng một script tuần tự đơn giản, có vòng thử lại 3 lần cho mỗi bước.

### 2.7 Danh sách tên CẤM đụng tới
Không bao giờ chuyển hoặc bỏ vào thùng rác thư mục có tên chứa: `không được xóa`, `khong duoc xoa`, `do not delete`, `ladipage`, `apps script`, `colab notebooks`, `google photos`, `takeout`, hoặc tên bất kỳ ứng dụng tích hợp nào. Đây là thư mục hệ thống — rỗng không có nghĩa là bỏ được, xoá đi là đứt kết nối ứng dụng.

### 2.8 🔴 Gỡ quyền nào cũng phải GHI SỔ trước khi gỡ
Gỡ một quyền truy cập là **cắt đường làm việc của một con người**. Người đó có thể đang làm dở một việc trên chính tệp đó.

**Thứ tự bắt buộc, không được đảo:** đọc quyền → **ghi đủ vào sổ và `flush()`** → mới gọi `permissions().delete`. Ghi sau khi gỡ là sai: nếu tiến trình chết giữa hai lệnh thì quyền đã mất mà không còn dấu vết nào để cấp lại.

Sổ quyền là tệp **chỉ-nối-thêm**. **Không bao giờ ghi đè, không bao giờ xoá dòng cũ**, kể cả khi quyền đã được cấp lại — việc cấp lại được ghi thành **dòng mới**. Chi tiết ở mục 5.

---

## 3. Quy trình — 4 bước chính, đúng thứ tự, KHÔNG đảo

> Thứ tự này quan trọng. Làm bước 4 trước bước 2 sẽ sinh ra hàng trăm GB bản trùng, vì cùng một tệp được chia sẻ vào nhiều tài khoản sẽ bị nhân bản nhiều lần.

### BƯỚC 0 — Chụp ảnh hiện trạng (bắt buộc, trước mọi thay đổi)

**Mục tiêu:** có một con số gốc để về sau đối chiếu "có mất gì không".

**Cách làm:**
1. Hỏi và ghi lại **người có thẩm quyền duyệt cấp lại quyền** (nguyên liệu #6), mở sổ quyền theo mục 5.1.
2. Với từng tài khoản: đếm theo nguyên tắc 2.2 → số tệp mình sở hữu, số tệp người khác sở hữu, dung lượng mỗi nhóm, số thư mục.
3. Đọc `about().storageQuota` của tổ chức.
4. Liệt kê toàn bộ bộ nhớ dùng chung đích (dùng `corpora="drive"`, `driveId=...`), lưu thô ra `.jsonl` kèm trường: `id, name, mimeType, size, md5Checksum, parents, owners, createdTime, modifiedTime, trashed, explicitlyTrashed`.

**Độ tinh xảo yêu cầu:** con số phải **khớp tới từng tệp** với giao diện web khi kiểm ngẫu nhiên 3 thư mục. Sai lệch quá 1% thì phép đo hỏng, phải sửa truy vấn rồi đo lại — không đi tiếp.

**Kiểm chứng:** mở giao diện web, chọn 3 thư mục bất kỳ ở 3 tài khoản khác nhau, đếm tay, so với số của script.

---

### BƯỚC 1 — Cấp quyền quản lý cho tất cả tài khoản

**Mục tiêu:** mọi tài khoản trong miền đều **ghi được** vào bộ nhớ dùng chung, và tài khoản điều phối đọc được mọi My Drive.

**Cách làm:**
1. Với từng tài khoản trong miền, cấp vai trò trên bộ nhớ dùng chung:
   ```python
   drive.permissions().create(
       fileId=DRIVE_ID, supportsAllDrives=True,
       body={"type": "user", "role": "organizer",
             "emailAddress": email}).execute()
   ```
2. **Ghi mã quyền (permissionId) của từng tài khoản vào sổ quyền ngay khi cấp**, với `loai_su_kien: "cap_tam"`. Đây là căn cứ duy nhất để gỡ sạch sau khi xong. **Không bao giờ ghi đè sổ**; luôn mở ở chế độ nối thêm.

**Vì sao phải là `organizer` (Người quản lý) chứ không phải `fileOrganizer` (Người quản lý nội dung):** Google **bắt buộc** vai trò Người quản lý mới đưa được **THƯ MỤC** vào bộ nhớ dùng chung. Người quản lý nội dung chỉ đưa được **tệp lẻ**. Triệu chứng khi thiếu quyền: trong hộp thoại "Di chuyển" trên web, tên bộ nhớ dùng chung **bị mờ, không bấm được**.

**Độ tinh xảo yêu cầu:** đủ 100% tài khoản, mỗi tài khoản có đúng một dòng trong sổ quyền. Thiếu một dòng là để lại một lỗ hổng bảo mật không đóng được.

**Kiểm chứng:** `permissions().list(fileId=DRIVE_ID)` trả về đúng số tài khoản đã cấp, tất cả `role=organizer`.

---

### BƯỚC 2 — Gỡ chia sẻ chéo nội bộ và chia sẻ ra ngoài

**Mục tiêu:** mỗi tệp chỉ còn **một** chủ sở hữu nhìn thấy nó. Đây là bước quyết định để bước 4 không nhân bản lung tung.

**Cách làm:**
1. Với từng tài khoản, quét `q="sharedWithMe = true and trashed = false"`, lưu ra `.jsonl` kèm `owners`, `permissions`.
2. Phân ba nhóm:
   - **Chia sẻ chéo nội bộ** — chủ sở hữu cũng thuộc miền của tổ chức. → Ghi sổ rồi gỡ quyền của người nhận. Tệp không mất đi đâu, nó vẫn ở chỗ chủ sở hữu, và bước 3 sẽ chuyển nó lên một lần duy nhất.
   - **Chia sẻ từ ngoài vào** — chủ sở hữu ngoài miền. → **GIỮ NGUYÊN** cho tới hết bước 4, vì đây là đường duy nhất tiếp cận tệp đó.
   - **Chia sẻ từ trong ra ngoài** — người ngoài có quyền trên tệp của tổ chức. → Lập bảng, **hỏi người giao việc từng dòng**, không tự gỡ. Gỡ nhầm có thể cắt đường làm việc của đối tác đang hợp tác.
3. **Ghi sổ trước, gỡ sau** — nguyên tắc 2.8. Cấu trúc sổ ở mục 5.2.

**Độ tinh xảo yêu cầu:** sau bước này, tổng số tệp "được chia sẻ vào" của tất cả tài khoản cộng lại phải **giảm đúng bằng** số dòng `go_quyen` trong sổ. Lệch một tệp cũng phải truy ra nguyên nhân.

**Kiểm chứng:** quét lại `sharedWithMe = true`, đối chiếu số trước/sau với sổ quyền.

**Cảnh báo:** chia sẻ ở **cấp bộ nhớ dùng chung đè lên** chia sẻ ở cấp thư mục. Muốn giới hạn một người vào đúng một thư mục thì phải **gỡ họ khỏi thành viên bộ nhớ dùng chung trước**, rồi mới chia sẻ thư mục — làm ngược lại thì lệnh chia sẻ thư mục không có tác dụng gì.

---

### BƯỚC 3 — Chuyển mọi tệp do tài khoản nội bộ sở hữu

**Mục tiêu:** đưa tệp lên bộ nhớ dùng chung **không tốn thêm dung lượng**, **giữ nguyên mã tệp** (nên mọi trợ lý tự động/script trỏ theo mã tệp không gãy) và **giữ lịch sử phiên bản**.

**🔴 Giới hạn cứng của Google — phải thiết kế quanh nó:**

| Thao tác | Kết quả |
|---|---|
| Chuyển **TỆP** vào bộ nhớ dùng chung bằng API | ✅ Được |
| Chuyển **THƯ MỤC** vào bộ nhớ dùng chung bằng API | ❌ **403 "Moving folders into shared drives is not supported"** — chỉ giao diện web làm được |
| Chuyển thư mục **bên trong cùng một** bộ nhớ dùng chung | ✅ Được |
| Chuyển tệp do tài khoản **ngoài miền** sở hữu | ❌ 403 — xem bước 4 |

**⇒ Khuôn mẫu bắt buộc:** dựng lại cây thư mục trong bộ nhớ dùng chung trước, rồi **chuyển từng tệp**, cuối cùng dọn vỏ thư mục rỗng.

```python
drive.files().update(
    fileId=file_id,
    addParents=thu_muc_moi_id,
    removeParents=thu_muc_cu_id,
    supportsAllDrives=True,
    fields="id, parents").execute()
```

**Đích đến:** `<Bộ nhớ dùng chung>/98 Chờ phân loại/<email> (chuyển <ngày>)`, giữ nguyên đường dẫn con của tài khoản gốc. Ghi đường dẫn cũ ra `.jsonl` để hoàn tác được.

**Xử lý tệp nằm trong thư mục của người khác (nhóm B):** dựng lại đúng đường dẫn gốc trong thư mục đích rồi mới chuyển, đừng gom phẳng — gom phẳng là mất ngữ cảnh, không phục hồi được.

**Danh sách loại trừ:** liệt kê rõ các tệp tự động hoá đang chạy (Apps Script, bảng nhật ký của trợ lý tự động). Di chuyển chúng có thể làm hỏng trợ lý tự động. Hỏi người giao việc trước, mặc định là **giữ nguyên tại chỗ**.

**Độ tinh xảo yêu cầu:**
- **0 tệp bị bỏ sót.** Đệ quy sẽ **bỏ cả một nhánh** nếu lệnh liệt kê thư mục đó thất bại sau khi hết lượt thử lại. Vì vậy phải **lặp lại cả tài khoản** cho tới khi một lượt không chuyển thêm được gì nữa.
- Sau mỗi lượt, ghi lại tổng số mục đã xử lý. Dừng khi con số **không tăng** giữa hai lượt liên tiếp.

**Kiểm chứng (bắt buộc, không được bỏ):** quét lại từng My Drive theo nguyên tắc 2.2. Con số phải là: 0 tệp do tài khoản đó sở hữu, chỉ còn vỏ thư mục rỗng và tệp của người ngoài. **Không tin báo cáo "XONG" của script** — đã có trường hợp script báo xong mà còn 141 GB chưa chuyển.

---

### BƯỚC 4 — Nhân bản tệp không chuyển được, vào đúng cấu trúc đã có

**Mục tiêu:** đưa nội dung của người ngoài miền lên bộ nhớ dùng chung, **giữ nguyên cây thư mục** của tài khoản nhận.

**Cách nhận biết tệp thuộc diện này:**
```python
f = drive.files().get(fileId=fid, supportsAllDrives=True,
        fields="capabilities(canMoveItemOutOfDrive,canCopy),owners").execute()
# canMoveItemOutOfDrive == False  ->  bat buoc phai clone
# canCopy == False                ->  chu tep khoa sao chep, KHONG lam gi duoc
```
Triệu chứng trên web: *"miền của bạn không cho phép người chỉnh sửa di chuyển tệp sang bộ nhớ dùng chung"*.

**Cách làm:**
1. Dựng cây thư mục đích: `<Bộ nhớ dùng chung>/98 Chờ phân loại/[Chia sẻ ngoài] <email>/<đường dẫn gốc>`.
2. `files().copy(fileId=..., body={"parents": [thu_muc_dich]}, supportsAllDrives=True)`.
3. **Lần theo lối tắt (shortcut) tới tệp đích thật trước khi quyết định**, nếu không sẽ có lúc nhân bản nhầm cả một kho 142 GB chỉ vì một lối tắt.
4. Bỏ qua tệp mà chủ sở hữu thuộc miền nội bộ — bước 3 đã xử lý rồi. Nhân bản lại là tạo bản trùng.

**Độ tinh xảo yêu cầu:**
- Tỉ lệ lỗi **dưới 1%**. Nếu cao hơn, gần như chắc chắn là lỗi ở vòng thử lại (nguyên tắc 2.3), không phải lỗi của Google.
- **Không được chạm vào thư mục đích trong lúc tác vụ đang ghi.** Xoá thư mục đích giữa chừng khiến các tệp mới ghi vào nằm trong một thư mục đã ở thùng rác — chúng vẫn tồn tại nhưng **vô hình** trên giao diện.

**Kiểm chứng:** đếm số mục cần nhân bản (từ bảng quét bước 2) so với số dòng trong tệp trạng thái. Chênh lệch phải bằng đúng số lỗi đã ghi.

---

### BƯỚC 5 — Dọn rác

**Ba nhóm rác được phép tự xử lý** (chỉ bỏ vào thùng rác):

1. **Rác hệ thống:** `.DS_Store`, `Thumbs.db`, `desktop.ini`, `._*` (tệp bóng macOS), `~$*` (tệp khoá Office), `*.tmp`, `*.crdownload`, `*.partial`.
2. **Tệp 0 byte** không phải định dạng Google gốc.
3. **Bản trùng y hệt theo mã băm `md5Checksum`.** Luật chọn bản giữ lại: ưu tiên bản nằm trong cấu trúc chính thức, rồi mới đến kho cũ, cuối cùng là vùng chờ phân loại.

**🔴 Với bản trùng nằm ở HAI THƯ MỤC KHÁC NHAU:** xoá thẳng sẽ để lại lỗ hổng — thư mục kia mất tệp. **Thay bằng lối tắt** trỏ về bản giữ lại: lối tắt chiếm 0 byte, vẫn giải phóng đủ dung lượng, mà cấu trúc không thủng.

```python
drive.files().create(body={"name": ten, "mimeType": "application/vnd.google-apps.shortcut",
    "parents": [thu_muc_cu], "shortcutDetails": {"targetId": ban_giu_id}},
    supportsAllDrives=True).execute()
```

**Thư mục rỗng:** chỉ bỏ đi thư mục **không có một mục con nào, bất kể ai sở hữu**. Kiểm bằng cách gom tập hợp mọi `parents` còn sống. Phải **lặp từ dưới lên** — thư mục cha chỉ rỗng sau khi thư mục con bị bỏ đi ở vòng trước.

**Trước khi đề nghị dọn thùng rác:** đọc `explicitlyTrashed` để biết ai bị bấm xoá trực tiếp, ai chỉ bị xoá lây theo thư mục cha. Đối chiếu `md5Checksum` của từng tệp trong thùng rác với toàn bộ tệp đang sống, tách ba nhóm: **có bản y hệt** (bỏ an toàn) · **trùng tên khác kích cỡ** (phải xem tay) · **không có bản nào khác** (xoá là mất hẳn — phải báo và hỏi).

**Mẹo quan trọng:** nếu các tệp chỉ bị *xoá lây*, chỉ cần khôi phục **thư mục gốc** là cả cây trở lại — vài lệnh gọi thay vì hàng nghìn.

---

## 4. 🔴 SỔ QUYỀN và quy trình cấp lại

Gỡ quyền là thao tác **có người bị ảnh hưởng**. Người đó sớm muộn sẽ quay lại làm tiếp việc dang dở, và lúc đó phải cấp lại đúng tệp, đúng địa chỉ thư, đúng vai trò. Mục này là **bắt buộc**, không phải tùy chọn.

### 4.1 Nơi cất sổ

Ghi **hai bản**, luôn đồng thời:

1. **Bản làm việc** trên máy chạy: `_so_quyen_<tên tổ chức>.jsonl`
2. **Bản lưu trữ** trên chính bộ nhớ dùng chung: `<Bộ nhớ dùng chung>/_QUAN TRI/Sổ quyền/` — tải lên sau mỗi đợt. Máy có thể hỏng; bộ nhớ dùng chung là nơi sổ sống lâu nhất.

Đầu sổ (dòng đầu tiên, `loai_su_kien: "mo_so"`) phải ghi: tên tổ chức, mã bộ nhớ dùng chung, ngày mở, và **địa chỉ thư của người có thẩm quyền duyệt cấp lại** (Tổng giám đốc hoặc người được chỉ định).

### 4.2 Một dòng sổ phải có đủ mười bốn trường

Thiếu bất kỳ trường nào thì sau này **không cấp lại đúng được**.

```json
{
  "loai_su_kien": "go_quyen",
  "thoi_diem":    "2026-09-10T14:22:03+07:00",
  "ma_dot":       "dot_go_share_cheo_20260910",
  "file_id":      "1AbC...",
  "ten_tep":      "Bảng dự toán UTCB 2026.xlsx",
  "duong_dan":    "RJ Marketing / UTCB 2026 / Tài chính",
  "loai_muc":     "tep",
  "chu_so_huu":   "m2@congty.com",
  "email_bi_go":  "brand@congty.com",
  "vai_tro":      "writer",
  "kieu_quyen":   "user",
  "permission_id":"04729...",
  "ke_thua":      false,
  "ly_do":        "gỡ chia sẻ chéo nội bộ trước khi move lên bộ nhớ dùng chung",
  "trang_thai":   "da_go"
}
```

| Trường | Vì sao bắt buộc |
|---|---|
| `file_id` | Mã tệp không đổi kể cả khi tệp bị chuyển hay đổi tên — đây là khoá duy nhất đáng tin |
| `ten_tep` + `duong_dan` | Để con người đọc hiểu đang duyệt cái gì. Mã tệp không ai duyệt được |
| `email_bi_go` | Địa chỉ sẽ được cấp lại. Phải là địa chỉ thật, không phải tên hiển thị |
| `vai_tro` | Cấp lại phải đúng vai trò cũ. Cấp `writer` cho người trước đó chỉ `reader` là nới quyền âm thầm |
| `kieu_quyen` | `user` / `group` / `domain` / `anyone` — cấp lại sai kiểu là sai phạm vi |
| `permission_id` | Để đối chiếu, và để gỡ lại nếu cấp nhầm |
| `ke_thua` | Quyền kế thừa từ thư mục cha **không gỡ trực tiếp được**; phải xử lý ở cấp thư mục cha. Ghi nhầm là sau này cấp lại thất bại mà không hiểu vì sao |
| `ma_dot` | Để cấp lại **cả một đợt** bằng một lệnh khi cần hoàn tác toàn bộ |
| `ly_do` | Người duyệt cần biết vì sao bị gỡ để quyết định có cấp lại hay không |
| `trang_thai` | `da_go` · `cho_duyet` · `da_cap_lai` · `tu_choi` |

### 4.3 Quy trình cấp lại — bốn bước, không bỏ bước nào

**⛔ KHÔNG BAO GIỜ tự động cấp lại quyền.** Mọi lần cấp lại đều phải có người duyệt, kể cả khi chính người bị gỡ đứng ra xin.

**Bước 1 — Tra sổ.** Nhận yêu cầu ("tôi cần làm tiếp tệp X"), tìm trong sổ theo `file_id`, `ten_tep`, `duong_dan` hoặc `email_bi_go`. Nếu không có dòng nào → quyền đó **không phải do skill này gỡ**, báo lại, đừng tự cấp.

**Bước 2 — Lập phiếu xin cấp lại.** Ghi dòng mới `loai_su_kien: "xin_cap_lai"`, `trang_thai: "cho_duyet"`, kèm `nguoi_xin` và `viec_dang_do` (một câu: đang làm dở việc gì). Trình cho người duyệt **dưới dạng bảng người đọc được**, không đưa mã tệp trần:

| Tệp | Đường dẫn | Người xin | Vai trò cũ | Gỡ ngày | Lý do gỡ | Việc dang dở |
|---|---|---|---|---|---|---|

**Bước 3 — Chờ duyệt.** Chỉ người ghi ở đầu sổ (mục 4.1) mới duyệt được. Ghi lại **ai duyệt, lúc nào, qua kênh nào**. Không có câu trả lời thì không cấp — **im lặng không phải là đồng ý**.

**Bước 4 — Cấp lại đúng như cũ.**
```python
drive.permissions().create(
    fileId=dong["file_id"], supportsAllDrives=True,
    sendNotificationEmail=True,
    emailMessage="Cấp lại quyền theo duyệt ngày ... để làm tiếp: ...",
    body={"type": dong["kieu_quyen"],
          "role": dong["vai_tro"],
          "emailAddress": dong["email_bi_go"]}).execute()
```
Ghi dòng mới `loai_su_kien: "cap_lai"`, `trang_thai: "da_cap_lai"`, kèm `nguoi_duyet`, `thoi_diem_duyet`, `permission_id_moi`, và **`ngay_ra_soat_lai`** (mặc định 30 ngày sau). **Không sửa dòng `go_quyen` cũ** — lịch sử phải đọc được từ đầu đến cuối.

### 4.4 Ba luật chặt hơn cho trường hợp nhạy cảm

1. **Cấp lại cho địa chỉ NGOÀI miền:** phải có duyệt riêng cho **từng tệp**, không duyệt theo lô. Ghi thêm `rui_ro: "ngoai_mien"`.
2. **Cấp lại cho người đã nghỉ việc:** mặc định là **từ chối**. Nếu vẫn cần, cấp `reader` có hạn, đặt `ngay_ra_soat_lai` trong vòng 7 ngày.
3. **Tệp chứa số tài khoản ngân hàng, lương, hợp đồng, giấy tờ tùy thân:** luôn trình riêng, nêu rõ tính chất tệp trong phiếu để người duyệt biết họ đang duyệt cái gì.

### 4.5 Rà soát định kỳ

Mỗi 30 ngày, lọc các dòng `da_cap_lai` có `ngay_ra_soat_lai` đã tới hạn, lập bảng hỏi người duyệt: **việc dang dở xong chưa, có gỡ lại không?** Gỡ lại thì ghi dòng `go_quyen` mới — vòng đời khép kín.

---

## 5. Nghiệm thu — bắt buộc trước khi báo hoàn thành

Không được nói "xong" nếu chưa qua đủ **năm** cửa:

| # | Cửa nghiệm thu | Ngưỡng đạt |
|---|---|---|
| 1 | Quét lại từng My Drive theo nguyên tắc 2.2 | 0 tệp có nội dung; chỉ còn vỏ rỗng, lối tắt, và tệp trong danh sách loại trừ |
| 2 | Đối chiếu tổng vào–ra | (số tệp đã chuyển + đã nhân bản) + (số tệp còn lại) = số tệp ở bước 0, sai lệch **0** |
| 3 | Đọc lại `about().storageQuota` | Mức giảm khớp với dung lượng đã chuyển, sai lệch dưới 5% (có trễ cập nhật 24–48 giờ) |
| 4 | **Đối chiếu sổ quyền** | Số dòng `go_quyen` = số quyền thực tế đã biến mất (đo bằng chính lần quét trước/sau), sai lệch **0**. Mọi dòng có đủ 14 trường |
| 5 | Kiểm tra ngẫu nhiên trên giao diện web | Mở 5 thư mục bất kỳ ở đích, cấu trúc và nội dung khớp với nguồn |

**Sau khi qua đủ năm cửa, phải hỏi người giao việc (người hoặc agent điều phối) đúng năm câu này và ghi lại câu trả lời:**

1. Cấu trúc thư mục ở đích có đúng như anh/chị hình dung không, hay cần xếp lại?
2. Có nhánh nào em đã chuyển mà lẽ ra phải giữ nguyên chỗ cũ không?
3. Mức độ chi tiết của bảng phân loại đã đủ để làm việc chưa, hay cần thêm cột?
4. Còn tài khoản hoặc thư mục nào anh/chị biết là có mà chưa thấy trong báo cáo không?
5. **Danh sách quyền đã gỡ có chỗ nào cần cấp lại ngay không, và ai được quyền duyệt việc cấp lại về sau?**

Nếu người giao việc trả lời "chưa đạt" ở bất kỳ câu nào, quay lại đúng bước liên quan, **không vá tạm**.

**Việc dọn cuối cùng — luôn để người giao việc tự làm:**
- Dọn sạch thùng rác (xoá vĩnh viễn).
- Gỡ quyền tạm đã cấp ở bước 1 — agent chạy được, nhưng phải báo cáo danh sách và chờ xác nhận, và **ghi vào sổ quyền** như mọi lần gỡ khác.

---

## 6. Bảng lỗi đã mắc — đọc trước khi bắt đầu

| Lỗi | Triệu chứng | Cách tránh |
|---|---|---|
| Đếm bằng `'me' in owners` | Báo "Drive đã rỗng" trong khi còn hàng nghìn tệp của người khác | Nguyên tắc 2.2 |
| Vòng thử lại chỉ bắt `HttpError` | Hàng trăm lỗi "Unable to find the server", mất cả nhánh | Nguyên tắc 2.3 |
| Đệ quy không lặp lại cả tài khoản | Script báo "XONG" nhưng còn 141 GB | Bước 3, lặp tới khi không tăng |
| Nhân bản trước khi gỡ chia sẻ chéo | Sinh ra 282 GB bản trùng | Đúng thứ tự bước 2 → 3 → 4 |
| Xoá thư mục đích khi tác vụ đang ghi | 31.000 tệp tồn tại nhưng vô hình trên giao diện | Bước 4, không chạm thư mục đích |
| Nhân bản theo lối tắt | Suýt nhân đôi một kho 142 GB | Bước 4, lần theo `shortcutDetails.targetId` |
| Nối bước bằng `pgrep` | Dây chuyền chờ vĩnh viễn rồi chết khi máy ngủ | Nguyên tắc 2.6 |
| **Ghi đè sổ quyền** | Mất dấu 14 quyền tạm đã cấp, phải dựng lại từ danh sách quyền đang sống | Nguyên tắc 2.8, chỉ mở ở chế độ nối thêm |
| **Gỡ quyền rồi mới ghi sổ** | Tiến trình chết giữa hai lệnh ⇒ quyền mất không dấu vết | Nguyên tắc 2.8, ghi trước gỡ sau |
| Xoá thư mục tích hợp rỗng | Đứt kết nối đổ dữ liệu của ứng dụng | Nguyên tắc 2.7 |
| Chia sẻ thư mục cho thành viên bộ nhớ dùng chung | Lệnh chạy xong nhưng không có tác dụng | Bước 2, gỡ thành viên trước |

---

## 7. Sản phẩm bàn giao

Mỗi lần chạy skill này phải để lại đủ **năm** tệp, đặt tên có ngày tháng, không ghi đè bản cũ:

1. `_chi_muc_<đích>_<ngày>.jsonl` — chỉ mục toàn bộ: mã tệp, tên, loại, kích cỡ, mã băm, **đường dẫn đầy đủ**, **chủ sở hữu gốc**, ngày tạo, ngày sửa. Đây là nền để nạp vào hệ tri thức (brain) và là căn cứ phân loại.
2. `<số>_PHAN_LOAI_<ngày>.xlsx` — bảng duyệt cho người giao việc, có cột **DUYỆT** dạng danh sách chọn.
3. `<số>_RAC_<ngày>.xlsx` — bảng rác đề xuất, tách theo nhóm, kèm dung lượng thu hồi được.
4. `_*_hoantac_<ngày>.jsonl` — nhật ký hoàn tác cho mọi thao tác đã làm: mã tệp, thư mục cha cũ, thư mục cha mới.
5. **`_so_quyen_<tổ chức>.jsonl`** — sổ quyền chỉ-nối-thêm theo mục 4, có bản sao trên bộ nhớ dùng chung. **Tệp này sống lâu hơn đợt việc** — mọi lần cấp lại quyền về sau đều đọc và ghi tiếp vào đây.

Kèm theo là **bảng tóm tắt sổ quyền cho người đọc** (định dạng `.xlsx`): mỗi dòng một quyền đã gỡ, có cột **XIN CẤP LẠI** để người dùng đánh dấu trực tiếp — đừng bắt họ đọc `.jsonl`.

**Mọi bảng có số phải qua một lượt kiểm tra độc lập trước khi giao** — tối thiểu ba phép kiểm: (a) mọi mục đề xuất xoá đều còn tồn tại trong chỉ mục đang sống; (b) không nhóm trùng nào bị xoá sạch mà không giữ lại bản nào; (c) mọi dòng trong sổ quyền có đủ 14 trường bắt buộc. Cả ba phải trả về **0** lỗi.