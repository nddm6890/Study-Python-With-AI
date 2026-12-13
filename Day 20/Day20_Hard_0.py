def tinh_rank_clan(wins, losses):
    tong_tran = wins + losses
    if tong_tran == 0:
        final = "Chưa Xếp Hạng 🌟"
    elif tong_tran > 0:
        ty_le = (wins / tong_tran) * 100
        if ty_le >= 70:
            final = "Huyền Thoại 👑"
        elif 50 <= ty_le < 70:
            final = "Chiến Binh ⚔️"
        elif ty_le < 50:
            final = "Tập Sự 🪵"
    else:
        final = "Lỗi thuật toán!"
    return final
w = int(input("Nhập số trận thắng: "))
l = int(input("Nhập số trận thua: "))
danh_hieu = tinh_rank_clan(w, l)
print(f"🏅 Danh hiệu Clan của bạn: {danh_hieu}")