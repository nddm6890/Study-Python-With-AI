sophut = int(input("Nhập số phút muốn theo dõi: "))
solan = 0
nhietdocu = 0
for i in range(sophut):
    nhietdo = int(input(f"Nhập nhiệt độ ở Phút {i+1}: "))
    if i == 0:
        print(f"[Phút {i+1}] Nhiệt độ: {nhietdo}°C -> Nhiệt dộ ổn định")
    else: 
        if nhietdo > nhietdocu:
            print(f"[Phút {i+1}] Nhiệt độ: {nhietdo}°C -> Cảnh báo: Nhiệt độ đang tăng!")
            solan = solan + 1
            if solan >= 3:
                    print("🚨 BÁO ĐỘNG ĐỎ: Nhiệt độ tăng liên tiếp 3 phút! Ngắt nguồn server khẩn cấp!")
                    exit()
        elif nhietdo < nhietdocu:
            print(f"[Phút {i+1}] Nhiệt độ: {nhietdo}°C -> Hạ nhiệt thành công")
            solan = 0
        elif nhietdo == nhietdocu:
            print(f"[Phút {i+1}] Nhiệt độ: {nhietdo}°C -> Nhiệt dộ ổn định")    
    nhietdocu = nhietdo
print(f"Kết quả: Hệ thống vượt qua đợt kiểm tra.")
