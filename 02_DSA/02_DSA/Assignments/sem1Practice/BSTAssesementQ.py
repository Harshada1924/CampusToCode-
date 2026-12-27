#Question:
#An organization maintains thousands of employee records. To search employee IDs efficiently, the organization wants to maintain employee IDs in a Binary Search Tree.
#Develop an employee ID management system using a Binary Search Tree. Each node should contain an Employee ID and Name.
#Requirements:
#1. Insert a new employee.
#2. Search by an employee ID.
#3. Delete an employee by ID
#4. Display employee IDs using inorder traversal.
#5. Count the total number of employees.


# Class 1: Create Employee Node
class Node:
    def __init__(self, eid, ename):
        self.eid = eid
        self.ename = ename
        self.left = None
        self.right = None


# Class 2: Binary Search Tree
class BST:
    def __init__(self):
        self.root = None

    # 1. Insert Employee
    def insert(self, root, eid, ename):

        if root is None:
            return Node(eid, ename)

        if eid < root.eid:
            root.left = self.insert(root.left, eid, ename)

        elif eid > root.eid:
            root.right = self.insert(root.right, eid, ename)

        else:
            print("Employee ID already exists")

        return root

    # 2. Search Employee
    def search(self, root, eid):

        if root is None:
            return None

        if eid == root.eid:
            return root

        elif eid < root.eid:
            return self.search(root.left, eid)

        else:
            return self.search(root.right, eid)

    # Find minimum node in right subtree
    def min_value_node(self, root):
        current = root

        while current.left is not None:
            current = current.left

        return current

    # 3. Delete Employee
    def delete(self, root, eid):

        if root is None:
            return None

        if eid < root.eid:
            root.left = self.delete(root.left, eid)

        elif eid > root.eid:
            root.right = self.delete(root.right, eid)

        else:
            # Case 1: No child
            if root.left is None and root.right is None:
                return None

            # Case 2: Only right child
            elif root.left is None:
                return root.right

            # Case 2: Only left child
            elif root.right is None:
                return root.left

            # Case 3: Two children
            temp = self.min_value_node(root.right)

            root.eid = temp.eid
            root.ename = temp.ename

            root.right = self.delete(root.right, temp.eid)

        return root

    # 4. Inorder Traversal
    def inorder(self, root):

        if root is not None:
            self.inorder(root.left)
            print("ID:", root.eid, "Name:", root.ename)
            self.inorder(root.right)

    # 5. Count Total Employees
    def count(self, root):

        if root is None:
            return 0

        return 1 + self.count(root.left) + self.count(root.right)


# Main Program
b = BST()

while True:

    print("\n--- Employee Management System ---")
    print("1. Insert Employee")
    print("2. Search Employee")
    print("3. Delete Employee")
    print("4. Display Employees")
    print("5. Count Employees")
    print("6. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        eid = int(input("Enter Employee ID: "))
        ename = input("Enter Employee Name: ")

        b.root = b.insert(b.root, eid, ename)
        print("Employee Inserted Successfully")

    elif ch == 2:
        eid = int(input("Enter Employee ID to Search: "))

        result = b.search(b.root, eid)

        if result is None:
            print("Employee Not Found")
        else:
            print("Employee Found")
            print("ID:", result.eid)
            print("Name:", result.ename)

    elif ch == 3:
        eid = int(input("Enter Employee ID to Delete: "))

        if b.search(b.root, eid) is None:
            print("Employee Not Found")
        else:
            b.root = b.delete(b.root, eid)
            print("Employee Deleted Successfully")

    elif ch == 4:
        if b.root is None:
            print("BST is Empty")
        else:
            print("\nEmployee Records:")
            b.inorder(b.root)

    elif ch == 5:
        print("Total Employees:", b.count(b.root))

    elif ch == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
