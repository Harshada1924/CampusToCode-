def linearsearch(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return i
        else:
            return -1
 
 
 
n=int(input("enter number of elements"))
arr=[]
for i in range(n): 
    num=int(input("enter element"))
    arr.append(num)  
key=int(input("enter element to search"))
result=linearsearch(arr,key)

if result!=-1:
    print("element found at index",result)
else:
    print("element not found")
    