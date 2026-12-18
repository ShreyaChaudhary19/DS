# USER-DEFINED MODULE: employee.py
# Employee class used by practical_02_oop.py.
# Encapsulation: phone and email are stored as private attributes.
# Abstraction: EmployeeOperations defines the operations to be implemented.

from abc import ABC, abstractmethod


class EmployeeOperations(ABC):
    """Abstract base class for employee operations."""

    @abstractmethod
    def display_details(self):
        pass

    @abstractmethod
    def update_phone(self, new_phone):
        pass

    @abstractmethod
    def update_email(self, new_email):
        pass


class Employee(EmployeeOperations):
    """Stores and manages the details of one employee."""

    def __init__(self, name, phone, email, emp_id):
        self.name = name
        self.__phone = phone
        self.__email = email
        self.emp_id = emp_id

    @property
    def phone(self):
        return self.__phone

    @property
    def email(self):
        return self.__email

    def display_details(self):
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Email:", self.email)
        print("Employee ID:", self.emp_id)

    def update_phone(self, new_phone):
        self.__phone = new_phone

    def update_email(self, new_email):
        self.__email = new_email
