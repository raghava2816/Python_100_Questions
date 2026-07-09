def mode(lst):
    freq ={}
    for num in lst :
        if num in freq:
            freq[num] +=1
        else:
            freq[num] =1
    maxi = max(freq.values())
    mode = []
    for key,value in freq.items():
        if value == maxi :
            mode.append(key)
    return mode
n = int(input("Enter size of list: "))
lst =[]
for _ in range(n):
    lst.append(int(input()))
print(mode(lst))