# Take array input from user
nums = list(map(int, input("Enter array elements: ").split()))

# Find array length
n = len(nums)

# Initialize sum
total = 0

# Check every element
for i in range(n):

    # Check whether position is special
    if n % (i + 1) == 0:

        # Add square of special element
        total = total + nums[i] * nums[i]

# Display result
print("Sum of squares:", total)