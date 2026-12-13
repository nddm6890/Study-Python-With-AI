user_database = {
    "ayurii": {"level": 15, "balance": 45000, "status": "Active"},
    "scammer123": {"level": 5, "balance": 1200, "status": "Banned"},
    "pro_gamer": {"level": 22, "balance": 85000, "status": "Active"},
    "noob_player": {"level": 1, "balance": 0, "status": "Active"},
    "shark_roblox": {"level": 18, "balance": 120000, "status": "Active"}
}
pick = 0
while pick < 4:
    print("=== MENU QUẢN LÝ SHOP BOT ===")
    print("1. Xem danh sách tài khoản")
    print("2. Nạp tiền cho khách hàng")
    print("3. Lọc Top 2 Đại Gia (Active)")
    print("4. Thoát hệ thống")
    pick = int(input("Chọn tính năng (1-4): "))
    if pick == 1:
        print("--- DANH SÁCH TÀI KHOẢN ---")
        for name, info in user_database.items():
            print(f"- Tài khoản: {name} | Cấp độ: {info['level']} | Số dư: {info['balance']} | Trạng thái: {info['status']}")
        print("-----------------------------\n")
    elif pick == 2: 
        name_nap = str(input("Nhập tên tài khoản cần nạp: "))
        if name_nap in user_database:
            tien_nap = int(input("Nhập số tiền nạp: "))
            user_database[name_nap]["balance"] = user_database[name_nap]["balance"] + tien_nap
            print(f"[THÀNH CÔNG] Tài khoản {name_nap} đã được cộng {tien_nap}. Số dư mới: {user_database[name_nap]['balance']}")
            print("---------------------------------------------\n")
        else:
            print("[LỖI] Tài khoản không tồn tại trong hệ thống.")
            print("---------------------------------------------\n")
    elif pick == 3:
        danh_sach_loc = []
        for name, info in user_database.items():
            if info["status"] == "Active":
                danh_sach_loc.append((name, info["balance"]))
        danh_sach_loc.sort(key=lambda x:x[1])
        danh_sach_loc.reverse()
        top_2_dai_gia = danh_sach_loc[:2]
        print("--- TOP 2 ĐẠI GIA ĐỦ ĐIỀU KIỆN NHẬN QUÀ ---")
        for number ,player in enumerate(top_2_dai_gia):
            print(f"Top {number + 1}: Tài khoản: {player[0]} | Số dư: {player[1]}")
        print("---------------------------------------------\n")
    else:
        print("Đang thoát hệ thống... Hẹn gặp lại!")
        break
"""
======================================================================
MINI PROJECT WEEK 1: HỆ THỐNG QUẢN LÝ TÀI KHOẢN & LỌC GIAO DỊCH SHOP BOT
======================================================================
Mục tiêu: Vận dụng toàn bộ kiến thức Tuần 1 (Biến, Vòng lặp, If-Else, 
          List, Tuple, Dictionary, Lambda Sort, Slicing).

Cấu trúc Database lồng nhau:
- user_database = { "username": {"level": int, "balance": int, "status": str} }

Hệ thống chạy liên tục trong vòng lặp 'while True' với Menu 4 tính năng:

1. XEM DANH SÁCH TÀI KHOẢN:
   - Duyệt qua Database bằng vòng lặp .items().
   - In ra toàn bộ thông tin của từng User một cách sạch đẹp, trực quan.

2. NẠP TIỀN CHO KHÁCH HÀNG:
   - Nhập 'Username' và 'Số tiền nạp' từ bàn phím.
   - Kiểm tra bảo mật: 
        + Nếu có User: Cộng dồn tiền vào 'balance' và in số dư mới.
        + Nếu không có User: In cảnh báo để tránh làm sập chương trình (KeyError).

3. LỌC TOP 2 ĐẠI GIA (ACTIVE):
   - Chỉ lọc những tài khoản có trạng thái "Active" (loại bỏ "Banned").
   - Đưa dữ liệu (Tên, Số dư) từ Dictionary vào một List Tuple mới.
   - Dùng Lambda Sort sắp xếp theo Số dư và đảo ngược để tiền nhiều đứng đầu.
   - Dùng Slicing [:2] để cắt và vinh danh Top 2 người giàu nhất.

4. THOÁT HỆ THỐNG:
   - Sử dụng lệnh break để bẻ gãy vòng lặp và dừng chương trình.
======================================================================
"""