def median(lst):
    lst.sort()
    if len(lst)%2 !=0 :
        return lst[(len(lst)//2)]
    else :
        return (lst[(len(lst)//2-1)] + lst[(len(lst)//2)])/2
lst = [1,8,6,9,56,0,9,7]
print(median(lst))