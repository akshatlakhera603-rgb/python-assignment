arr=[1,3,4,6,7]
k=3
arr1=[]
for i in range(len(arr)-k,len(arr),1):
    arr1.append(arr[i])
for i in range(0,k-1,1):
    arr1.append(arr[i])
print(arr1)