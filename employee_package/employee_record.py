# User-defined module: employee_record.py
# This module defines an EmployeeRecord class.

class EmployeeRecord:

    def __init__(self, name, phone, email, EmpId):
        self.name = name
        self.phone = phone
        self.email = email
        self.EmpId = EmpId

    def display_details(self):
        print("Employee Name:", self.name)
        print("Phone:", self.phone)
        print("Email:", self.email)
        print("Employee ID:", self.EmpId)

    def update_details(self, phone=None, email=None):
        if phone is not None:
            self.phone = phone
        if email is not None:
            self.email = email
