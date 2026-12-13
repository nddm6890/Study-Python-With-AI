# Danh sách mã code: [Số tiền thưởng, Số lần có thể sử dụng còn lại]
giftcodes = {
    "GIFTCODE50K": [50000, 3],
    "SUMMER2026": [20000, 1],
    "EVAYURII": [100000, 0]  # Mã này đã hết lượt dùng
}

user_database = {
    "ayurii": {"balance": 50000, "used_codes": []},
    "noob_player": {"balance": 10000, "used_codes": ["SUMMER2026"]} # Người này đã dùng mã này rồi
}
def kiemtracode(username, codenhap):
    if username in user_database:
        if codenhap in giftcodes:
            if codenhap in user_database[username]["used_codes"]:
                return "Tài khoản đã sử dụng mã code này trước đó!"
            else:
                if giftcodes[codenhap][1] <= 0:
                    return "Mã code này đã hết lượt sử dụng!" 
                else:  
                    return "Hợp lệ"
        else:
            return "Mã code không tồn tại trong hệ thống!"
    else:
        return "Tài khoản không tồn tại!"
def kichhoatcode(username, codenhap):
    trangthai = kiemtracode(username, codenhap)
    if trangthai == "Hợp lệ":
        tienthuong = giftcodes[codenhap][0]
        user_database[username]["balance"] += tienthuong
        user_database[username]["used_codes"].append(codenhap)
        giftcodes[codenhap][1] -= 1
        return f"Thành công"
    else:
        return trangthai
username = input("Nhập tên tài khoản: ")
codenhap = input("Nhập mã code muốn kích hoạt: ")
ketqua = kichhoatcode(username, codenhap)
print("\n[HỆ THỐNG ĐANG XỬ LÝ MÃ...]")
if ketqua == "Thành công":
    print("🎉 ĐỔI MÃ THÀNH CÔNG!")
    print(f"- Tài khoản {username} được cộng thêm {giftcodes[codenhap][0]} VNĐ.")
    print(f"- Số dư mới: {user_database[username]['balance']} VNĐ.")
    print(f"- Mã {codenhap} còn lại: {giftcodes[codenhap][1]} lượt sử dụng.")
else:
    print(f"❌ THẤT BẠI: {ketqua}")