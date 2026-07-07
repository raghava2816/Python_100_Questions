def linear_search(lst,k):
    for i in range(len(lst)):
        if lst[i] == k :
            return i
    return None
lst = [1,2,3,4,5,6,7,8,9]
k = int(input("Enter element to be searched: "))
print(linear_search(lst,k))