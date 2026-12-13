so_giay = int(input("Nhập số giây muốn theo dõi: "))
solan = 0
for i in range(so_giay):
    click = int(input(f"Nhập số giây thứ {i+1}: "))
    if click >= 20:
        solan = solan + 1
        print("Nghi vấn sử dụng hack")
        if solan >= 3:
            print("Đã ban player - NGHI VẤN SỬ DỤNG HACK")
            exit()
    else:
        print("An Toàn!!")
print(f"Kết quả: Tài khoản an toàn. Tổng số lần vi phạm: {solan}")