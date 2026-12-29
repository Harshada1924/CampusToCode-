class Student:
    def __init__(self):
        self.roll_numbers = []
    def accept(self):
        n = int(input("Enter number of students: "))
        for i in range(n):
            roll = int(input("Enter roll number: "))
            self.roll_numbers.append(roll)
        self.roll_numbers.sort()
    def binary_search(self):
        key = int(input("Enter roll number to search: "))
        low = 0
        high = len(self.roll_numbers) - 1
        while low <= high:
            mid = (low + high) // 2
            if self.roll_numbers[mid] == key:
                print("Student Found")
                return
            elif self.roll_numbers[mid] < key:
                low = mid + 1
            else:
                high = mid - 1
        print("Student Not Found")
s = Student()
s.accept()
s.binary_search()