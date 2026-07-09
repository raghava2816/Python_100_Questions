def sum_pairs(lst,target):
    pairs =[]
    seen = set()
    for num in lst:
        c = target - num
        if c in seen :
            pairs.append([num,c])
        seen.add(num)
    return pairs
n = int(input("Enter list size: "))
lst = []
for _ in range(n):
    lst.append(int(input()))
target = int(input("Enter target: "))
print(sum_pairs(lst,target))
