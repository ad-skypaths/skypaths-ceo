# Quy tắc bắt buộc — create-race-homepage

1. **KHÔNG bịa** số liệu/giá/mã/quyền lợi/ngày. Chỉ dùng thông tin kiểm chứng (memory lịch giải, doc nội dung giải, CEO xác nhận). Thiếu → hỏi hoặc bỏ. (Suy đoán như "FAN100=100k theo tên" phải đánh dấu & xác nhận.)
2. **Giá công khai** hiển thị đúng; TUYỆT ĐỐI không lộ giá đại lý/nhóm trên trang công khai.
3. **Ảnh thật, raw, không logo/chữ**; ưu tiên tác giả chủ đích; loại ảnh edit/gallery-có-logo.
4. **Dựng khung content trước → CEO duyệt → mới build/design.** CEO có thể chê design nếu bỏ bước này.
5. **Lưu version, KHÔNG ghi đè** (landing v1/v2, khung v1/v2…). File cũ → folder "Old + chủ đề".
6. **SKILL NÀY KHÔNG DEPLOY.** Bản build xong thì bàn giao skill **`deploy-git-to-vercel`** — 3 cổng bắt buộc: CEO review local → CEO chốt version `vN.M` → Git deploy. **Chưa chốt version thì chưa được deploy** (chỉ push Git). Không tự upload GitHub web, không `vercel --prod`.
7. **Claude không nhập mật khẩu/đăng nhập hộ, không dán token.** CEO đăng nhập sẵn GitHub/Vercel/PA Vietnam/Haravan; push dùng `gh` đã login trên máy host.
8. Nút mua trỏ **product Haravan** thật; landing chỉ dẫn về đó, không tự xử lý thanh toán.
9. Đầu ra lưu trong **folder giải** (gắn rõ GIẢI+NĂM), không để lửng lơ.
10. Liên hệ mặc định: fanpage riêng của giải + email hỗ trợ RJ (không tự chế hotline).
