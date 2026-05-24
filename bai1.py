branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu chi nhánh {branch}, tháng {month}: ")
        )


        print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đồng")


'''
Lỗi: lòng lặp ngoài lại duyệt tháng trước sau đó mới đến chi nhánh 
mà ta đang gần gom nhóm dữ liệu doanh thu 
    --> theo nghiệp vụ vòng lặp ngoài nên duyệt theo chi nhánh trước 
'''
