def moving_zeroes_to_end(lst):
    pos = 0
    for i in range(len(lst)):
        if lst[i] != 0 :
            lst[i],lst[pos] = lst[pos],lst[i]
            pos+=1
    return lst
n = int(input("Enter size of the list: "))
lst =[]
for i in range(n):
    lst.append(int(input()))
print(moving_zeroes_to_end(lst))
