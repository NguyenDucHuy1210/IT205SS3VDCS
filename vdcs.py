print("=== HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ TỰ ĐỘNG ===")
print("Vui lòng thực hiện nhập liệu tuần tự cho 3 nhân sự mới hôm nay.\n")

TOTAL_ONBOARDING = 3

for i in range(1, TOTAL_ONBOARDING + 1):
    print(f"--- LƯỢT NHẬP THÔNG TIN NHÂN SỰ THỨ {i}/{TOTAL_ONBOARDING} ---")

    employee_id = input("Nhập mã nhân viên (Ví dụ: NV001): ")
    employee_name = input("Nhập họ và tên nhân viên: ")
    department = input("Nhập phòng ban công tác (Ví dụ: IT, Kế toán...): ")

    employee_id = employee_id.strip()
    employee_name = employee_name.strip()
    department = department.strip()

    if not employee_id or not employee_name:
        print("\n[CẢNH BÁO ĐỎ]: Khởi tạo hồ sơ THẤT BẠI!")
        print("Lỗi: Mã nhân viên và Họ tên là bắt buộc, không được để trống hoặc nhập ký tự rác.")
        print("Hệ thống từ chối in Phiếu hồ sơ điện tử cho lượt này.\n")
        continue

    if not department:
        department = "Chưa phân phòng ban"

    print("\n" + "=" * 45)
    print("           PHIẾU HỒ SƠ ĐIỆN TỬ")
    print("=" * 45)
    print(f" Mã nhân viên : {employee_id}")
    print(f" Họ và tên    : {employee_name}")
    print(f" Phòng ban    : {department}")
    print(f" Trạng thái   : Hợp lệ -> Đã chuyển tiếp dữ liệu đến bộ phận IT")
    print("=" * 45 + "\n")

print("=" * 45)
print("THÔNG BÁO: Hệ thống đã hoàn thành 3 lượt nhập liệu.")
print("Chương trình tự động đóng. Xin cảm ơn!")
print("=" * 45)