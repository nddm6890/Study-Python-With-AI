bot_config = {
    "bot_name" : "VietQR_Bot",
    "version" : "1.0",
    "status" : "Online",
    "prefix" : "!"
}

print("=== CẤU HÌNH BOT BAN ĐẦU ===")
for key, value in bot_config.items():
    print(f" - {key}: {value}")
print("============================\n")

prefix_moi = str(input("Nhập prefix mới: "))
soluong = int(input("Nhập số lượng server đang sử dụng bot: "))
bot_config["prefix"] = prefix_moi
bot_config["user"] = soluong

print("[CẬP NHẬT HỆ THỐNG THÀNH CÔNG]")
for key, value in bot_config.items():
    print(f" - {key}: {value}")
print("============================\n")