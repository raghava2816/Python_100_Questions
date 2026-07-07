def kth_largest_element(lst,k):
    lst.sort(reverse=True)
    return lst[k-1]
lst = [1,2,4,2,45,3,2,323]
k = int(input("Enter k value: "))
print(kth_largest_element(lst,k))