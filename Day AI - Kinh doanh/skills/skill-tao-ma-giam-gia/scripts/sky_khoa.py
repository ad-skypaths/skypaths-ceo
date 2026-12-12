#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sky_khoa.py — MỘT chỗ duy nhất để các script của plugin lấy khoá và mật khẩu (bản 1.1.10, 07/12/2026).

Thứ tự tìm (dừng ở chỗ đầu tiên có giá trị):
  1. Biến môi trường (dùng khi chạy trên máy ảo đám mây hoặc khi thử).
  2. Keychain máy Mac (kho mật khẩu của máy), do script luu-key.sh trong Sky's SEC lưu vào.
     Đọc bằng lệnh hệ thống: security find-generic-password -s <tên mục> -w
  3. Tệp trong thư mục Sky's SEC (mặc định ~/Documents/Sky Paths/[DẠY AI]/Sky's SEC, đổi bằng biến SKY_SEC_DIR).
  4. (Chỉ cho hệ quản trị Race Jungle) tệp cũ references/secret.local.json của skill sky-lay-du-lieu-he-quan-tri.

Không tìm thấy ở đâu cả: dừng, báo rõ thiếu mục nào, cần lưu ở đâu. KHÔNG in giá trị khoá ra màn hình hay nhật ký.

Dùng thử (chỉ báo CÓ hay KHÔNG, không in giá trị):
  python3 sky_khoa.py kiem
"""
import json, os, shutil, subprocess, sys

SEC_DIR_MAC_DINH = "~/Documents/Sky Paths/[DẠY AI]/Sky's SEC"

# Các hệ dùng tài khoản email + mật khẩu (cùng một nền máy chủ, đăng nhập POST /api/v1/auth/email/login)
HE_QUAN_TRI = {
    "rj": {  # Hệ quản trị Race Jungle
        "ten": "admin.racejungle.com",
        "base": "https://admin.racejungle.com",
        "env": ("RJ_ADMIN_EMAIL", "RJ_ADMIN_PASSWORD"),
        "keychain": ("rj-admin-email", "rj-admin"),
        "tep": "rj_admin_crm_secret.json",
    },
    "sp": {  # CRM Sky Paths
        "ten": "admin.skypaths.vn",
        "base": "https://admin.skypaths.vn",
        "env": ("SP_ADMIN_EMAIL", "SP_ADMIN_PASSWORD"),
        "keychain": ("skypaths-crm-email", "skypaths-crm"),
        "tep": "sp_admin_crm_secret.json",
    },
}

# Các khoá một giá trị (token)
KHOA_DON = {
    "haravan": {
        "ten": "Token ứng dụng riêng Haravan (Admin Skypaths)",
        "env": "HARAVAN_TOKEN",
        "keychain": "haravan-token",
        "tep": "haravan_token.txt",
    },
}


def sec_dir():
    return os.path.expanduser(os.environ.get("SKY_SEC_DIR", SEC_DIR_MAC_DINH))


def keychain(muc):
    """Đọc một mục trong Keychain máy Mac. Không phải Mac hoặc không có mục: trả None (không báo lỗi)."""
    if not muc or not shutil.which("security"):
        return None
    try:
        r = subprocess.run(["security", "find-generic-password", "-s", muc, "-w"],
                           capture_output=True, text=True, timeout=15)
    except Exception:
        return None
    v = (r.stdout or "").strip()
    return v if r.returncode == 0 and v else None


def _doc_tep(ten):
    p = os.path.join(sec_dir(), ten)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return f.read()


def tai_khoan(he="rj"):
    """Trả (email, mật khẩu) của hệ quản trị 'rj' hoặc 'sp'. Thiếu: dừng và báo."""
    c = HE_QUAN_TRI[he]
    e, p = os.environ.get(c["env"][0]), os.environ.get(c["env"][1])
    if e and p:
        return e, p
    e, p = keychain(c["keychain"][0]), keychain(c["keychain"][1])
    if e and p:
        return e, p
    raw = _doc_tep(c["tep"])
    if raw:
        d = json.loads(raw)
        if d.get("email") and d.get("password"):
            return d["email"], d["password"]
    if he == "rj":  # đường cũ, giữ để máy đang chạy không gãy
        cu = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                          "sky-lay-du-lieu-he-quan-tri", "references", "secret.local.json")
        if os.path.exists(cu):
            d = json.load(open(cu, encoding="utf-8"))
            if d.get("email") and d.get("password"):
                return d["email"], d["password"]
    sys.exit(
        f"Thiếu tài khoản {c['ten']}. Lưu theo MỘT trong ba cách:\n"
        f"  1. Keychain: chạy luu-key.sh trong Sky's SEC, mục '{c['keychain'][0]}' (email) và '{c['keychain'][1]}' (mật khẩu);\n"
        f"  2. Tệp {{{{SKY_SEC_DIR}}}}/{c['tep']} dạng {{\"email\": \"...\", \"password\": \"...\"}};\n"
        f"  3. Biến môi trường {c['env'][0]} / {c['env'][1]}.")


def khoa(ten):
    """Trả một khoá đơn (ví dụ 'haravan'). Thiếu: dừng và báo."""
    c = KHOA_DON[ten]
    v = os.environ.get(c["env"]) or keychain(c["keychain"])
    if not v:
        raw = _doc_tep(c["tep"])
        v = raw.strip() if raw else None
    if v:
        return v
    sys.exit(
        f"Thiếu {c['ten']}. Lưu theo MỘT trong ba cách:\n"
        f"  1. Keychain: chạy luu-key.sh trong Sky's SEC, mục '{c['keychain']}';\n"
        f"  2. Tệp {{{{SKY_SEC_DIR}}}}/{c['tep']} (chỉ một dòng là mã khoá);\n"
        f"  3. Biến môi trường {c['env']}.")


def kiem():
    """Báo CÓ hay KHÔNG từng khoá, không in giá trị."""
    def co(fn, *a):
        try:
            fn(*a)
            return "CÓ"
        except SystemExit:
            return "CHƯA CÓ"
    print("Thư mục Sky's SEC:", sec_dir(), "(có)" if os.path.isdir(sec_dir()) else "(KHÔNG thấy)")
    for he, c in HE_QUAN_TRI.items():
        print(f"- Tài khoản {c['ten']}: {co(tai_khoan, he)}")
    for k, c in KHOA_DON.items():
        print(f"- {c['ten']}: {co(khoa, k)}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "kiem":
        kiem()
    else:
        print(__doc__)
