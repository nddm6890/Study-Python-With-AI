chuoi_lenh = input("Nhập lệnh Bot: ")
if chuoi_lenh[0] == "!":
    check = chuoi_lenh.split("_")
    if len(check) == 3:
        if check[0] == "!pay":
            if check[2].isdigit():
                print("✅ Lệnh hợp lệ! Hệ thống đã trích xuất dữ liệu:")
                print(f"👤 Người nhận: {str(check[1])}")
                print(f"💰 Số tiền chuyển: {int(check[2])} VND")
            else:
                print("❌ Số tiền nhập vào phải là ký tự số thuần túy!")
        else:
            print("❌ Sai cấu trúc lệnh pay! Cú pháp chuẩn: !pay_ten_sotien")
    else:
        print("❌ Sai cấu trúc lệnh pay! Cú pháp chuẩn: !pay_ten_sotien")
else:
    print("❌ Lệnh không hợp lệ! Phải bắt đầu bằng dấu !")