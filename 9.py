arr = [1, 3, 4, 3, 6, 1, 7, 4]
result = []
for i in arr:
    if i not in result:
        result.append(i)
print(result)