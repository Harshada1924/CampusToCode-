
# Binary Search Program

# Step 1: Create a sorted array
arr = [10, 20, 30, 40, 50, 60, 70]

# Step 2: Element to search
key = 50

# Step 3: Initialize low and high
low = 0
high = len(arr) - 1

# Step 4: Searching process
while low <= high:

    # Find middle index
    mid = (low + high) // 2

    # Check if middle element is the key
    if arr[mid] == key:

        print("Element found at index:", mid)
        break

    # If key is greater, search right side
    elif key > arr[mid]:

        low = mid + 1

    # If key is smaller, search left side
    else:

        high = mid - 1

# If element is not found
else:
    print("Element not found")
