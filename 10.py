def remove_duplicates(lst):
    return list(set(lst))

n = int(input("Enter the number of elements in the list: "))
lst = []

for i in range(n):
    ele = int(input())
    lst.append(ele)

print("The list after removing duplicates is:", remove_duplicates(lst))