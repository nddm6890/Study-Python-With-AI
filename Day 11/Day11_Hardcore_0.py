ma_code = str(input("Nhập mã Giftcode: "))
so_tien = int(input("Nhập số tiền thưởng: "))
try: 
    with open("giftcodes.txt", "a", encoding="utf-8") as file:
        file.write(f"{ma_code} | {so_tien}\n")
    print("🎉 Hệ thống đã lưu Giftcode vào file giftcodes.txt thành công!")
except Exception as e:
    print(f"❌ Lỗi: {e}. Vui lòng kiểm tra lại đường dẫn.")
try: 
    with open("giftcodes.txt", "r", encoding="utf-8") as file:
        print("\n--- DANH SÁCH GIFTCODE ---")
        lines = file.readlines()
        for line in lines:
            print(line.strip())
            data = line.strip().split(" | ")
            print(f"Mã: {data[0]} -> Số tiền thưởng: {data[1]}")
except Exception as e:
    print(f"❌ Lỗi: {e}. Vui lòng kiểm tra lại đường dẫn.")
