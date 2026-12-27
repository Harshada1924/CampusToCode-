
class Stack:

    def __init__(self):
        self.stack = []

    # Push operation
    def push(self, data):
        self.stack.append(data)
        print(data, "inserted successfully")

    # Pop operation
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is Empty")
        else:
            print("Deleted element:", self.stack.pop())

    # Peek operation
    def peek(self):
        if len(self.stack) == 0:
            print("Stack is Empty")
        else:
            print("Top element:", self.stack[-1])

    # Display operation
    def display(self):
        if len(self.stack) == 0:
            print("Stack is Empty")
        else:
            print("Stack elements:", self.stack)


# Create object
s = Stack()

while True:

    print("\n--- STACK MENU ---")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter element: "))
        s.push(data)

    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.peek()

    elif choice == 4:
        s.display()

    elif choice == 5:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
