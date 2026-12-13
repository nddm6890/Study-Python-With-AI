username = str(input("Nhập tên tài khoản vi phạm: "))
reason = str(input("Nhập lý do vi phạm: "))
try: 
    with open("banlist.txt", "w") as file:
        file.write(f"{username} | {reason}\n")
    print("🎉 Hệ thống đã lưu nhật ký phạt vào file banlist.txt thành công!")
except FileNotFoundError:
    print("❌ Lỗi: Không tìm thấy file banlist.txt. Vui lòng kiểm tra lại đường dẫn.")