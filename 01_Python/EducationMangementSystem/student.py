
# Education Management System using Class

class Student:
   # Constructor
    def __init__(self, sid, name, python, java, dbms):
        self.sid = sid
        self.name = name
        self.python = python
        self.java = java
        self.dbms = dbms
    # Function to calculate total
    def calculate_total(self):
        return self.python + self.java + self.dbms
    # Function to calculate percentage
    def calculate_percentage(self):
        return self.calculate_total() / 3
    # Function to display result
    def display(self):
        print("\nStudent ID:", self.sid)
        print("Student Name:", self.name)
        print("Python Marks:", self.python)
        print("Java Marks:", self.java)
        print("DBMS Marks:", self.dbms)
        total = self.calculate_total()
        percentage = self.calculate_percentage()
        print("Total Marks:", total)
        print("Percentage:", percentage)
        if self.python >= 40 and self.java >= 40 and self.dbms >= 40:
            print("Result: PASS")
        else:
            print("Result: FAIL")
class EducationManagement:
    def __init__(self):
        self.students = []
    # Add student
    def add_student(self):
        sid = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        python = float(input("Enter Python Marks: "))
        java = float(input("Enter Java Marks: "))
        dbms = float(input("Enter DBMS Marks: "))
        s = Student(sid, name, python, java, dbms)
        self.students.append(s)
        print("Student added successfully!")
    # Display all students
    def display_students(self):
        if len(self.students) == 0:
            print("No student records found!")
        else:
            for s in self.students:
                s.display()
    # Search student
    def search_student(self):
        sid = int(input("Enter Student ID to search: "))

        for s in self.students:
            if s.sid == sid:
                print("Student Found!")
                s.display()
                return

        print("Student not found!")
# Main program
obj = EducationManagement()
while True:
    print("\n--- EDUCATION MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        obj.add_student()

    elif choice == 2:
        obj.display_students()

    elif choice == 3:
        obj.search_student()

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
