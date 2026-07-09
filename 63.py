def selection_sort(lst):
    for i in range(len(lst)):
        mini =i
        for j in range(i+1,len(lst)):
            if lst[j]<lst[mini] :
                mini = j
        lst[i],lst[mini] = lst[mini],lst[i]
    return lst
n = int(input("Enter size of the list: "))
lst = []
for _ in range(n):
    lst.append(int(input()))
print(selection_sort(lst))