# Creating an empty stack
stack = []

# PUSH operation - Insert elements
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

# PEEK operation - Display top element
print("Top element:", stack[-1])

# POP operation - Remove top element
stack.pop()

print("After POP:", stack)

# Check whether stack is empty
if len(stack) == 0:
    print("Stack is empty")
else:
    print("Stack is not empty")

# Display stack
print("Final Stack:", stack)