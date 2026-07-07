def binary_search(lst,k):
    left=0
    right=len(lst)-1
    while(left<=right):
        mid = (left+right)//2
        if lst[mid] == k :
            return mid
        elif lst[mid]>k:
            right=mid+1
        else:
            left=mid-1
    return None
lst = [1,2,3,4,5,6,7,8,9]
print(binary_search(lst,4))