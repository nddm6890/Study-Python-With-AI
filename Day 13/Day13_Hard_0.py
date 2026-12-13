import json
import datetime
try:
    with open("vip_db.json", "r", encoding="utf-8") as file:
        database = json.load(file)
except FileNotFoundError:
    database = {}
username = str(input("Nhập username: "))
bay_gio = datetime.datetime.now()
khoang_cho = datetime.timedelta(days=3) 
ngay_het_han = bay_gio + khoang_cho
ngay_het_han_new = ngay_het_han.strftime("%d/%m/%Y %H:%M:%S")
if username not in database:
    database[username] = {"status" : "VIP", "expire" : ngay_het_han_new}
    with open("vip_db.json", "w", encoding="utf-8") as file:
        json.dump(database, file, ensure_ascii=False, indent=4)
    print(f"🎉 Kích hoạt VIP thành công cho {username}! Hạn dùng đến ngày: {ngay_het_han_new}.")
else:
    print(f"User {username} đã nạp VIP rồi")