class Person:
    def __init__(self,name):
        self.name=name

    def display(self):
        print("Name:",self.name)

class Student(Person):
    def __init__(self,name,marks):
        super().__init__(name)
        self.marks=marks

    def show(self):
        self.display()
        print("Marks:",self.marks)

s=Student("Rahul",85)
s.show()