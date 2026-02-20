n=int(input("enter length of arr:"))
arr=[]
for i in range(n):
    val=int(input('enter values:'))
    arr.append(val)
check=True
check2=True
for i in range(len(arr)-1):
    if arr[i]>arr[i+1]:
        check=False
    if arr[i]<arr[i+1]:
        check2=False
if check==True or check2==True:
    print("sorted")
else:
    print("unsorted")