"""Practical 2: OOP concepts and a user-defined module/package example.

This single-file demonstration covers class, object, encapsulation,
inheritance, polymorphism and abstraction. A package layout is described
in HADOOP_HDFS_NOTES.md.
"""
from abc import ABC, abstractmethod


class Person:
    """Base class representing a person."""

    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Encapsulated attribute

    def get_age(self):
        return self.__age

    def introduce(self):
        return f"My name is {self.name} and I am {self.__age} years old."


class Student(Person):  # Inheritance
    def __init__(self, name, age, roll_number, marks):
        super().__init__(name, age)
        self.roll_number = roll_number
        self.marks = marks

    def introduce(self):  # Method overriding / polymorphism
        return (
            f"Student: {self.name}, age: {self.get_age()}, "
            f"roll no.: {self.roll_number}"
        )

    def percentage(self):
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)


class Staff(Person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def introduce(self):
        return f"Staff: {self.name}, department: {self.department}"


class Report(ABC):  # Abstraction
    @abstractmethod
    def generate(self):
        """Return a report string."""


class StudentReport(Report):
    def __init__(self, student):
        self.student = student

    def generate(self):
        return (
            f"Report for {self.student.name}: "
            f"{self.student.percentage():.2f}% average"
        )


def display_introduction(person):
    """Polymorphism: accepts any object with an introduce method."""
    print(person.introduce())


def main():
    student = Student("Amit", 20, "DS01", [85, 92, 78])
    staff = Staff("Neha", 35, "Data Science")

    print("OOP DEMONSTRATION")
    display_introduction(student)
    display_introduction(staff)
    print("Student age using getter:", student.get_age())
    print(StudentReport(student).generate())

    # Built-in module example
    import math
    print("math.sqrt( Observation ):".replace("Observation", "81"), math.sqrt(81))


if __name__ == "__main__":
    main()
