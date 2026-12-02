class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    
    def display(self): 
        print("---Student details are as folows---") 
        print("name:",self.name)
        print("Roll_no:",self.roll_no)
        print("Marks:",self.marks)
        
        
name=input("Enter name:")
roll_no=int(input("Enter Roll_no:"))
marks=float(input("ENTER marks:"))         
              
s1=Student(name,roll_no,marks)   #creating an object
s1.display()

