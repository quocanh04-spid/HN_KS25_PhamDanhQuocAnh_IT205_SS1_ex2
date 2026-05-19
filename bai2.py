print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TON --- ")
name_patient = input("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print (" -- KIẾM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng đã nhập : " , weight)

# Trưởng nhóm IT viết thêm dòng này dể kiểm tra dữ liệu của cân nặng
print ("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight))

# Hàm input() luôn trả về kiểu chuỗi (str), bất kể bạn nhập số hay chữ.

# Vì vậy biến weight nhận giá trị "70" chứ không phải số 70.

# Muốn dùng dạng số để tính toán, bạn phải ép kiểu: int() hoặc float().