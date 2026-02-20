arr=[1,2,4,4,5,2,3,6,4,5,9,8,2]
freq={}
for i in arr:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
print(freq)