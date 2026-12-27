
# Linear Search

# Step 1: Create an array
arr = [10, 25, 30, 45, 50]

# Step 2: Element to search
key = 45

# Step 3: Initially element is not found
found = False

# Step 4: Check each element
for i in range(len(arr)):

    # Compare array element with key
    if arr[i] == key:

        print("Element found at index:", i)

        found = True

        break

# Step 5: If element is not found
if found == False:
    print("Element not found")
