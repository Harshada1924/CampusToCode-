# main.py  -  Student Management System
# This is the file that runs. It uses grade.py (our module).

import threading              # Q8: for threads
import time                   # Q8: for sleep()
from datetime import date     # Q6: datetime module for admission date
import GRADE              # Q7: import our own module (grade.py)


# ------------------------------------------------------------
# Q1: Student class with constructor (Roll No, Name)
# ------------------------------------------------------------
class Student:

    def __init__(self, roll_no, name, marks):   # constructor
        self.roll_no = roll_no                  # public data: roll number
        self.name = name                        # public data: name
        self.set_marks(marks)                   # Q3/Q5: setter checks marks
        self.admission_date = date.today()      # Q6: store admission date

    # --------------------------------------------------------
    # Q3: Getter and Setter for marks (marks is PRIVATE)
    # --------------------------------------------------------
    def get_marks(self):                        # getter: only returns marks
        return self.__marks

    def set_marks(self, marks):                 # setter: checks, then stores
        # Q5: invalid marks are rejected by raising exceptions
        if not isinstance(marks, (int, float)):
            raise TypeError("Marks must be a number")
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = marks                    # valid, so store it

    # --------------------------------------------------------
    # Q4: Calculate grade using a method
    # --------------------------------------------------------
    def calculate_grade(self):
        # uses get_grade() function from our module grade.py (Q7)
        return GRADE.get_grade(self.__marks)

    # --------------------------------------------------------
    # Q2: Display the details of the student
    # --------------------------------------------------------
    def display(self):
        print("Roll No        :", self.roll_no)
        print("Name           :", self.name)
        print("Marks          :", self.get_marks())
        print("Grade          :", self.calculate_grade())
        # strftime formats the date as dd-mm-yyyy
        print("Admission Date :", self.admission_date.strftime("%d-%m-%Y"))


# ------------------------------------------------------------
# Q8: Report generation in a separate thread
# ------------------------------------------------------------
def generate_report(student):
    print("\nReport generation started...")
    time.sleep(2)                               # pretend report takes 2 seconds
    print("------ STUDENT REPORT ------")
    student.display()
    print("----------------------------")
    print("Report generation completed.")


# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------
roll_no = int(input("Enter Roll No: "))
name = input("Enter Name: ")

# Q5: Exception handling - keep asking until marks are valid
while True:
    try:
        marks = float(input("Enter Marks (0-100): "))   # text -> ValueError
        s1 = Student(roll_no, name, marks)              # setter may raise error
        break                                           # no error, leave loop
    except ValueError as e:
        print("Invalid marks! Try again.  (", e, ")")
    finally:
        print("Marks check done.")                      # runs every time

# Q2: object is created above, now display details
print("\n--- Student Details ---")
s1.display()

# Q8: create thread, start it, and wait for it using join()
t = threading.Thread(target=generate_report, args=(s1,))
t.start()                                       # report starts in background
print("Main program is doing other work...")    # runs while thread sleeps
t.join()                                        # wait until report is finished
print("\nAll tasks completed. Program ended.")