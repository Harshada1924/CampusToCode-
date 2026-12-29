class Student:
    def __init__(self):
        self.roll_numbers = []
    def accept(self):
        n = int(input("Enter number of students: "))
        for i in range(n):
            roll = int(input("Enter roll number: "))
            self.roll_numbers.append(roll)
    def linear_search(self):
        key = int(input("Enter roll number to search: "))
        for i in range(len(self.roll_numbers)):
            if self.roll_numbers[i] == key:
                print("Student Found at position:", i + 1)
                return
        print("Student Not Found")
s = Student()
s.accept()
s.linear_search()