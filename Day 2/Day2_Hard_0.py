tong_so_tien = input("Tổng số tiền trên hoá đơn (VND): ")
tip = input("Bạn muốn tip thêm bao nhiêu phần trăm (Ví dụ: 5, 10, 15)?: ")
nguoi_dung = input("Nhập số người dùng: ")

tien_tip = int(tong_so_tien)*(float(tip)/100)
Tong_cuoi = tong_so_tien + tien_tip
tien_moi_nguoi = Tong_cuoi/nguoi_dung
tien_moi_nguoi_new = round(tien_moi_nguoi,2)

print(f"Mỗi người trong nhóm cần phải trả {tien_moi_nguoi_new}")