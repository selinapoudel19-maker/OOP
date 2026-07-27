"""
Student Grading System

This program allows users to:
1. Add student records.
2. Display all students.
3. Search for a student by ID.
4. Delete a student.
5. Store student records in a JSON file.

Concepts Used:
- Abstract Classes
- Inheritance
- Encapsulation
- File Handling (JSON)
- Exception Handling
- Object-Oriented Programming (OOP)
"""

from abc import ABC, abstractmethod
import json
import os


# ==========================================================
# Abstract Base Class
# ==========================================================
class Person(ABC):
    """
    Abstract base class representing a person.

    Every subclass must implement the display() method.
    """

    @abstractmethod
    def display(self):
        """Display the details of the person."""
        pass


# ==========================================================
# Student Class
# ==========================================================
class Student(Person):
    """
    Represents a student with personal details and marks.

    Attributes:
        __student_id (str): Unique student ID.
        __name (str): Student's name.
        __subjects (dict): Dictionary containing subject names and marks.
    """

    def __init__(self, student_id, name, subjects):
        """
        Initialize a Student object.

        Args:
            student_id (str): Student ID.
            name (str): Student name.
            subjects (dict): Subject names with marks.
        """
        self.__student_id = student_id
        self.__name = name
        self.__subjects = subjects

    # ---------------- Getter Methods ----------------

    def get_id(self):
        """
        Returns:
            str: Student ID.
        """
        return self.__student_id

    def get_name(self):
        """
        Returns:
            str: Student name.
        """
        return self.__name

    def get_subjects(self):
        """
        Returns:
            dict: Dictionary of subjects and marks.
        """
        return self.__subjects

    # ---------------- Calculation Methods ----------------

    def total(self):
        """
        Calculate the total marks.

        Returns:
            float: Sum of all subject marks.
        """
        return sum(self.__subjects.values())

    def percentage(self):
        """
        Calculate the average percentage.

        Returns:
            float: Average marks.
        """
        return self.total() / len(self.__subjects)

    def grade(self):
        """
        Determine the grade based on percentage.

        Returns:
            str: Grade obtained.
        """
        per = self.percentage()

        if per >= 90:
            return "A+"
        elif per >= 80:
            return "A"
        elif per >= 70:
            return "B"
        elif per >= 60:
            return "C"
        elif per >= 50:
            return "D"
        else:
            return "F"

    def gpa(self):
        """
        Calculate GPA based on percentage.

        Returns:
            float: GPA value.
        """
        per = self.percentage()

        if per >= 90:
            return 4.0
        elif per >= 80:
            return 3.7
        elif per >= 70:
            return 3.3
        elif per >= 60:
            return 3.0
        elif per >= 50:
            return 2.5
        else:
            return 0.0

    def display(self):
        """
        Display complete student information.
        """
        print("\n---------------------------")
        print("ID:", self.__student_id)
        print("Name:", self.__name)

        for sub, mark in self.__subjects.items():
            print(f"{sub}: {mark}")

        print("Total:", self.total())
        print("Percentage:", round(self.percentage(), 2))
        print("Grade:", self.grade())
        print("GPA:", self.gpa())


# ==========================================================
# Student Management Class
# ==========================================================
class StudentManagement:
    """
    Handles all student management operations.

    Features:
    - Add Student
    - Display Students
    - Search Student
    - Delete Student
    - Save and Load Student Data
    """

    FILE = "students.json"

    def __init__(self):
        """
        Initialize the student management system and
        automatically load saved student records.
        """
        self.students = []
        self.load()

    def add_student(self):
        """
        Add a new student by taking user input.
        """
        sid = input("Student ID: ")
        name = input("Student Name: ")

        subjects = {}

        # Input marks for each subject
        for sub in ["Python", "Database", "Networking"]:
            while True:
                try:
                    mark = float(input(f"{sub} Marks: "))

                    if 0 <= mark <= 100:
                        subjects[sub] = mark
                        break
                    else:
                        print("Marks must be between 0 and 100.")

                except ValueError:
                    print("Invalid Input! Please enter a numeric value.")

        # Store student object
        self.students.append(Student(sid, name, subjects))

        # Save data into JSON file
        self.save()

        print("Student Added Successfully.")

    def show_students(self):
        """
        Display all student records.
        """
        if not self.students:
            print("No student found.")
            return

        for student in self.students:
            student.display()

    def search_student(self):
        """
        Search a student by student ID.
        """
        sid = input("Enter Student ID: ")

        for student in self.students:
            if student.get_id() == sid:
                student.display()
                return

        print("Student Not Found.")

    def delete_student(self):
        """
        Delete a student using the student ID.
        """
        sid = input("Student ID: ")

        for student in self.students:
            if student.get_id() == sid:
                self.students.remove(student)
                self.save()
                print("Deleted Successfully.")
                return

        print("Student Not Found.")

    def save(self):
        """
        Save all student records into a JSON file.
        """
        data = []

        for student in self.students:
            data.append({
                "id": student.get_id(),
                "name": student.get_name(),
                "subjects": student.get_subjects()
            })

        with open(self.FILE, "w") as file:
            json.dump(data, file, indent=4)

    def load(self):
        """
        Load student records from the JSON file.
        """
        if not os.path.exists(self.FILE):
            return

        with open(self.FILE, "r") as file:
            data = json.load(file)

        for item in data:
            self.students.append(
                Student(
                    item["id"],
                    item["name"],
                    item["subjects"]
                )
            )


# ==========================================================
# Main Program
# ==========================================================

# Create the Student Management System object
system = StudentManagement()

# Main menu loop
while True:

    print("\n========== Student Grading System ==========")
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        system.add_student()

    elif choice == "2":
        system.show_students()

    elif choice == "3":
        system.search_student()

    elif choice == "4":
        system.delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please try again.")