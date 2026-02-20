arr=[2,7,9,8,12,34]
max=arr[0]
min=arr[0]
for i in range(0,len(arr),1):
    if arr[i]>max:
        max=arr[i]
    if arr[i]<min:
        min=arr[i]
print(max,min)
