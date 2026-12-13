blacklist = ["ayurii", "scammer123", "noobpro"]
account = str(input("Nhập tên đăng nhập của bạn: ").lower())
for i in range(len(blacklist)):
    if account == blacklist[i]:
        print("🚨 TÀI KHOẢN ĐÃ BỊ KHÓA TRÊN HỆ THỐNG!")
        exit()       
print("✅ Đăng nhập thành công! Chúc bạn chơi game vui vẻ.")

