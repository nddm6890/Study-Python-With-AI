thoi_gian_dung = int(input("Nhập thời gian không tương tác: "))
toc_do = float(input("Nhập tốc độ nhân vật: "))

trang_thai_afk = thoi_gian_dung > 60 and toc_do == 0
print(trang_thai_afk)