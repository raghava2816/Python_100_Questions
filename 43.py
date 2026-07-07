def split(lst):
    lst1=[]
    lst2=[]
    left=0
    right=len(lst)-1
    while(left<=right):
        lst1.append(lst[left])
        lst2.append(lst[right])
        left=left+1
        right=right-1
    return lst1,lst2
lst = []
n = int(input("Enter size of list: "))
for i in range(n):
    lst.append(int(input()))
print(split(lst))