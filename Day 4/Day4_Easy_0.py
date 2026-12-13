a = str(input("Nhập văn bản: "))
b = int(input("Nhập số lần chạy: "))

if b <= 10:
    for c in range(b):
        print(f"[Lần {c+1}] BOT: {a}")
else:
    print("Hệ thống phát hiện spam!!")