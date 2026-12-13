user_database = {
    "ayurii": {"balance": 250000, "status": "Active"},
    "noob_player": {"balance": 5000, "status": "Banned"}
}
try: 
    username = str(input("Nhập tên tài khoản: "))
    if user_database[username]["status"] == "Banned":
        raise Exception("Tài khoản đã bị khóa!")
    else:
        print(f"Tài khoản {username} có số dư: {user_database[username]['balance']} VNĐ")
except KeyError:
    print("Tài khoản không tồn tại trong hệ thống!")
except Exception as e:
    print(f"Đã xảy ra lỗi không xác định: {e}")