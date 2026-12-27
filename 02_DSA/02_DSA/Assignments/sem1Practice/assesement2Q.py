#A software application maintains a collection of transaction records using a stack.
#Develop a Transaction Management System using a Stack. Each stack element should store a Transaction ID and Transaction Amount.
#Requirements:
#1. Push a new transaction into the stack.
#2. Pop the most recently added transaction from the stack.
#3. Display all transactions currently stored in the stack.
#4. Search for a transaction using Transaction ID.
#5. Calculate the total transaction amount stored in the stack.
#6. Reverse the elements of the stack using a queue as an auxiliary data structure


class Transaction:
    def __init__(self,T_id,T_amount):
        self.T_id=T_id
        self.T_amount=T_amount
class TransactionStack:
    def __init__(self):
        self.stack=[]          
    def push(self,T_id,T_amount):    #push new transaction into the stack
        t=Transaction(T_id,T_amount)
        self.stack.append(t)
        print("Transaction Added successfully ")
    def pop(self):                #pop the most recently added transaction from the stack
        if len(self.stack)==0:
            print("There is No Transaction recently added")
        else:
            t=self.stack.pop()
            print("Transaction id deleted successfully ",t.T_id)
            print("Transaction amount deleted successfully",t.T_amount)
    def display(self):
        for i in self.stack:
            if len(self.stack)==0:
                print("Zero Transaction ")
            else:     
                print("Display All Transaction:","ID:",i.T_id,"Amount:",i.T_amount)
    def search(self,T_id):
        for i in self.stack:
            if i.T_id==T_id:
                print("ID found")
                print("ID:",i.T_id)
                print("AMOUNT:",i.T_amount)          
            else:
                print("No such transaction found")
    
    def total(self):
        total=0
        for i in self.stack:
            total=total+i.T_amount
        print("total amount",total)
        
        
  
        
        
t=TransactionStack()




while True:
    print("1. Push a new transaction into the stack.")
    print("2. Pop the most recently added transaction from the stack.")
    print("3. Display all transactions currently stored in the stack.")
    print("4. Search for a transaction using Transaction ID.")
    print("5.Total amount")
   
    print("6.exit")
    choice=int(input("enter your choice::"))
    if choice==1:
        T_id=int(input("enter id no.:"))
        T_amount=float(input("enter amount:"))
        t.push(T_id,T_amount)
    elif choice ==2:
        t.pop()
    elif choice == 3:
        t.display()
    elif choice==4:
        T_id=int(input("enter transaction id to search:"))
        t.search(T_id)
    elif choice==5:
        t.total()
 
    elif choice==6:
        print("Thank You")
        break
    else:
        print("Invalid Data")  
         