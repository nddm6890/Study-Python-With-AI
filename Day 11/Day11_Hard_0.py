hanhdong = str(input("Nhập hành động của Bot: "))
try:
    with open("bot_logs.txt", "a", encoding="utf-8") as file:
        file.write(f"{hanhdong}\n")
    print("🎉 Đã ghi nhận nhật ký hoạt động!")
except Exception as e:
    print(f"❌ Lỗi: {e}. Vui lòng kiểm tra lại đường dẫn.")
