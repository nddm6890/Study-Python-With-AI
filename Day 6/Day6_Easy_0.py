diem_so = [150, 420, 80, 950, 310, 600]
config = ("VN_Server_1", 100)

# 1. Hiển thị thông tin Server trực tiếp từ Tuple
print(f"==================== THÔNG TIN SERVER ====================\nTên máy chủ: {config[0]} | Giới hạn: {config[1]} người chơi.\n")

# 2. Xử lý Bảng xếp hạng
diem_so.sort()
diem_so.reverse()
top_3 = diem_so[:3] # Cắt lấy 3 phần tử đầu tiên

print("---------------- BẢNG XẾP HẠNG TOP 3 ĐIỂM SỐ ----------------")
# Dùng enumerate để vừa lấy vị trí (0, 1, 2) vừa lấy số điểm
for i, diem in enumerate(top_3):
    print(f"- Top {i+1}: {diem} điểm")
print("-------------------------------------------------------------\n")

# 3. Xử lý Nhật ký trận đấu
lich_su_tran = []
for a in range(3):
    player = input(f"Nhập người thắng trận {a+1}: ")
    # Lưu thông tin dạng Tuple nhỏ (Tên, Trận số mấy) vào trong List
    lich_su_tran.append((player, a+1)) 

lich_su_tran.reverse()

print("---------------- NHẬT KÝ TRẬN ĐẤU (MỚI NHẤT LÊN ĐẦU) ----------------")
# Duyệt trực tiếp qua List, bóc tách gói Tuple dữ liệu ra luôn
for player, tran_so in lich_su_tran:
    print(f"- {player} (Vừa thắng trận {tran_so})")

# ĐỀ BÀI: HỆ THỐNG QUẢN LÝ ĐIỂM SỐ SERVER (Game Server Stats & Logs)
# Bạn đang xây dựng một module cho game server để quản lý điểm số của người chơi và ghi lại lịch sử các trận đấu diễn ra.
#⚙️ Yêu cầu hệ thống:
# Khởi tạo dữ liệu:
# Tạo một List chứa điểm số hiện tại của các người chơi: diem_so = [150, 420, 80, 950, 310, 600]
# Tạo một Tuple cố định chứa thông tin cấu hình Server (không được phép sửa): gồm Tên Server và Max Player (Ví dụ: ("VN_Server_1", 100))
# Xử lý Bảng xếp hạng (Leaderboard):
# Dùng hàm .sort() để sắp xếp lại danh sách điểm số này. Vì bảng xếp hạng cần từ Cao xuống Thấp, nên sau khi sort xong, bạn hãy kết hợp dùng thêm hàm .reverse().
# Dùng kỹ thuật Slicing [:] để cắt và lấy ra Top 3 mức điểm cao nhất trong server để in ra màn hình.
# Xử lý Nhật ký trận đấu (Logs):
# Tạo một List trống tên là lich_su_tran để lưu vết.
# Cho phép Admin nhập vào liên tiếp tên của 3 người vừa thắng 3 trận gần nhất (dùng vòng lặp chạy 3 lần để input và .append() vào list lịch sử).
# Vì Admin muốn xem trận đấu mới diễn ra nhất lên đầu tiên, hãy dùng hàm .reverse() trên list lịch sử này rồi in ra.
# Kiểm tra tính bảo mật:
# Hãy thử in ra thông tin cấu hình Server từ Tuple ban đầu để Admin kiểm tra.