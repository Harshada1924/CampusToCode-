
# Quick Sort Program

def quick_sort(arr):

    # Base condition: if array has 0 or 1 element
    if len(arr) <= 1:
        return arr

    # Select first element as pivot
    pivot = arr[0]

    # Store elements smaller than pivot
    left = []

    # Store elements greater than pivot
    right = []

    # Check every element except pivot
    for i in arr[1:]:

        if i <= pivot:
            left.append(i)

        else:
            right.append(i)

    # Recursively sort left and right arrays
    return quick_sort(left) + [pivot] + quick_sort(right)


# Main program
arr = [50, 20, 80, 10, 40, 60, 30]

print("Original Array:", arr)

result = quick_sort(arr)

print("Sorted Array:", result)
