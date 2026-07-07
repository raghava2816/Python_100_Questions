def intersection(lst1,lst2):
    result = list(set(lst1)&set(lst2))
    return result
lst1 = [1,2,3,4,5]
lst2 = [1,3,5,6,7]
print(intersection(lst1,lst2))