# Danh sách loại trừ — chuẩn CRM RJ

Áp dụng khi ghi vận động viên vào master (giống lúc dựng data-all).

- Email nội bộ: mọi địa chỉ kết thúc `@racejungle.com` hoặc `@5bib.com`.
- Email cụ thể: `{{SKY_SEC:EMAIL_LOAI_TRU_1}}`.
- Số điện thoại (khoá 9 số cuối): `{{SKY_SEC:SDT_LOAI_TRU_1}}`, `{{SKY_SEC:SDT_LOAI_TRU_2}}` — cả số điện thoại chính lẫn số điện thoại khẩn.
- Người theo (namekey không dấu, không phụ thuộc thứ tự) + ngày sinh: danh sách nằm ở biến `{{SKY_SEC:DS_LOAI_TRU_TEN_NGAY_SINH}}` (mỗi phần tử là cặp namekey và ngày sinh dd/mm/yyyy).

> namekey = ghép các từ trong tên đã bỏ dấu, đổi đ→d, xếp theo thứ tự chữ cái. Chỉ tính vận động viên trạng thái ACTIVE/SENT.
