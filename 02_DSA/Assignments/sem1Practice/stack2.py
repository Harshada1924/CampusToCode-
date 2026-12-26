class stack:
    def __init__(self):
        self.stack=[]
    def push(self,data):
        self.stack.append(data)
        print(data,"Inserted Successfully")
        
    def pop(self):
        if len(self.stack)==0:
            print("stack is empty")
        else:
            print("deleted first element:",self.stack.pop())
    def peek(self):
        if len(self.stack)==0:
            print("stack is empty")
        else:
            print("Top elemnt is:",self.stack[-1])
    def display(self):
        if len(self.stack)==0:
            print("stack is empty")
        else:
            print("Stack Elements:",self.stack)
s=stack()
while True:
    print("stack operations:")
    print("1. add element")
    print("2. delete elemnt")
    print("3. check Top Element")
    print("4. display elements in stack:")
    print("5. exit")
    choice=int(input("enter your choice"))
    if choice==1:
        data=int(input("enter element"))
        s.push(data)
    elif choice ==2:
        s.pop()
    elif choice == 3:
        s.peek()
    elif choice==4:
        s.display()
    elif choice==5:
        print("Thank You")
        break
    else:
        print("Invalid Data")  
     