# Đoạn code này đang chứa cả 3 loại lỗi: Syntax, Runtime, và Logic!
def tinh_luong_clan(so_ngay_di_boss):
    # Lỗi 1: Gợi ý liên quan đến cú pháp xâu chuỗi
    luong = so_ngay_di_boss * 2000
    return luong

print("--- HỆ THỐNG PHÁT LƯƠNG CLAN ---")
ngay = int(input("Nhập số ngày đi Boss: "))

# Lỗi 2: Gọi hàm tính lương
tien_luong = tinh_luong_clan(ngay)

# Lỗi 3: Admin muốn phát thưởng thêm 5000 xu cho thành viên, nhưng kết quả tính sai!
tong_nhan = tien_luong + 5000

print(f"Tổng xu thành viên nhận được: {tong_nhan}")