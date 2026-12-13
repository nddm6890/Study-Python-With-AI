import json
try:
    with open("users.json", "r", encoding="utf-8") as file:
        database = json.load(file)
except FileNotFoundError:
    database = {}
username = str(input("Nhập tên tài khoản mới: "))
role = str(input("Nhập vai trò của bạn: "))

if username not in database:
    database[username] = {"class" : role, "balance" : "0"}
    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(database, file, ensure_ascii=False, indent=4)
    print("🎉 Đăng ký thành công! Toàn bộ database đã được cập nhật vào users.json")
else: 
    print("Tài khoản này đã được đăng kí rồi ")
