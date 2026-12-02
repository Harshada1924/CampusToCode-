
# ==========================================
# ONLINE EXAMINATION RESULT MANAGEMENT
# USING BINARY SEARCH TREE (BST)
# ==========================================


# STEP 1: CREATE NODE CLASS

class Node:

    def __init__(self, data):

        self.data = data

        self.left = None

        self.right = None


# STEP 2: INSERT NODE INTO BST

def insert(root, data):

    # If position is empty, create new node
    if root is None:

        return Node(data)

    # If data is smaller, move left
    if data < root.data:

        root.left = insert(root.left, data)

    # If data is greater, move right
    elif data > root.data:

        root.right = insert(root.right, data)

    return root


# STEP 3: DISPLAY IN ASCENDING ORDER

def inorder(root):

    if root is None:

        return

    # Visit left subtree
    inorder(root.left)

    # Display current node
    print(root.data, end=" ")

    # Visit right subtree
    inorder(root.right)


# STEP 4: FIND LOWEST SCORE

def find_min(root):

    if root is None:

        return None

    while root.left is not None:

        root = root.left

    return root.data


# STEP 5: FIND HIGHEST SCORE

def find_max(root):

    if root is None:

        return None

    while root.right is not None:

        root = root.right

    return root.data


# STEP 6: COUNT STUDENTS ABOVE 50

def count_above_50(root):

    if root is None:

        return 0

    count = 0

    if root.data > 50:

        count = 1

    count += count_above_50(root.left)

    count += count_above_50(root.right)

    return count


# STEP 7: SEARCH FOR A SCORE

def search(root, key):

    if root is None:

        return False

    if root.data == key:

        return True

    elif key < root.data:

        return search(root.left, key)

    else:

        return search(root.right, key)


# STEP 8: FIND MINIMUM NODE

def find_min_node(root):

    while root.left is not None:

        root = root.left

    return root


# STEP 9: DELETE A NODE

def delete(root, key):

    if root is None:

        return None

    if key < root.data:

        root.left = delete(root.left, key)

    elif key > root.data:

        root.right = delete(root.right, key)

    else:

        # CASE 1 AND CASE 2:
        # Node has no left child

        if root.left is None:

            return root.right

        # Node has no right child

        elif root.right is None:

            return root.left

        # CASE 3:
        # Node has two children

        successor = find_min_node(root.right)

        root.data = successor.data

        root.right = delete(root.right, successor.data)

    return root


# STEP 10: CALCULATE TOTAL SUM

def calculate_sum(root):

    if root is None:

        return 0

    return (root.data +
            calculate_sum(root.left) +
            calculate_sum(root.right))


# STEP 11: COUNT TOTAL NODES

def count_nodes(root):

    if root is None:

        return 0

    return (1 +
            count_nodes(root.left) +
            count_nodes(root.right))


# STEP 12: CALCULATE AVERAGE

def find_average(root):

    if root is None:

        print("Tree is Empty")
        return

    total = calculate_sum(root)

    count = count_nodes(root)

    average = total / count

    print("Total Marks:", total)

    print("Total Students:", count)

    print("Average Marks:", round(average, 2))


# ==========================================
# MAIN PROGRAM
# ==========================================

# Initially, tree is empty

root = None


# Given examination scores

scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]


# Insert all scores into BST

for score in scores:

    root = insert(root, score)


print("All examination scores inserted successfully!")


# MENU DRIVEN PROGRAM

while True:

    print("\n===== EXAMINATION RESULT MANAGEMENT =====")

    print("1. Display Scores in Ascending Order")

    print("2. Find Highest and Lowest Score")

    print("3. Count Students Scoring Above 50")

    print("4. Search for a Score")

    print("5. Delete Score 67")

    print("6. Find Average of Scores")

    print("7. Exit")


    choice = int(input("\nEnter Your Choice: "))


    if choice == 1:

        print("\nScores in Ascending Order:")

        inorder(root)

        print()


    elif choice == 2:

        if root is None:

            print("Tree is Empty")

        else:

            print("Lowest Score:", find_min(root))

            print("Highest Score:", find_max(root))


    elif choice == 3:

        result = count_above_50(root)

        print("Students scoring above 50:", result)


    elif choice == 4:

        key = int(input("Enter Score to Search: "))

        if search(root, key):

            print("Score Found!")

        else:

            print("Score Not Found!")


    elif choice == 5:

        if search(root, 67):

            root = delete(root, 67)

            print("Score 67 Deleted Successfully!")

        else:

            print("Score 67 Not Found!")


    elif choice == 6:

        find_average(root)


    elif choice == 7:

        print("Thank You!")

        break


    else:

        print("Invalid Choice! Try Again.")
