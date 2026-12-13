def createembed(title,desc, color ="Blue", thumbnail = None, footer="Powered bt Ayurii Bot"):
    embed = {
        "title": title,
        "description": desc,
        "color": color,
        "thumbnail": thumbnail,
        "footer": footer
    }
    return embed    
print("--- TIN NHẮN 1: CẬP NHẬT ---")
print(createembed("Update Version 2.0", "Bảo trì hệ thống nạp thẻ và nâng cấp Bot."))
print("\n--- TIN NHẮN 2: CẢNH BÁO ---")
print(createembed("Lỗi Hệ Thống","Tài khoản ko đủ số dư.",color="Red"))
print("\n--- TIN NHẮN 3: SỰ KIỆN ---")
print(createembed("Sự Kiện Đua Top Robux", "Phần quà lên tới 10.000 Robux cho Top 1.", color ="Red", thumbnail = "image_cup_vang.png", footer="Event kết thúc vào ngày 15/6"))