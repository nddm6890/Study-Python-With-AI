ten_tho = input("Nhập biệt danh muốn đặt: ")
cat = ten_tho.split()
vi_tri_admin = ten_tho.find("admin")
if vi_tri_admin >= 0:
    print("❌ Tên không hợp lệ! Không được mạo danh Admin.")
else: 
    name = "-".join(cat)
    print(f"Tên biệt danh bạn đặt là: {name}")
