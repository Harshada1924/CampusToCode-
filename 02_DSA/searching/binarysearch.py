
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif key > arr[mid]:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Taking array input
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

# Sorting array
arr.sort()

print("Sorted array:", arr)

# Taking search element
key = int(input("Enter element to search: "))

# Function call
result = binary_search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
