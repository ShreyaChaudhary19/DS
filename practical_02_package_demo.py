# PRACTICAL 2: USING A USER-DEFINED MODULE AND PACKAGE
# Folder employee_package is the user-defined package.
# employee_record.py is the user-defined module.

from employee_package import EmployeeRecord

employee = EmployeeRecord(
    "Rahul",
    "9876543210",
    "rahul@example.com",
    101
)

print("Employee details:")
employee.display_details()

print("\nAfter updating details:")
employee.update_details(
    phone="9123456780",
    email="rahul.new@example.com"
)
employee.display_details()
