print("--- KIOSK HF: CẬP NHẬT HỒ SƠ VÀ ĐÁNH GIÁ KPI ---")

while True:

    while True:
        enter_employee_id = input("Mã nhân viên: ")

        if enter_employee_id.strip() == "":
            print("LỖI! Mã nhân viên không được để trống!")
        else:
            break


    while True:
        full_name = input("Họ và tên: ")

        if full_name.strip() == "":
            print("LỖI! Tên nhân viên không được để trống!")
        else:
            break


    while True:

        try:
            salary = int(input("Mức lương nhân viên (Lương > 0): "))

            if salary <= 0:
                print("LỖI! Mức lương phải lớn hơn 0!")
            else:
                break

        except:
            print("LỖI! Vui lòng nhập số nguyên hợp lệ!")

  
    while True:

        try:
            performance_score = float(input("KPI của nhân viên (1.0 -> 5.0): "))

            if performance_score < 1 or performance_score > 5:
                print("LỖI! Điểm KPI phải từ 1.0 đến 5.0!")
            else:
                break

        except:
            print("LỖI! Vui lòng nhập số hợp lệ!")


    print("\n===================================")
    print("     HỒ SƠ NHÂN SỰ ĐIỆN TỬ")
    print("===================================")

    print("Mã nhân viên :", enter_employee_id)
    print("Họ và tên    :", full_name)
    print("Mức lương    :", salary)
    print("Điểm KPI     :", performance_score)


    print("\n===================================")
    print("           SYSTEM LOG")
    print("===================================")

    print("enter_employee_id =", enter_employee_id,"|", type(enter_employee_id))

    print("full_name         =", full_name,"|", type(full_name))

    print("salary            =", salary,"|", type(salary))

    print("performance_score =", performance_score,"|", type(performance_score))


    continue_program = input("\nTiếp tục nhập nhân viên khác? (y/n): ").lower()

    if continue_program == "n":
        print("Đóng hệ thống...")
        break

