def rotate(lst,n):
    return lst[-n:] + lst[:-n]
lst = [1,2,3,4,5]
n = 2
print(rotate(lst,n))