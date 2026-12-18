# USER-DEFINED PACKAGE: employee_package
# This file makes Employee available when the package is imported.

from .employee import Employee, EmployeeOperations

__all__ = ["Employee", "EmployeeOperations"]
