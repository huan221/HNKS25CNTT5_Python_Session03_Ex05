print("=== KIOSK HR: CẬP NHẬT HỒ SƠ & KPI ===")

while True:
    print("\n[Nhập thông tin nhân viên]")

    employee_id = input("Enter Employee ID (e.g., DEV01): ").strip()
    while employee_id == "":
        print("[!] LỖI: Mã nhân viên không được để trống!")
        employee_id = input("Nhập lại: ").strip()

    full_name = input("Enter Full Name: ").strip()
    while full_name == "":
        print("[!] LỖI: Họ tên không được để trống!")
        full_name = input("Nhập lại: ").strip()

    current_salary = float(input("Enter Salary (> 0): "))
    while current_salary <= 0:
        print("[!] LỖI: Lương phải > 0!")
        current_salary = float(input("Nhập lại: "))

    performance_score = float(input("Enter KPI (1.0 - 5.0): "))
    while performance_score < 1.0 or performance_score > 5.0:
        print("[!] LỖI: KPI phải từ 1.0 đến 5.0!")
        performance_score = float(input("Nhập lại: "))

    experience_years = int(input("Enter Years of Experience (>=0): "))
    while experience_years < 0:
        print("[!] LỖI: Kinh nghiệm không được âm!")
        experience_years = int(input("Nhập lại: "))

    print("\n===== E-PROFILE =====")
    print("ID:", employee_id)
    print("Name:", full_name)
    print("Salary:", current_salary, "VND")
    print("KPI:", performance_score, "/ 5.0")
    print("Experience:", experience_years, "years")
    print("=====================")

    print("\n--- SYSTEM LOG ---")
    print("employee_id:", type(employee_id))
    print("full_name:", type(full_name))
    print("current_salary:", type(current_salary))
    print("performance_score:", type(performance_score))
    print("experience_years:", type(experience_years))

    choice = input("\nNhập nhân viên khác? (y/n): ").lower()
    if choice == "n":
        print("Đang tắt Kiosk... Tạm biệt!")
        break