def sum_of_list(lst):
    sum =0
    for i in range(len(lst)):
        sum+=lst[i]
    return sum
lst = []
n = int(input("Enter size of list: "))
for i in range(n):
    lst.append(int(input()))
print(sum_of_list(lst))