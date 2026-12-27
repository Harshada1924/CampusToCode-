
# Merge Sort

def merge_sort(arr):

    # Step 1: Check if array has 0 or 1 element
    # If yes, it is already sorted
    if len(arr) <= 1:
        return arr

    # Step 2: Find the middle position of array
    mid = len(arr) // 2

    # Step 3: Divide array into two halves
    left = arr[:mid]
    right = arr[mid:]

    # Step 4: Sort the left half recursively
    left = merge_sort(left)

    # Step 5: Sort the right half recursively
    right = merge_sort(right)

    # Step 6: Merge both sorted halves
    return merge(left, right)


def merge(left, right):

    # Create an empty list to store sorted elements
    result = []

    # i points to the left list
    i = 0

    # j points to the right list
    j = 0

    # Compare elements from both lists
    while i < len(left) and j < len(right):

        # If left element is smaller
        if left[i] <= right[j]:

            # Add left element to result
            result.append(left[i])

            # Move to next left element
            i += 1

        else:

            # Add right element to result
            result.append(right[j])

            # Move to next right element
            j += 1

    # Add remaining elements from left list
    while i < len(left):
        result.append(left[i])
        i += 1

    # Add remaining elements from right list
    while j < len(right):
        result.append(right[j])
        j += 1
    # Return final merged sorted list
    return result
# Take input from user
arr = list(map(int, input("Enter array elements: ").split()))

# Call merge sort function
sorted_arr = merge_sort(arr)

# Display sorted array
print("Sorted array:", sorted_arr)
