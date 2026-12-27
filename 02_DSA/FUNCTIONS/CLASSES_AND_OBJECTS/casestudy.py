#Question: Create a Bank Account class with account holder name, balance and deposit,
# withdraw, display operation
class Bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print("Amount Deposited")
    def withdraw(self,amount):
        if amount<=0:
            print("Invalid Amount")
        elif amount>self.balance:
            print("Insufficient Balance")
        else:
            self.balance-=amount
            print("Withdrawal Successful")
    def display(self):
        print("Name:",self.name)
        print("Balance:",self.balance)
name=input("Enter Name: ")
balance=float(input("Enter Balance: "))
b=Bank(name,balance)
while True:
    print("\n1.Deposit 2.Withdraw 3.Display 4.Exit")
    ch=int(input("Enter Choice: "))
    if ch==1:
        a=float(input("Enter Amount: "))
        b.deposit(a)
    elif ch==2:
        a=float(input("Enter Amount: "))
        b.withdraw(a)
    elif ch==3:
        b.display()
    elif ch==4:
        break
    else:
        print("Invalid Choice")