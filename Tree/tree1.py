
# AVL TREE IMPLEMENTATION

# Step 1: Create a Node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 0


# Step 2: Find the height of a node
def height(root):

    if root is None:
        return -1

    return root.height


# Step 3: Calculate Balance Factor
def balance_factor(root):

    if root is None:
        return 0

    return height(root.left) - height(root.right)


# Step 4: Perform Right Rotation (LL Case)
def right_rotation(y):

    x = y.left
    temp = x.right

    # Change the links
    x.right = y
    y.left = temp

    # Update heights after rotation
    y.height = 1 + max(height(y.left), height(y.right))
    x.height = 1 + max(height(x.left), height(x.right))

    return x


# Step 5: Perform Left Rotation (RR Case)
def left_rotation(x):

    y = x.right
    temp = y.left

    # Change the links
    y.left = x
    x.right = temp

    # Update heights after rotation
    x.height = 1 + max(height(x.left), height(x.right))
    y.height = 1 + max(height(y.left), height(y.right))

    return y


# Step 6: Insert a new node
def insert(root, data):

    # Normal BST insertion
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)

    elif data > root.data:
        root.right = insert(root.right, data)

    else:
        return root

    # Update height of current node
    root.height = 1 + max(height(root.left), height(root.right))

    # Calculate Balance Factor
    bf = balance_factor(root)

    # CASE 1: LL Rotation
    if bf > 1 and data < root.left.data:
        return right_rotation(root)

    # CASE 2: RR Rotation
    if bf < -1 and data > root.right.data:
        return left_rotation(root)

    # CASE 3: LR Rotation
    if bf > 1 and data > root.left.data:
        root.left = left_rotation(root.left)
        return right_rotation(root)

    # CASE 4: RL Rotation
    if bf < -1 and data < root.right.data:
        root.right = right_rotation(root.right)
        return left_rotation(root)

    return root


# Step 7: Display tree using Inorder Traversal
def inorder(root):

    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Step 8: Display tree structure
def display(root, level=0):

    if root is not None:
        display(root.right, level + 1)

        print("    " * level, root.data)

        display(root.left, level + 1)


# Step 9: Main Program
root = None

values = [75, 34, 45, 62, 8, 96, 22, 105, 98, 25]

for value in values:
    root = insert(root, value)

# Print AVL Tree
print("AVL Tree Structure:")
display(root)

# Print sorted values
print("\nInorder Traversal:")
inorder(root)
