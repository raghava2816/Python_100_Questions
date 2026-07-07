def merge(lst1,lst2):
    for i in range(len(lst2)):
        lst1.append(lst2[i])
    return lst1
lst1 = []
lst2 = []
n = int(input("Enter size of lst1:"))
m = int(input("Enter size of lst2:"))
print("Enter lst1")
for i in range(n):
    lst1.append(int(input()))
print("Enter lst2")
for i in range(m):
    lst2.append(int(input()))
print(merge(lst1,lst2))