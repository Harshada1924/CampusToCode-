
# Merge Sort Program

# Function to merge two sorted parts
def merge(arr, low, mid, high):

    # Create two temporary arrays
    left = arr[low:mid+1]
    right = arr[mid+1:high+1]

    # Initialize indexes for both arrays
    i = 0
    j = 0

    # Initialize index for original array
    k = low

    # Compare elements from left and right arrays
    while i < len(left) and j < len(right):

        # If left element is smaller
        if left[i] <= right[j]:

            # Place left element in original array
            arr[k] = left[i]

            # Move to next left element
            i = i + 1

        else:

            # Place right element in original array
            arr[k] = right[j]

            # Move to next right element
            j = j + 1

        # Move to next position in original array
        k = k + 1

    # Copy remaining elements from left array
    while i < len(left):

        arr[k] = left[i]
        i = i + 1
        k = k + 1

    # Copy remaining elements from right array
    while j < len(right):

        arr[k] = right[j]
        j = j + 1
        k = k + 1


# Function to divide the array
def merge_sort(arr, low, high):

    # Check whether more than one element exists
    if low < high:

        # Find the middle index
        mid = (low + high) // 2

        # Sort the left half
        merge_sort(arr, low, mid)

        # Sort the right half
        merge_sort(arr, mid + 1, high)

        # Merge both sorted halves
        merge(arr, low, mid, high)


# Main program
arr = [8, 4, 2, 6, 1, 7, 3, 5]

# Call Merge Sort function
merge_sort(arr, 0, len(arr) - 1)

# Display sorted array
print("Sorted Array:", arr)
