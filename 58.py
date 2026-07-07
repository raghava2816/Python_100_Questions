def flatten_list(lst):
    result=[]
    for i in range(len(lst)):
        for j in range(len(lst[i])):
            result.append(lst[i][j])
    return result
lst = []
n = int(input("Enter size of list: "))
for i in range(n):
    inner = []
    m = int(input("Enter size of inner list: "))
    for j in range(m):
        inner.append(int(input()))
    lst.append(inner)
print("Nested List:",lst)
print(flatten_list(lst))