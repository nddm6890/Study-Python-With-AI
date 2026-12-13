def kiemtraten(nickname):
    check = nickname.find("admin")
    if check >=0:
        print(f"❌ Tên {nickname} không hợp lệ! Mạo danh Admin.")
    else:
        print(f"✅ Tên {nickname} hợp lệ! Sẵn sàng cấp tài khoản.")

nickname = input("Nhập tên: ")
kiemtraten(nickname)
