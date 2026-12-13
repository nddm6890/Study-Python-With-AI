don_hang = [("ayurii", 400), ("noob_player", 80), ("scammer123", 1700), ("shark_roblox", 800), ("pro_gamer", 450)]
def lay_robux(item):
    return item[1]
don_hang.sort(key=lay_robux)
don_hang.reverse
top_3 = don_hang[:3]
i = 1
print(f"=== HỆ THỐNG XỬ LÝ ĐƠN HÀNG VIP === \nHiện tại đang có tổng cộng {len(don_hang)} đơn hàng trong hệ thống.\n\n--- DANH SÁCH 3 ĐƠN HÀNG LỚN NHẤT ĐƯỢC ƯU TIÊN SHIP TRƯỚC ---")
for ten, soluong in enumerate(top_3):
    print(f"{ten+1}. Khách hàng: {soluong[0]} | Số lượng: {soluong[1]} Robux")
print("-----------------------------------------------------------\n Hệ thống: Đang tiến hành chuyển đổi cổng thanh toán...")