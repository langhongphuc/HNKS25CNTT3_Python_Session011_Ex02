# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee[0]

# Lấy họ tên nhân viên
full_name = employee["name"]

# Cập nhật trạng thái nhân viên
employee["employee_status"] = "official"

# Thêm lương cơ bản
employee.append("base_salary", 15000000)

# Xóa phòng ban
del employee["team"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)

# (1) Phân tích lỗi
# Hãy trả lời các câu hỏi sau:

# Dictionary employee gồm những key nào?
#     employee_id, full_name, department, status

# Vì sao dòng sau gây lỗi?
# employee_id = employee[0]
#     Vì dictionary truy cập value bằng key, không phải bằng index

# Dictionary có truy cập phần tử bằng index giống list không?
#     không

# Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
#     employee_id = employee['employee_id']

# Vì sao dòng sau gây lỗi?
# full_name = employee["name"]
#     Vì trong dữ liệu mẫu không có key nào là name

# Key đúng để lấy họ tên nhân viên là gì?
#     full_name

# Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
# employee["employee_status"] = "official"
#     Vì không có key nào là employee_status

# Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
#     status

# Vì sao dòng sau gây lỗi?
# employee.append("base_salary", 15000000)
#     Vì dictionary không có phương thức append()

# Dictionary có phương thức append() không?
#     không

# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
#     employee['base_salary'] = 15000000

# Vì sao dòng sau gây lỗi?
# del employee["team"]
#     Vì không có key nào là team

# Muốn xóa thông tin phòng ban, cần dùng key nào?
#     Muốn xóa thông tin phòng ban, cần dùng key department

# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
# Đảm bảo hệ thống chuẩn hóa chính xác theo yêu cầu

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee['employee_id']

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee['base_salary'] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)