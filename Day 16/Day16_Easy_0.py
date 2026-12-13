def hien_thi_menu():
    print("====== HỆ THỐNG QUẢN LÝ CLAN MINECRAFT ======")
    print("1. Đăng ký thành viên Clan mới.")
    print("2. Thực thi lệnh Admin (Set Xu).")
    print("3. Vòng quay Gacha (1000 xu/lượt).")
    print("4. Xem danh sách thành viên.")
    print("5. Thoát.")
    print("=============================================")
pick = 0
while pick <= 5:
    hien_thi_menu()
    pick = int(input("👉 Chọn tính năng (1-5): "))
    print(f"Bạn đã chọn tính năng {pick}")
    if pick == 5: 
        break