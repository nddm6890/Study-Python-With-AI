import json
import datetime
try:
    with open("vip_db.json", "r", encoding="utf-8") as file:
        database = json.load(file)
except FileNotFoundError:
    database = {}
username = str(input("Nhập username: "))
if username in database:
    han_dung_chuoi = database[username]["expire"]
    time_het_han = datetime.datetime.strptime(han_dung_chuoi, "%d/%m/%Y %H:%M:%S")
    if datetime.datetime.now() > time_het_han:
        print(f"❌ VIP của tài khoản {username} đã hết hạn vào lúc {han_dung_chuoi}!")
    else:
        print(f"✅ Tài khoản {username} vẫn đang trong thời gian VIP. Hạn dùng: {han_dung_chuoi}")
else:
    print(f"Tài khoản {username} chưa đăng kí VIP")