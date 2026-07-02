def bubblesort(list):
    n = len(list)
    for i in range(n):
        for j in range(0,n-i-1):
                if(list[j]>list[j+1]):
                           temp=list[j]
                           list[j] = list[j+1]
                           list[j+1] = temp
    return list
n = int(input("Enter the number of elements in the list: "))
list = []
for i in range(0,n):
    ele = int(input())
    list.append(ele)
print("The sorted list is: ", bubblesort(list))