# PRACTICAL 1: PYTHON BUILT-IN DATA TYPES

# Taking input from user
print("ENTER STUDENT DETAILS")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = float(input("Enter your marks: "))
complex_num = complex(input("Enter a complex number (e.g. 2+3j): "))

# String
print("\nSTRING")
college = "DYPSST"
print("Name:", name)
print("College:", college)
print("Type:", type(name))

# Numeric data types
print("\nNUMERIC DATA TYPES")
print("Age:", age, type(age))
print("Marks:", marks, type(marks))
print("Complex Number:", complex_num, type(complex_num))

# List
print("\nLIST")
skills = input("Enter your skills separated by commas: ").split(",")
skills = [skill.strip() for skill in skills]
print("Skills:", skills)
print("Type:", type(skills))

# Tuple
print("\nTUPLE")
subjects = tuple(input("Enter subjects separated by commas: ").split(","))
print("Subjects:", subjects)
print("Type:", type(subjects))

# Dictionary
print("\nDICTIONARY")
student = {
    "Name": name,
    "Age": age,
    "Marks": marks
}
print("Student Details:", student)
print("Type:", type(student))

# Set
print("\nSET")
hobbies = set(input("Enter hobbies separated by commas: ").split(","))
print("Hobbies:", hobbies)
print("Type:", type(hobbies))

# Frozenset
print("\nFROZENSET")
fixed_hobbies = frozenset(hobbies)
print("Frozen Set:", fixed_hobbies)
print("Type:", type(fixed_hobbies))

# Range
print("\nRANGE")
numbers = range(1, 6)
print("Range:", list(numbers))
print("Type:", type(numbers))

# Boolean
print("\nBOOLEAN")
attendance = input("Is the student present? (yes/no): ").lower()
is_present = attendance == "yes"
print("Attendance:", is_present)
print("Type:", type(is_present))

# Binary data types
print("\nBINARY DATA TYPES")

a = bytes("Python", "utf-8")
b = bytearray("Python", "utf-8")
c = memoryview(a)

print("Bytes:", a, type(a))
print("Bytearray:", b, type(b))
print("Memoryview:", c, type(c))

# None Type
print("\nNONE TYPE")
value = None
print("Value:", value)
print("Type:", type(value))
