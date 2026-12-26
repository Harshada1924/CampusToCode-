
# This function places the pivot at its correct position.

def partition(arr, low, high):

    # STEP 1: Select the last element as pivot.
    pivot = arr[high]

    # STEP 2: i represents the position
    # where the next smaller element should be placed.
    i = low - 1

    # STEP 3: j checks each element from low to high-1.
    for j in range(low, high):

        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:

            # Move i one position forward
            i += 1

            # Swap smaller element with element at i
            arr[i], arr[j] = arr[j], arr[i]

    # STEP 4: Place pivot in its correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    # Return the final position of pivot
    return i + 1


# FUNCTION 2: QUICK SORT
# This function sorts the array using recursion.

def quick_sort(arr, low, high):

    # Check whether the part has more than one element
    if low < high:

        # Find the correct position of pivot
        pi = partition(arr, low, high)

        # Sort the elements on the left of pivot
        quick_sort(arr, low, pi - 1)

        # Sort the elements on the right of pivot
        quick_sort(arr, pi + 1, high)


# --------------------------------------------------
# MAIN PROGRAM: TAKE INPUT FROM USER
# --------------------------------------------------

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

# Call Quick Sort
quick_sort(arr, 0, n - 1)

# Display sorted array
print("Sorted array:", arr)
