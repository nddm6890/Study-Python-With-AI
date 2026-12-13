print("--- HỆ THỐNG QUẢN LÝ CHAT ---")
tucam = ["hack", "cheat", "scam"]
a = len(tucam)
print(f"Hiện tại hệ thống đang chặn {a} từ nguy hiểm")
print("Danh sách các từ hiện tại")
for i in range(a):
    print(f" - {tucam[i]}")
print("------------------------------")
tumoi = str(input("Nhập thêm từ cấm muốn bổ sung: "))
tucam.append(tumoi)
print("[CẬP NHẬT THÀNH CÔNG]")
a = len(tucam)
print(f"Hiện tại hệ thống đang chặn {a} từ nguy hiểm")
print("Danh sách các từ hiện tại")
for i in range(a):
    print(f" - {tucam[i]}")
print("------------------------------")