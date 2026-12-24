
        print("Transaction Added successfully ")
    def pop(self):                #pop the most recently added transaction from the stack
        if len(self.stack)==0:
            print("There is No Transaction recently added")
        else:
            t=self.stack.pop()
            print("Transaction id deleted successfully ",t.T_id)
            print("Transaction amount deleted successfully",t.T_amount)
    def display(self):
        if len(self.stack)==0:
            print("No Transaction Added")
        else:
            print("Display All Transaction:","I