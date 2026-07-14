def remove(el,lst):
    if el in lst :
        lst.remove(el)
    else :
        return "Element not found"
    return lst
n = int(input("Enter size of list: "))
lst =[]
for _ in range(n):
    lst.append(int(input()))
el = int(input("Enter elemnent to be deleted: "))
print(remove(el,lst))