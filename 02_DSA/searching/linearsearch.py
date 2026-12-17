
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i

    return -1


# Taking array input
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

# Taking search element
key = int(input("Enter element to search: "))

# Function call
result = linear_search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
