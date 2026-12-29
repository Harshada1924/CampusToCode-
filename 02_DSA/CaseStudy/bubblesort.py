class Student:
    def __init__(self):
        self.marks = []

    def accept(self):
        n = int(input("Enter number of students: "))
        for i in range(n):
            mark = int(input("Enter marks: "))
            self.marks.append(mark)

    def bubble_sort(self):
        n = len(self.marks)

        for i in range(n):
            for j in range(0, n-i-1):
                if self.marks[j] > self.marks[j+1]:
                    self.marks[j], self.marks[j+1] = self.marks[j+1], self.marks[j]

        print("Sorted Marks:", self.marks)


s = Student()
s.accept()
s.bubble_sort()