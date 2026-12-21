def rotate_right(arr, k):
  n = len(arr)
  if n <= 1:
    return arr
  k = k % n
  if k == 0:
    return arr

  def reverse(left, right):
    while left < right:
      arr[left], arr[right] = arr[right], arr[left]
      left += 1
      right -= 1

  reverse(0, n - 1)
  reverse(0, k - 1)
  reverse(k, n - 1)
  return arr


# These 3 lines MUST be at the left margin (no spaces before them) to produce output:
nums = [1, 2, 3, 4, 5, 6, 7]
result = rotate_right(nums, 3)
print(result)
