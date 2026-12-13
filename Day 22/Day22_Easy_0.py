quy_clan = 10000
def nap_quy_clan(so_coin):
    global quy_clan
    quy_clan = quy_clan + so_coin
    print(f"💰 Đã nạp {so_coin} xu vào quỹ. Quỹ hiện tại trong hàm: {quy_clan}")
tien_nap = int(input("Nhập số xu đóng góp cho Clan: "))
nap_quy_clan(tien_nap)
print(f"🌍 Kiểm tra ngoài chương trình chính - Quỹ Clan tổng: {quy_clan}")
