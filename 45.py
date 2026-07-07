def check_sort(lst):
    for i in range(1,len(lst)):
        if lst[i]<lst[i-1]:
            return False
    return True
lst = []
n = int(input("Enter size of list: "))
for _ in range(n):
    lst.append(int(input()))
print(check_sort(lst))