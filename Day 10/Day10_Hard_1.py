clan_funds = 100000  # Quỹ ngân khố của Clan (100k)
staff_database = {
    "ayurii": {"role": "Admin"},
    "noob_player": {"role": "Staff"},
    "scammer123": {"role": "Banned"}
}
try:
    username = str(input("Nhập tên tài khoản: "))
    sotienrut = int(input("Nhập số tiền muốn rút (VND): "))
    if staff_database[username]['role'] == "Banned":
        raise Exception("Tài khoản đã bị khóa!")
    elif staff_database[username]['role'] == "Staff":
        raise Exception("Chỉ có chức vụ Admin mới được phép rút tiền quỹ!")
    elif sotienrut > clan_funds:
        raise Exception("Quỹ Clan không đủ số dư để rút!")
    else:
        clan_funds -= sotienrut
        print(f"🎉 Rút tiền thành công! Số tiền đã rút: {sotienrut} VND")
        print(f"\nSố dư quỹ Clan còn lại: {clan_funds} VND")
except KeyError:
    print("❌ THẤT BẠI: Tài khoản không tồn tại trong hệ thống!")
except ValueError:
    print("❌ THẤT BẠI: Vui lòng chỉ nhập số nguyên, không nhập chữ!")
except Exception as e:
    print(f"❌ THẤT BẠI: Đã xảy ra lỗi không xác định: {e}")