mat_khau = input("Nhập mật khẩu: ")
a = 0
if len(mat_khau) >= 8:
    for i in mat_khau:
        if i.isupper():
            print("✅ Mật khẩu hợp lệ và an toàn!")
            break
        else:
            a = a + 1
        if a == len(mat_khau):
            print("❌ Mật khẩu phải chứa ít nhất 1 chữ viết hoa!")
else:
    print("❌ Mật khẩu quá ngắn!")