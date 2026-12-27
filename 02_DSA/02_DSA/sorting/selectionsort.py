#selection sort is the technique that repeatedly selects the smallest element from the unsorted part of the array and places it at the correct position
def selectionsort(arr):
    n=len(arr)  #total number of elemnts
    for i in range(n-1):  # outer loop for number of passes
        min_index=i  #assume the smallest element
        
        for j in range(i+1,n):    #checking remaining elements/SKIPPING first element
            if arr[j]<arr[min_index]:  #comparing with current smallest element
                min_index=j         #updating if smallest found
                
        arr[i],arr[min_index]=arr[min_index],arr[i]  #swapping 
    return arr


n=int(input("enter no.of elements:"))
arr=[]
for i in range(n):
    num=int(input("enter elements:"))
    arr.append(num)
result=selectionsort(arr)
print("sorted array is:",result)