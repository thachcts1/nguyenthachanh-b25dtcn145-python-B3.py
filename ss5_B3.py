# Input: Cần nhập số lớp học, số hàng, số ghế 1 hàng
# Output: Cần trả ra * là đại diện cho từng cái ghế theo từng lớp
# Luồng: trong quá trình nhập nếu phần đầu vào bị lỗi, có bất kì 
# đầu vào thông tin chưa hợp lý sẽ báo [LỖI] và bỏ qua lớp đó luôn
#
# Input         | Kiểu dữ liệu | Thứ tự
# Số lớp        | int          | Kiểm tra đầu tiên, nếu lỗi ko xử lý cho lớp đó
# Số hàng       | int          | Kiểm tra thứ 2, nếu lỗi ko xử lý cho lớp đó
# Số ghế 1 hàng | int          | Kiểm tra thứ 3, nếu lỗi ko xử lý cho lớp đó

number_class = int(input("Số lớp học: "))
i = 0
if number_class <= 0:
    print("Số lượng lớp học không hợp lệ")
    exit()
else:
    while i < number_class:
        i += 1
        print(f"Nhập thông tin lớp: {i}")
        row = int(input("Nhập số hàng: "))
        chair = int(input("Nhập số ghế 1 hàng: "))
        
        if row <= 0:
            print("Lỗi: Số hàng không hợp lệ. Không xử lý lớp này")
            continue
        elif chair <= 0:
            print("Lỗi: Số ghế không hợp lệ")
            continue
        elif chair > 10 or row > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            continue
        else:
            for u in range(row):
                for j in range(chair):
                    print("*", end = "")
                print()



        

