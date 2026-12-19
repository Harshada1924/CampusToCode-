
# Merge Sort Function
def merge_sort(arr):

    # If array has 0 or 1 element, it is already sorted
    if len(arr) <= 1:
        return arr

    # Find middle index
    mid = len(arr) // 2

    # Divide array into left and right parts
    left = arr[:mid]
    right = arr[mid:]

    # Sort left and right parts recursively
    left = merge_sort(left)
    right = merge_sort(right)

    # Merge both sorted parts
    return merge(left, right)


# Function to merge two sorted arrays
def merge(left, right):

    result = []
    i = 0
    j = 0

    # Compare elements from both arrays
    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    # Add remaining elements from left array
    while i < len(left):
        result.append(left[i])
        i += 1

    # Add remaining elements from right array
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


# Take number of elements from user
n = int(input("Enter number of elements: "))

# Create empty list
arr = []

# Take elements from user
for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

# Call Merge Sort function
result = merge_sort(arr)

# Display sorted array
print("Sorted array is:", result)
