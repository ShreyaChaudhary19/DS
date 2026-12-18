# Assignment-01: Python Built-in Data Types
# Objective: Use Python's built-in data types and techniques to tackle basic challenges.

# 1. Numeric

# create a variable with integer value.
a = 100
print("The type of variable having value", a, " is ", type(a))

# create a variable with float value.
b = 10.2345
print("The type of variable having value", b, " is ", type(b))

# create a variable with complex value.
c = 100 + 3j
print("The type of variable having value", c, " is ", type(c))


# 2. String

a = "string in a double quote"
b = 'string in a single quote'
print(a)
print(b)

# using ',' to concatenate the two or several strings
print(a, "concatenated with", b)

# using '+' to concatenate the two or several strings
print(a + " concatenated with " + b)


# 3. List

# list having only integers
a = [1, 2, 3, 4, 5, 6]
print(a)

# list having only strings
b = ["hello", "john", "reese"]
print(b)

# list having both integers and strings
c = ["hey", "you", 1, 2, 3, "go"]
print(c)

# indexes are 0 based. This prints a single element.
print(c[1])  # prints "you" in list c


# 4. Tuple

# tuple having only integer type of data
a = (1, 2, 3, 4)
print(a)  # prints the whole tuple

# tuple having multiple types of data
b = ("hello", 1, 2, 3, "go")
print(b)  # prints the whole tuple

# index of tuples are also 0 based
print(b[4])  # prints a single element, in this case "go"


# 5. Dictionary

# a sample dictionary variable
a = {1: "first name", 2: "last name", "age": 33}

# print value having key=1
print(a[1])

# print value having key=2
print(a[2])

# print value having key="age"
print(a["age"])


# 6. Set

set1 = set()
print("Initial blank Set: ")
print(set1)

set1 = set("DYPSST")
print("\nSet with the use of String: ")
print(set1)

set1 = set(["AI&DS", "DYPSST", "Pune"])
print("\nSet with the use of List: ")
print(set1)

set1 = set([1, 2, "AIDS", 4, "DYPSST", 6, "Pune"])
print("\nSet with the use of Mixed Values")
print(set1)


# 7. Console input form
# The assignment asks students to take input from the console,
# store information in different data types, and print the information.

print("\nENTER STUDENT INFORMATION")

name = input("Enter your name: ")                       # string
age = int(input("Enter your age: "))                    # integer
marks = float(input("Enter your marks: "))              # float

skills = input("Enter skills separated by commas: ").split(",")  # list
skills = [item.strip() for item in skills]

subjects = tuple(
    item.strip()
    for item in input("Enter subjects separated by commas: ").split(",")
)                                                       # tuple

student = {
    "name": name,
    "age": age,
    "marks": marks
}                                                       # dictionary

hobbies = set(
    item.strip()
    for item in input("Enter hobbies separated by commas: ").split(",")
)                                                       # set

print("\nSTUDENT INFORMATION")
print("Name:", name, type(name))
print("Age:", age, type(age))
print("Marks:", marks, type(marks))
print("Skills:", skills, type(skills))
print("Subjects:", subjects, type(subjects))
print("Student Dictionary:", student, type(student))
print("Hobbies:", hobbies, type(hobbies))
