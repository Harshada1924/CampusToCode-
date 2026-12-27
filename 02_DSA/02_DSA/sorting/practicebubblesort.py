#sorting elemnts in ascending order
def bubble_sort(arr):
    n=len(arr)#find total no. of elements
    for i  in range(n-1):  #outer loop for number of passes
        for j in range(n-i-1): #inner loop for comparing adjacent elements,skipping sorted element at the end
            if arr[j]>arr[j+1]:  #copmare adjacent elements
                arr[j],arr[j+1]=arr[j+1],arr[j] #swapping
    return arr




n=int(input("enter number of elements:"))
arr=[]
for i in range(n):
    num=int(input("enter element:"))
    arr.append(num)
result = bubble_sort(arr)
print("sorted array is:",result)