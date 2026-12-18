# ASSIGNMENT-02: OBJECT ORIENTED PROGRAMMING IN PYTHON
# Topics: Class, Object, Constructor, Methods and Inheritance

# ---------------------------------------------------------
# PROGRAM CODE 1: Class and Objects using Parrot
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
# PROGRAM CODE 2: Class, Constructor and Object using Dog
# ---------------------------------------------------------

class Dog:

    # class attribute
    attr1 = "mammal"

    # instance attribute
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("My name is {}".format(self.name))


# Driver code
# Object instantiation
Rodger = Dog("Rodger")
Tommy = Dog("Tommy")

# Accessing class methods
print("\nPROGRAM 2: DOG CLASS")
Rodger.speak()
Tommy.speak()


# ---------------------------------------------------------
# PROBLEM FOR STUDENTS: Create an Employee class
# Main attributes: name, phone, email and EmpId
# Methods: print employee details and update attributes
# ---------------------------------------------------------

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


print("\nPROGRAM 3: EMPLOYEE CLASS")
employee1 = EmployeeRecord(
    "Rahul",
    "9876543210",
    "rahul@example.com",
    101
)

print("Employee details:")
employee1.display_details()

employee1.update_details(
    phone="9123456780",
    email="rahul.new@example.com"
)

print("\nUpdated employee details:")
employee1.display_details()


# ---------------------------------------------------------
# PROGRAM: INHERITANCE IN PYTHON
# Parent class: Person
# Child class: Employee
# ---------------------------------------------------------

# parent class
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


# child class
class Employee(Person):

    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post

        # invoking the __init__ of the parent class
        Person.__init__(self, name, idnumber)

    def details(self):
        print("My name is {}".format(self.name))
        print("IdNumber: {}".format(self.idnumber))
        print("Post: {}".format(self.post))


# creation of an object variable or an instance
a = Employee("Rahul", 886012, 200000, "Intern")

# calling a function of the class Person using its instance
print("\nPROGRAM 4: INHERITANCE")
a.display()
a.details()
