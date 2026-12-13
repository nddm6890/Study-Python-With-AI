def xu_phat_user(username, thoi_gian=7, ly_do="Vi phạm tiêu chuẩn cộng đồng"):
    print("--- LỆNH XỬ PHẠT TỪ ADMIN ---")
    print(f"[BAN] Tài khoản {username} đã bị khóa {thoi_gian} ngày. Lý do: {ly_do}\n")
xu_phat_user("scammer123")
xu_phat_user("noob_player", thoi_gian=30)
xu_phat_user("ayurii", ly_do="Spam")