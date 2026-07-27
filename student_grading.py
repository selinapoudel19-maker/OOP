"""
Student Grading System

Description:
    This program manages student academic records using Object-Oriented
    Programming concepts in Python.

Features:
    1. Add new student records.
    2. Display all student information.
    3. Search students using Student ID.
    4. Delete student records.
    5. Store and retrieve student data using JSON file handling.

Concepts Implemented:
    - Abstract Base Class
    - Inheritance
    - Encapsulation
    - Object-Oriented Programming (OOP)
    - File Handling using JSON
    - Exception Handling
    - Data Validation
"""


# Importing required libraries

from abc import ABC, abstractmethod
import json
import os



# ==========================================================
# Abstract Base Class
# ==========================================================

class Person(ABC):
    """
    Abstract class representing a person.

    This class works as a base class for other classes.
    It contains an abstract method that must be implemented
    by child classes.
    """


    @abstractmethod
    def display(self):
        """
        Abstract method for displaying information.

        Child classes must provide their own implementation
        of this method.
        """
        pass




# ==========================================================
# Student Class
# ==========================================================

class Student(Person):
    """
    Represents a student and stores academic information.

    Inherits:
        Person class

    Attributes:
        student_id (int):
            Unique identification number of student.

        name (str):
            Student's full name.

        subjects (dictionary):
            Stores subject names with obtained marks.
    """


    def __init__(self, student_id, name, subjects):
        """
        Constructor method.

        Initializes student information and applies
        encapsulation by using private attributes.
        """

        self.__student_id = student_id
        self.__name = name
        self.__subjects = subjects



    # ------------------------------------------------------
    # Getter Methods
    # ------------------------------------------------------

    def get_id(self):
        """
        Returns student's ID.

        Returns:
            int: Student ID
        """

        return self.__student_id



    def get_name(self):
        """
        Returns student's name.

        Returns:
            str: Student name
        """

        return self.__name



    def get_subjects(self):
        """
        Returns student's subject marks.

        Returns:
            dictionary: Subject marks
        """

        return self.__subjects




    # ------------------------------------------------------
    # Academic Calculation Methods
    # ------------------------------------------------------

    def total(self):
        """
        Calculates total marks obtained by student.

        Returns:
            float: Total marks
        """

        return sum(self.__subjects.values())




    def percentage(self):
        """
        Calculates average percentage of student.

        Returns:
            float: Student percentage
        """

        return self.total() / len(self.__subjects)




    def grade(self):
        """
        Determines student's grade according to percentage.

        Returns:
            str: Grade value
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
        Calculates student's GPA based on percentage.

        Returns:
            float: GPA value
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
        Displays complete student information including:
        ID, name, subjects, total marks, percentage,
        grade and GPA.
        """


        print("\n---------------------------")

        print("Student ID:", self.__student_id)

        print("Name:", self.__name)



        # Display individual subject marks
        for subject, mark in self.__subjects.items():

            print(subject, ":", mark)



        print("Total Marks:", self.total())

        print("Percentage:", round(self.percentage(), 2))

        print("Grade:", self.grade())

        print("GPA:", self.gpa())

        print("---------------------------")






# ==========================================================
# Student Management Class
# ==========================================================

class StudentManagement:
    """
    Handles all student management operations.

    Responsibilities:
        - Adding students
        - Displaying students
        - Searching students
        - Deleting students
        - Saving data
        - Loading stored data
    """



    # JSON file used for storing records permanently
    FILE = "students.json"



    def __init__(self):
        """
        Constructor method.

        Creates an empty student list and loads
        previous records from JSON file.
        """

        self.students = []

        self.load()





    # ======================================================
    # Add Student Method
    # ======================================================

    def add_student(self):
        """
        Adds a new student record.

        Performs validation for:
            - Student ID
            - Duplicate ID
            - Student name
            - Subject marks
        """



        # Student ID validation

        while True:

            try:

                sid = int(input("Student ID: "))


                # Checking duplicate student ID

                duplicate = False


                for student in self.students:

                    if student.get_id() == sid:

                        duplicate = True

                        break



                if duplicate:

                    print("Student ID already exists!")

                else:

                    break



            except ValueError:

                print("Invalid ID! Please enter numbers only.")




        # Student name validation

        while True:

            name = input("Student Name: ")


            try:

                if name.strip() == "":

                    raise ValueError


                if not name.replace(" ", "").isalpha():

                    raise ValueError


                break



            except ValueError:

                print("Invalid Name! Please enter letters only.")




        # Dictionary to store subject marks

        subjects = {}



        # Marks validation for each subject

        for subject in ["Python", "Database", "Networking"]:


            while True:

                try:

                    mark = float(
                        input(f"{subject} Marks: ")
                    )


                    if mark < 0 or mark > 100:

                        raise ValueError


                    subjects[subject] = mark

                    break



                except ValueError:

                    print(
                        "Invalid Marks! Enter value between 0 and 100."
                    )




        # Creating Student object

        student = Student(
            sid,
            name,
            subjects
        )



        # Adding student to list

        self.students.append(student)



        # Saving updated records

        self.save()



        print("Student Added Successfully!")






    # ======================================================
    # Display Students Method
    # ======================================================

    def show_students(self):
        """
        Displays all student records.
        """


        if not self.students:

            print("No student records found.")

            return



        for student in self.students:

            student.display()





    # ======================================================
    # Search Student Method
    # ======================================================

    def search_student(self):
        """
        Searches student information using student ID.
        """


        try:

            sid = int(input("Enter Student ID: "))



            for student in self.students:

                if student.get_id() == sid:

                    student.display()

                    return



            print("Student Not Found!")



        except ValueError:

            print("Invalid ID! Enter numbers only.")






    # ======================================================
    # Delete Student Method
    # ======================================================

    def delete_student(self):
        """
        Deletes a student record using student ID.
        """


        try:

            sid = int(input("Enter Student ID: "))



            for student in self.students:


                if student.get_id() == sid:


                    self.students.remove(student)


                    self.save()


                    print(
                        "Student Deleted Successfully!"
                    )

                    return



            print("Student Not Found!")



        except ValueError:

            print("Invalid ID! Enter numbers only.")






    # ======================================================
    # Save Data Method
    # ======================================================

    def save(self):
        """
        Saves all student records into JSON file.

        JSON format is used because it is lightweight
        and easy to read/write.
        """


        data = []


        for student in self.students:


            data.append({

                "id": student.get_id(),

                "name": student.get_name(),

                "subjects": student.get_subjects()

            })



        with open(self.FILE, "w") as file:

            json.dump(
                data,
                file,
                indent=4
            )






    # ======================================================
    # Load Data Method
    # ======================================================

    def load(self):
        """
        Loads existing student records from JSON file.

        If file does not exist, the program starts
        with an empty database.
        """


        if not os.path.exists(self.FILE):

            return



        try:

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



        except json.JSONDecodeError:

            print("JSON File Error!")







# ==========================================================
# Main Program Execution
# ==========================================================


# Creating Student Management object

system = StudentManagement()



# Continuous menu-driven program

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

        print("Invalid Choice!")