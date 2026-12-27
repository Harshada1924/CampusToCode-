class student:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def display(self):
        print("student name is ",self.name)
        print("student id is ",self.id)
s=student("Harshada",2601021)
s.display()