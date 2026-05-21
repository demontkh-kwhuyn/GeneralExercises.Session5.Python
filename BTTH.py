employee_count = int (input("Nhập số lượng nhân viên: "))
for i in range(1, employee_count +1):
    print()

    full_name = input("Nhập tên nhân viên: ")
    days = int(input("Nhập số ngày làm: "))



    if days < 0 or days > 22:
        print("Dữ liệu k hợp lệ!")
        continue
    if days == 0:
        print("Nhân viên nghỉ cả tháng!")
    else:
        print(f"full_name: ", end="")
        for star in range(days):
            print("*",end="")
        print()

        if days >= 18:
            print("Làm việc chăm chỉ")
        elif days < 10:
            print("Làm việc ít")
        else:
            print("Làm việc bình thường!")