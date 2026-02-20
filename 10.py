arr1 = [1, 3, 5, 7]
arr2 = [2, 4, 6, 8]

i = j = 0
merge= []

while i < len(arr1) and j < len(arr2):
    if arr1[i] < arr2[j]:
        merge.append(arr1[i])
        i += 1
    else:
        merge.append(arr2[j])
        j += 1
merge.extend(arr1[i:])
merge.extend(arr2[j:])
print(merge)