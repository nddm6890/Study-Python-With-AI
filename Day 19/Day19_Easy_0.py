def tinh_tien_gacha(loai):
    if loai == "vip":
        coin = 800
    elif loai == "normal":
        coin = 1000
    else: 
        coin = "error"
    return coin
loai = input("Nhập loại tài khoản (normal/vip): ")
so_tien_tru = tinh_tien_gacha(loai)
print(f"💰 Hệ thống sẽ trừ {so_tien_tru} xu từ tài khoản của bạn.")