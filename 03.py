def Large_Element(list):
    max = list[0]
    for i in list:
        if i>max:
            max = i
    return max
n= int(input("Enter number of elements: "))
list = []
for i in range(0,n):
    element = int(input())
    list.append(element)
print("Largest element is:",Large_Element(list))