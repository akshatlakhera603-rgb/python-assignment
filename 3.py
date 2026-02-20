n=int(input("enter length:"))
arr=[]
for i in range(n):
    val=int(input("enter value:"))
    arr.append(val)
sum=0
for i in range(len(arr)):
    sum+=arr[i]
print(sum)