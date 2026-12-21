
# Employee ID Management System using Binary Search Tree (BST)


# STEP 1: Create a Node
class Node:

    def __init__(self, emp_id, name):

        self.emp_id = emp_id
        self.name = name

        self.left = None
        self.right = None


# STEP 2: Insert Employee
def insert(root, emp_id, name):

    # If tree is empty, create a new node
    if root is None:
        return Node(emp_id, name)

    # If ID is smaller, insert on left side
    if emp_id < root.emp_id:
        root.left = insert(root.left, emp_id, name)

    # If ID is greater, insert on right side
    elif emp_id > root.emp_id:
        root.right = insert(root.right, emp_id, name)

    # Duplicate employee ID is not allowed
    else:
        print("Employee ID already exists!")

    return root


# STEP 3: Search Employee
def search(root, emp_id):

    # If employee is not found
    if root is None:
        return None

    # If employee ID matches
    if emp_id == root.emp_id:
        return root

    # Search in left subtree
    elif emp_id < root.emp_id:
        return search(root.left, emp_id)

    # Search in right subtree
    else:
        return search(root.right, emp_id)


# STEP 4: Delete Employee
def delete(root, emp_id):

    # If tree is empty or ID not found
    if root is None:
        return None

    # Search in left subtree
    if emp_id < root.emp_id:
        root.left = delete(root.left, emp_id)

    # Search in right subtree
    elif emp_id > root.emp_id:
        root.right = delete(root.right, emp_id)

    # Employee ID found
    else:

        # Case 1: No left child
        if root.left is None:
            return root.right

        # Case 2: No right child
        elif root.right is None:
            return root.left

        # Case 3: Both children exist

        # Find smallest node in right subtree
        temp = root.right

        while temp.left is not None:
            temp = temp.left

        # Copy successor's details
        root.emp_id = temp.emp_id
        root.name = temp.name

        # Delete duplicate successor node
        root.right = delete(root.right, temp.emp_id)

    return root


# STEP 5: Inorder Traversal
def inorder(root):

    if root is not None:

        # Visit left subtree
        inorder(root.left)

        # Print current employee
        print("Employee ID:", root.emp_id,
              "| Name:", root.name)

        # Visit right subtree
        inorder(root.right)


# STEP 6: Count Total Employees
def count_employees(root):

    # Empty tree contains zero employees
    if root is None:
        return 0

    # Count current node and its left and right children
    return (1 + count_employees(root.left)
              + count_employees(root.right))


# MAIN PROGRAM

root = None

while True:

    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Insert Employee")
    print("2. Search Employee")
    print("3. Delete Employee")
    print("4. Display Employees")
    print("5. Count Total Employees")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # Insert Employee
    if choice == 1:

        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ")

        root = insert(root, emp_id, name)

        print("Employee inserted successfully!")

    # Search Employee
    elif choice == 2:

        emp_id = int(input("Enter Employee ID to search: "))

        result = search(root, emp_id)

        if result is not None:
            print("Employee Found!")
            print("ID:", result.emp_id)
            print("Name:", result.name)

        else:
            print("Employee not found!")

    # Delete Employee
    elif choice == 3:

        emp_id = int(input("Enter Employee ID to delete: "))

        # Check whether employee exists first
        if search(root, emp_id) is not None:

            root = delete(root, emp_id)

            print("Employee deleted successfully!")

        else:
            print("Employee not found!")

    # Display Employees
    elif choice == 4:

        if root is None:
            print("No employee records available!")

        else:
            print("\nEmployees in ascending order:")
            inorder(root)

    # Count Employees
    elif choice == 5:

        total = count_employees(root)

        print("Total Employees:", total)

    # Exit
    elif choice == 6:

        print("Exiting Employee Management System...")
        break

    else:
        print("Invalid choice! Please try again.")
