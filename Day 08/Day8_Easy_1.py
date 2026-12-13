def kiem_tra_trang_thai(status):
    if status == "Active":
        return True
    else: 
        return False
def tinh_tien_nap(balance, tien_nap):
    tong_tien = balance + tien_nap
    return tong_tien
status = str(input("Nhập trạng thái tài khoản (Active/Banned): "))
trang_thai = kiem_tra_trang_thai(status)
if trang_thai == True:
    print("-> Kiểm tra: Tài khoản đủ điều kiện giao dịch!")
    balance = int(input("Nhập số dư hiện tại của tài khoản: "))
    tien_nap = int(input("Nhập số tiền muốn nạp: "))
    tong_tien = tinh_tien_nap(balance, tien_nap)
    print(f"Số dư mới sau khi nạp: {tong_tien}")
else:
    print("-> Kiểm tra: Tài khoản này đã bị khóa, không thể nạp tiền!")