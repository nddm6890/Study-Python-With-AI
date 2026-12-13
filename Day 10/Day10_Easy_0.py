try: 
    tong_tien = int(input("Nhập tổng số tiền quỹ giải thường (VND): "))
    so_nguoi = int(input("Nhập số người tham gia: "))
    tienmoinguoi = tong_tien / so_nguoi
    print(f"\n🎉 Mỗi người sẽ nhận được: {tienmoinguoi} VND")
except ValueError: 
    print("❌ THẤT BẠI: Vui lòng chỉ nhập số nguyên, không nhập chữ!")
except ZeroDivisionError:
    print("❌ THẤT BẠI: Số người tham gia phải lớn hơn 0!")
except Exception as e:
    print(f"❌ THẤT BẠI: Đã xảy ra lỗi không xác định: {e}")