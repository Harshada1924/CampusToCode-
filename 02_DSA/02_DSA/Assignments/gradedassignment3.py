#22-12-2026
#3. Write a program to accept array elements from user and perform following operations 
#          a. Create Bubble_Sort Function to sort given array 
#          b. Create Binary_Search  Function to search any elements in the data set
def bubble_sort(arr):
    n=len(arr)
    for i in range(n-1):  #outer loop  controls no.of passes
        for j in range(n-i-1):  #compares adjacent element
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
def binary_search(arr,key):
    low=0
    high=len(arr)-1
    
    while low<=high:
        mid=(low+high)//2
        if key==arr[mid]:
            return mid
        elif key<arr[mid]:
            high=mid-1
        elif key>arr[mid]:
            low=mid+1            
    return -1
    
    
    
    
n=int(input("Enter number of elemnts:"))
arr=[]
for i in range(n):
    num=int(input("enter elements: "))
    arr.append(num)
result=bubble_sort(arr)
print("sorted using bubble_sort",result)

key=int(input("ENTER ELEMNT TO SEARCH IN ARRAY:"))
key_search=binary_search(arr,key)

if result!=-1:
    print("element found at index:",key_search)
else:
    print("element not found")

