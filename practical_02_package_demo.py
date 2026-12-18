# DEMONSTRATION OF A USER-DEFINED MODULE AND PACKAGE
# Run this file from the repository root:
# python practical_02_package_demo.py

from employee_package import Employee

emp1 = Employee(
    "Shreya",
    "9876543210",
    "shreya@gmail.com",
    "EMP101"
)

print("Employee Details:")
emp1.display_details()

emp1.update_phone("9123456780")
emp1.update_email("shreya123@gmail.com")

print("\nAfter Updating:")
emp1.display_details()
