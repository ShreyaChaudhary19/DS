import matplotlib.pyplot as plt

# Assignment 8 PDF dataset (kept separately from the Colab dataset)
assignment_students = ["Amit", "Priya", "Rahul", "Sneha", "Karan"]
assignment_marks = [85, 92, 67, 78, 55]
assignment_age = [20, 21, 19, 22, 20]

assignment_departments = ["AI&DS", "CSE", "ECE"]
assignment_student_count = [35, 45, 25]

print("Assignment dataset created successfully")

# Line Plot - Assignment dataset
plt.plot(assignment_students, assignment_marks, marker="o")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Bar Chart - Assignment dataset
plt.bar(assignment_students, assignment_marks)
plt.title("Student Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Horizontal Bar Chart - Assignment dataset
plt.barh(assignment_students, assignment_marks)
plt.title("Student Marks - Horizontal Bar Chart")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()

# Histogram - Assignment dataset
plt.hist(assignment_marks, bins=5, edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# Pie Chart - Assignment dataset
plt.pie(
    assignment_student_count,
    labels=assignment_departments,
    autopct="%1.1f%%"
)
plt.title("Students by Department")
plt.show()

# Scatter Plot - Assignment dataset
plt.scatter(assignment_age, assignment_marks)
plt.title("Age vs Marks")
plt.xlabel("Age")
plt.ylabel("Marks")
plt.show()

# Box Plot - Assignment dataset
plt.boxplot(assignment_marks)
plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")
plt.show()

# Area Plot - Assignment dataset
x = range(len(assignment_students))
plt.plot(x, assignment_marks, marker="o")
plt.fill_between(x, assignment_marks, alpha=0.3)
plt.xticks(x, assignment_students)
plt.title("Student Marks - Area Plot")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()


# ---------------------------------------------------------
# USER'S GOOGLE COLAB CODE (KEPT AS PROVIDED)
# ---------------------------------------------------------

import matplotlib.pyplot as plt
students = ["Amit","Priya","Sneha","Karan"]
marks =[85,92,67,78]
age =[20,21,19,22]

departments =["AI&DS","CSE","ECE"]
student_count = [35,45,25]

print("Dataset created successfully")

#Line plot
plt.plot(students,marks,marker="o")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

#Bar Chart
plt.bar(students,marks)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

#Horizontal Bar Chart
plt.barh(students,marks)
plt.title("Student Marks -Horizontal Bar Chart")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()

#Histogram
plt.hist(marks,bins=5,edgecolor="red")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

#Pie Chart
plt.pie(student_count,labels=departments,autopct="%1.1f%%")
plt.title("Students by Department")
plt.show()

#Scatter Plot
plt.scatter(age,marks,color="red")
plt.title("Age vs Marks")
plt.xlabel("Age")
plt.ylabel("Marks")
plt.show()

#Box Plot
plt.boxplot(marks)
plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")
plt.show()

#Area Plot
x = range(len(students))
plt.plot(x,marks,marker="o")
plt.fill_between(x,marks,color="red",alpha=0.3)
plt.xticks(x,students)
plt.title("Student Marks - Area Plot")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()


#Customizing a Plot
plt.plot(students,marks,marker="o",color="green",linestyle="--",label="Marks")
plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid(True)
plt.legend()
plt.show()

#Saving a plot
plt.plot(students,marks,marker="o")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.savefig("student_marks.png")
plt.show()

#Q1.)Line Plot: Monthly Sales for 12 Months
months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]
sales = [
    12000, 15000, 14000, 18000, 21000, 19000,
    23000, 25000, 22000, 28000, 30000, 32000
]
plt.plot(months, sales, marker='o')
plt.title("Monthly Sales for 12 Months")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

#Q2.)Bar Chart: Number of Students in Different Departments
departments = ["AI&DS", "CSE", "IT", "ENTC", "Mechanical"]
students = [60, 75, 55, 50, 40]
plt.bar(departments, students)
plt.title("Number of Students in Different Departments")
plt.xlabel("Department")
plt.ylabel("Number of Students")
plt.show()

#Q3.)Histogram: Marks of 30 Students
marks = [
    45, 67, 78, 82, 56, 91, 73, 68, 88, 76,
    59, 84, 95, 62, 71, 79, 65, 53, 87, 92,
    48, 69, 74, 81, 58, 63, 77, 89, 94, 70
]
plt.hist(marks, bins=5, edgecolor='black')
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()

#Q4.)departments = ["AI&DS", "CSE", "IT", "ENTC", "Mechanical"]
students = [60, 75, 55, 50, 40]
plt.pie(
    students,
    labels=departments,
    autopct='%1.1f%%',
    startangle=90
)
plt.title("Percentage Distribution of Students by Department")
plt.show()

#Q5.)Scatter Plot: Study Hours vs Examination Marks
study_hours = [
    1, 2, 2, 3, 3, 4, 4, 5, 5, 6,
    6, 7, 7, 8, 8, 9, 9, 10, 10, 11
]
exam_marks = [
    42, 48, 51, 55, 58, 62, 65, 68, 70, 73,
    75, 78, 80, 83, 85, 87, 89, 92, 94, 96
]
plt.scatter(study_hours, exam_marks)
plt.title("Relationship Between Study Hours and Examination Marks")
plt.xlabel("Study Hours")
plt.ylabel("Examination Marks")
plt.show()

#Q6.)Box Plot: Identify Outliers in Student Marks
marks = [
    45, 52, 58, 61, 64, 66, 68, 70, 71, 72,
    73, 74, 75, 76, 77, 78, 79, 80, 81, 82,
    83, 84, 85, 86, 87, 88, 90, 92, 95, 98,
    15, 110
]
plt.boxplot(marks)
plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")
plt.show()

#Q7.)Area Plot: Monthly Revenue Over One Year
months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]
revenue = [
    20000, 22000, 25000, 24000, 28000, 30000,
    32000, 31000, 35000, 38000, 40000, 45000
]
plt.fill_between(months, revenue, alpha=0.5)
plt.plot(months, revenue)
plt.title("Monthly Revenue Over One Year")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()

#Q8.)Customize Two Plots
months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]
sales = [
    12000, 15000, 14000, 18000, 21000, 19000,
    23000, 25000, 22000, 28000, 30000, 32000
]
revenue = [
    20000, 22000, 25000, 24000, 28000, 30000,
    32000, 31000, 35000, 38000, 40000, 45000
]
plt.plot(months,sales,marker='o',label="Sales")
plt.plot(months,revenue,marker='s',label="Revenue")
plt.title("Monthly Sales and Revenue")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.grid(True)
plt.legend()
plt.show()
