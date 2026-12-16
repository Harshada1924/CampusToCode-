# Node class
class Node:
    def __init__(self, data):
        self.data = data       # Stores the value
        self.next = None       # Stores the address of next node


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None       # Initially linked list is empty

    # Insert node at the end
    def insert(self, data):

        new_node = Node(data)  # Create a new node

        # If linked list is empty
        if self.head is None:
            self.head = new_node
            return

        # Start from the first node
        temp = self.head

        # Move until the last node
        while temp.next is not None:
            temp = temp.next

        # Connect last node to new node
        temp.next = new_node

    # Display linked list
    def display(self):

        temp = self.head

        if temp is None:
            print("Linked List is Empty")
            return

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Main program
ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)

ll.display()