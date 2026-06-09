list_staff = [
    {
        'id' : 'NV001',
        'name' : 'Nguyen Van A',
        'salary' : 400000,
        'workday' : 25,
        'allowance' : 1500000,
        'total_income' : 11500000,
        'classify' : 'Khá'
    },
    {
        'id' : 'NV002',
        'name' : 'Nguyen Van B',
        'salary' : 500000,
        'workday' : 30,
        'allowance' : 2000000,
        'total_income' : 12500000,
        'classify' : 'Khá'
    }
]

def display_staff(staff_show):
    if len(list_staff) == 0:
        print("Danh sách rỗng !!")
        return

    print("-"* 90)
    print(f"| {'ID':<5} | {'Tên Nhân Viên':<10} | {'Lương':<10} | {'Ngày Công':<10} | {'Trợ Cấp':<10} | {'Tổng Thu Nhập':<10} | {'Phân Loại':<10}")
    print("-"* 90)
    for staff in staff_show:
        print(f"| {staff['id']:<5} | {staff['name']:<10}  | {staff['salary']:<10} | {staff['workday']:<10} | {staff['allowance']:<10} | {staff['total_income']:<13} | {staff['classify']:<10}")
    print("-"* 90)

def delete_staff(staff_del):
    find_id = input("Nhập mã nhân viên cần xóa: ").strip().upper()

    flag = False

    for staff in staff_del:
        if staff['id'] == find_id:
            staff_del.remove(staff)
            print("Xóa thành công nhân viên ra khỏi danh sách !!")
            flag = True
            break
    if not flag:
        print(f"Không tìm thấy ID nhân viên trong danh sách !")

def add_staff(staff_add):
    while True: 
        new_id = input("Nhập mã nhân viên mới: ").strip().upper()

        if new_id == "":
            print("Không được nhập rỗng !!")
            continue
        else:
            break
    while True:
        new_name = input("Nhập tên nhân viên mới: ").strip().title()
        if new_name == "":
            print("Không được nhập rỗng !!")
            continue
        else: 
            break

    while True:
        new_salary = int(input("Nhập lương: "))
        if new_salary < 0:
            print("Lương không được nhỏ hơn 0")
            continue
        else:
            break
    while True:
        new_work_days = int(input("Nhập số ngày công: "))
        if new_work_days < 0:
            print("Ngày công không được nhỏ hơn 0")
            continue
        else:
            break
    while True:
        new_allowance = int(input("Nhập phụ cấp: "))
        if new_allowance < 0:
            print("Ngày phụ cấp không được nhỏ hơn 0")
            continue
        else:
            break

    total_salary = (new_salary * new_work_days) + new_allowance

    if total_salary < 9000000:
        print("Thấp")
    elif total_salary < 15000000:
        print("Trung bình")
    elif total_salary < 30000000:
        print("Khá")
    else:
        print("Cao")

    new_staff = [
        {
            'id' : new_id,
            'name' : new_name,
            'salary' : new_salary,
            'workday' : new_work_days,
            'allowance' : new_allowance,
            'total_income' : total_salary,
            'classify' : total_salary
        }
    ]

    staff_add.append(new_staff)
    print("Đã thêm nhân viên mới thành công !!")

def search_id(staff_search):
    find_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()

    flag = False

    for staff in staff_search:
        if staff['id'] == find_id:
            print("-"* 90)
            print(f"| {'ID':<5} | {'Tên Nhân Viên':<10} | {'Lương':<10} | {'Ngày Công':<10} | {'Trợ Cấp':<10} | {'Tổng Thu Nhập':<10} | {'Phân Loại':<10}")
            print("-"* 90)
            print(f"| {staff['id']:<5} | {staff['name']:<10}  | {staff['salary']:<10} | {staff['workday']:<10} | {staff['allowance']:<10} | {staff['total_income']:<13} | {staff['classify']:<10}")
            print("-"* 90)
            flag = True
            break
    if not flag:
        print(f"Không tìm thấy ID nhân viên trong danh sách !")
def main():
    while True:
        print()
        print("----- QUAN LY NHAN VIEN -----")
        print("1. Hiển thị danh sách nhân viên")
        print("2. Tiếp nhận nhân viên mới")
        print("3. Cập nhật thông tin và ngày công")
        print("4. Xóa nhân viên")
        print("5. Tìm kiếm nhân viên")
        print("6. Thống kê quỹ lương và nhân sự")
        print("7. Phân loại thu nhập tự động")
        print("8. Thoát chương trình")
        
        choice = input("Nhập lưa chọn: ")

        if choice == "1":
            display_staff(list_staff)
        elif choice == "2":
            add_staff(list_staff)
        elif choice == "3":
            break
        elif choice == "4":
            delete_staff(list_staff)
        elif choice == "5":
            search_id(list_staff)
        elif choice == "6":
            break
        elif choice == "7":
            break
        elif choice == "8":
            print("Thoát chương trình !!")
            break
        else:
            print("Nhập lại lựa chọn của bạn !")

main()


