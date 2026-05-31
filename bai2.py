employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee.update({'status':"official"})
print(f'Mã nhân viên: {employee.get("employee_id")} ')
print(f'Họ tên nhân viên: {employee.get("full_name")}')
print(f'Thông tin nhân viên sau xử lý {employee}')