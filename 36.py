def smallest(list):
    mini = list[0]
    for i in range(1,len(list)):
        if list[i] < mini :
            mini = list[i]
    return mini
list = []
n = int(input("Enter size of list"))
for i in range(n):
    list.append(int(input()))
print(smallest(list))