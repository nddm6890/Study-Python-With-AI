import json

try:
    with open("database.json", "r", encoding="utf-8") as file:
        # json.load() sẽ bốc file json hóa thành một Dictionary chuẩn Python!
        database = json.load(file)
        
    # Từ đây, bạn thao tác biến database này như Dictionary bình thường
    print(database["ayurii"]["balance"]) 
except FileNotFoundError:
    print("File chưa tồn tại!")