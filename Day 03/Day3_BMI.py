can_nang = input("Nhập cân nặng của bạn: ")
chieu_cao = input("Nhập chiều cao của bạn: ")
bmi = int(can_nang)/(float(chieu_cao)*float(chieu_cao))
bmi_new = round(float(bmi), 2)
print(f"Chỉ số BMI hiện tại của bạn là: {bmi_new}")
print("Bắt đầu so sánh BMT")
if 0 < bmi_new < 18.5:
    print("Nhận xét: Bạn hơi gầy rồi, hãy nhớ ăn uống đầy đủ nhé!")
elif bmi_new >= 18.5:
    print("Nhận xét: Cơ thể bạn hoàn toàn bình thường, rất tốt")
else:
    print("Có phải bạn đang nhập giá trị bị lỗi không, hãy nhập lại nhé")