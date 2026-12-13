
kho_robux = 50000
user_database = {
    "ayurii": {"balance": 200000, "status": "Active"},
    "noob_player": {"level": 1, "balance": 5000, "status": "Active"},
    "scammer123": {"balance": 200000, "status": "Banned"}
}
def kiem_tra_giao_dich(username, so_luong_mua):
    global kho_robux
    if username in user_database:
        if user_database[username]["status"] == "Active":
            if so_luong_mua <= kho_robux:
                return "Hợp lệ"
            else: 
                return "Kho không đủ Robux!"
        else:
            return "Tài khoản đã bị khóa!"
    else:
        return "Tài khoản không tồn tại!"

def tinh_tien_phai_tra(so_luong_mua):
    global kho_robux
    rb = 150 # Giá 1 Robux là 150 VNĐ
    if so_luong_mua >= 1000:
        tien_tra = so_luong_mua * rb * 0.9 # Giảm 10% cho đơn hàng từ 1000 Robux trở lên
    else:
        tien_tra = so_luong_mua * rb
    return tien_tra
def xu_ly_mua_hang(username, so_luong_mua):
    global kho_robux
    trang_thai = kiem_tra_giao_dich(username, so_luong_mua)
    if trang_thai == "Hợp lệ":
        tien_tra = tinh_tien_phai_tra(so_luong_mua)
        if user_database[username]["balance"] >= tien_tra:
            so_du = user_database[username]["balance"] - tien_tra
            user_database[username]["balance"] = so_du
            kho_robux -= so_luong_mua
            return "Giao dịch thành công"
        else:
            return "Số dư tài khoản không đủ!"
    else:
        return trang_thai
username = input("Nhập tên tài khoản mua: ")
so_luong_mua = int(input("Nhập số lượng Robux muốn mua: "))
print("")
ket_qua = xu_ly_mua_hang(username, so_luong_mua)

print("[HỆ THỐNG XỬ LÝ ĐƠN HÀNG...]")

if ket_qua == "Giao dịch thành công":
    print(f"Trạng thái giao dịch: {ket_qua}")
    print(f"- Tài khoản {username} đã mua {so_luong_mua} Robux với giá {tinh_tien_phai_tra(so_luong_mua)} VNĐ")
    print(f"- Số dư tài khoản sau giao dịch: {user_database[username]['balance']} VNĐ")
    print(f"- Số lượng Robux còn lại trong kho: {kho_robux} Robux")
else:
    print(f"❌ THẤT BẠI: {ket_qua}")