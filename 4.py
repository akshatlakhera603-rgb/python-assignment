n=int(input("enter length of arr:"))
arr=[]
for i in range(n):
    val=int(input('enter values:'))
    arr.append(val)
max=arr[0]
smax=arr[0]
for i in arr:
    if arr[i]>max:
        max=arr[i]
for i in range(len(arr)):
    if arr[i]>smax and arr[i]!=max:
        smax=arr[i]
print(smax)