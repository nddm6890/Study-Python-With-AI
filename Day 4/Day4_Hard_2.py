soluong = int(input("Nhập số lượng gói đồ muốn kiểm tra: "))
cache = 0
min = 0
max = 0
for i in range(soluong):
    cache = int(input(f"Nhập giá tiền gói {i+1}: "))
    if i == 0:
        min = cache
        max = cache
    else:
        if cache >= max:
            max = cache
        if cache <= min:
            min = cache
print("------------------------------------")
print("|[Quét xong dữ liệu]")
print(f"|Gói có giá trị đắt nhất là: {max} Robux")
print(f"|Gói có giá trị rẻ nhất là: {min} Robux")

