# ASSIGNMENT-02: OBJECT ORIENTED PROGRAMMING IN PYTHON
# Topics: Class, Object, Constructor, Methods, Inheritance and Polymorphism
# The Employee class is imported from the user-defined employee_package.

from employee_package import Employee as EmployeeRecord


# ---------------------------------------------------------
# PROGRAM CODE 1: CLASS AND OBJECTS USING PARROT
# ---------------------------------------------------------

class Parrot:
    # class attributes
    name = ""
    age = 0


# create parrot1 object
parrot1 = Parrot()
parrot1.name = "Blu"
parrot1.age = 10

# create another object parrot2
parrot2 = Parrot()
parrot2.name = "Woo"
parrot2.age = 15

# access attributes
print("PROGRAM 1: PARROT CLASS")
print(f"{parrot1.name} is {parrot1.age} years old")
print(f"{parrot2.name} is {parrot2.age} years old")


# ---------------------------------------------------------
# PROGRAM CODE 2: CLASS, CONSTRUCTOR AND OBJECT USING DOG
# ---------------------------------------------------------

class Dog:
    # class attribute
    attr1 = "mammal"

    # instance attribute / constructor
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("My name is {}".format(self.name))


# Driver code: object instantiation
Rodger = Dog("Rodger")
Tommy = Dog("Tommy")

# Accessing class methods
print("\nPROGRAM 2: DOG CLASS")
print("Rodger is a", Rodger.attr1)
Rodger.speak()
Tommy.speak()


# ---------------------------------------------------------
# PROBLEM FOR STUDENTS: EMPLOYEE CLASS
# Attributes: name, phone, email and EmpId
# Methods: display employee details and update attributes
#
# EmployeeRecord is imported from employee_package.
# Its private contact fields demonstrate encapsulation.
# ---------------------------------------------------------

print("\nPROGRAM 3: EMPLOYEE CLASS")

emp1 = EmployeeRecord(
    "Shreya",
    "9876543210",
    "shreya@gmail.com",
    "EMP101"
)

print("Employee Details:")
emp1.display_details()

# Updating attributes using methods
emp1.update_phone("9123456780")
emp1.update_email("shreya123@gmail.com")

print("\nAfter Updating:")
emp1.display_details()


# ---------------------------------------------------------
# EXAMPLE: INHERITANCE IN PYTHON
# Parent class: Person
# Child class: Employee
# ---------------------------------------------------------

class Person(object):
    # __init__ is known as the constructor
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

    def display(self):
        print(self.name)
        print(self.idnumber)

    def details(self):
        print("My name is {}".format(self.name))
        print("IdNumber: {}".format(self.idnumber))


# Child class
class Employee(Person):
    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post

        # invoking the constructor of the parent class
        super().__init__(name, idnumber)

    # Method overriding: Employee provides its own details method
    def details(self):
        print("My name is {}".format(self.name))
        print("IdNumber: {}".format(self.idnumber))
        print("Post: {}".format(self.post))


# Creating an object variable or an instance
a = Employee("Rahul", 886012, 200000, "Intern")

# Calling a function of the parent class using its instance
print("\nPROGRAM 4: INHERITANCE")
a.display()
a.details()


# ---------------------------------------------------------
# POLYMORPHISM: SAME METHOD NAME, DIFFERENT CLASS BEHAVIOUR
# Person.details() and Employee.details() behave differently.
# ---------------------------------------------------------

print("\nPROGRAM 5: POLYMORPHISM")

person1 = Person("Amit", 101)
employee1 = Employee("Rahul", 886012, 200000, "Intern")

for person in (person1, employee1):
    person.details()
