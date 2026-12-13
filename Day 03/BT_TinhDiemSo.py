ha_guc = int(input("Nhập số mạng hạ gục: "))
ho_tro = int(input("Nhập số mạng hỗ trợ: "))
bi_giet = int(input("Nhập số lần bị chết: "))
diem_tran_dau = (ha_guc*3) + ho_tro
mvp = diem_tran_dau > 20 and bi_giet == 0
if mvp == True:
    mvp = "Có"
else:
    mvp = "Không"
if diem_tran_dau >= 25:
    xep_hang = "S"
elif 15 <= diem_tran_dau < 25:
    xep_hang = "A"
elif 0 <= diem_tran_dau < 15:
    xep_hang = "B"
else:
    print("Dữ liệu trận đấu không hợp lệ")
    xep_hang = "N/A"
    mvp = "N/A"
print(f"Điểm trận đấu của bạn là: {diem_tran_dau}")
print(f"Danh hiệu MVP: {mvp}")
print(f"Xếp hạng trận đấu: {xep_hang}")