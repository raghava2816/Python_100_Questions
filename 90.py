def unique(lst):
    freq={}
    for num in lst :
        if num in freq:
            freq[num]+=1
        else:
            freq[num]=1
    res =[]
    for key,value in freq.items() :
        if value == 1 :
            res.append(key)
    return res
n = int(input("Enter size of list: "))
lst =[]
for _ in range(n):
    lst.append(int(input()))
print(unique(lst))