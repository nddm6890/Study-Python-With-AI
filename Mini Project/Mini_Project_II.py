import json
import datetime
import random
try:
    with open("clan_db.json", "r", encoding="utf-8") as file:
        database = json.load(file)
except FileNotFoundError:
    database = {}
pick = 0
a = 0
b = 0
#MENU
print("====== HỆ THỐNG QUẢN LÝ CLAN MINECRAFT ======")
print("1. Đăng ký thành viên Clan mới")
print("2. Thực thi lệnh Admin (Set Xu).")
print("3. Vòng quay Gacha (1000 xu/lượt).")
print("4. Xem danh sách thành viên.")
print("5. Thoát.")
while 0 <= 5:
    pick = int(input("👉 Chọn tính năng (1-5): "))
    if pick == 1:
        username = str(input("Nhập username đăng kí: "))
        if username in database:
            print("Tên này đã được đăng kí")
        else: 
            password = str(input("Hãy tạo mật khẩu cho tài khoản của bạn: "))
            if len(password) >= 8:
                for i in password:
                    if i.isupper():
                        b = 1
                    else:
                        a = a + 1
                    if a == len(password):
                        print("❌ Mật khẩu phải chứa ít nhất 1 chữ viết hoa!")
            else:
                print("❌ Mật khẩu quá ngắn!")
            if b == 1:
                database[username] = {"role": "Member", "xu": 2000}
                with open("clan_db.json", "w", encoding="utf-8") as file:
                    json.dump(database, file, indent=4, ensure_ascii=False)
                print("✅ Mật khẩu hợp lệ, đã lưu vào database!")
        print("=====================================\n")
    elif pick == 2:
        chuoi_lenh = input("Nhập lệnh Bot: ")
        if chuoi_lenh[0] == "!":
            check = chuoi_lenh.split("_")
            if len(check) == 3:
                if check[0] == "!setxu":
                    if check[1] in database:
                        if check[2].isdigit():
                            database[check[1]]["xu"] = check[2]
                            with open("clan_db.json", "w", encoding="utf-8") as file:
                                json.dump(database, file, indent=4, ensure_ascii=False)
                            print(f"✅ Đã cập nhật {check[2]} xu cho {check[1]}")
                            time = datetime.datetime.now()
                            time_new = time.strftime("%d/%m/%Y %H:%M:%S")
                            with open("clan_logs.txt", "a", encoding="utf-8") as file:
                                file.write(f"[{time_new}] Admin đã set {check[2]} cho {check[1]}")
                            print(f"📝 Đã cập nhật vào clan logs: [{time_new}] Admin đã set {check[2]} cho {check[1]}")
                        else: 
                            print("❌ Số tiền nhập vào phải là ký tự số thuần túy!")
                    else:
                        print(f"{check[1]} không tồn tại trong hệ thống")
                else:
                    print("❌ Sai cấu trúc lệnh setxu! Cú pháp chuẩn: !setxu_tennguoi_soxu")
            else:
                print("❌ Sai cấu trúc lệnh setxu! Cú pháp chuẩn: !setxu_tennguoi_soxu")
        else:
            print("❌ Lệnh không hợp lệ! Phải bắt đầu bằng dấu !")
        print("=====================================\n")
    elif pick == 3:
        username = str(input("Nhập tên tài khoản quay Gacha: "))
        xu = database[username]["xu"]
        if username in database:
            if int(xu) >= 1000:
                database[username]["xu"] = int(xu) - 1000
                with open("clan_db.json", "w", encoding="utf-8") as file:
                    json.dump(database, file, indent=4, ensure_ascii=False)
                qua = ["Cúp Kim Cương 💎", "Kiếm Sắt ⚔️", "Khối Đất 🪵"]
                tyle = [10, 30, 60]
                ket_qua = random.choices(qua, weights=tyle, k=1)[0]
                print(f"🎉 [GACHA] Chúc mừng ayurii đã quay trúng: {ket_qua}!")
                print(f"💰 Số dư còn lại: {database[username]["xu"]} xu")
            else:
                print("❌ Số dư không đủ để Gacha")
        else:
            print("❌ Người dùng không tồn tại trong hệ thống")
        print("=====================================\n")
    elif pick == 4:
        if len(database) == 0:
            print("📭 Clan hiện tại chưa có thành viên nào!")
        else:
            for username in database:
                roles = database[username]["role"]
                coin = database[username]["xu"]
                print(f"👤 Tên: {username} | 🎖️ Chức vụ: {roles} | 💰 Số xu: {coin} xu")
        print("=====================================\n")
    elif pick == 5:
        print("=========================================\n")
        print("ĐÃ THOÁT HỆ THỐNG QUẢN LÝ CLAN MINECRAFT")
        print("=========================================\n")
        break