class Employee:
    def __init__(self,eid,name,salary):
        self.eid=eid
        self.name=name
        self.salary=salary

    def display(self):
        print("ID:",self.eid)
        print("Name:",self.name)
        print("Salary:",self.salary)

eid=int(input("Enter Employee ID: "))
name=input("Enter Name: ")
salary=float(input("Enter Salary: "))

e=Employee(eid,name,salary)
e.display()