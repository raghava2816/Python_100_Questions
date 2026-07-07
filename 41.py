def sum_of_list(lst):
    sum =0
    for i in range(len(lst)):
        sum+=lst[i]
    return sum
def missing_number(lst):
    return (lst[len(lst)-1]*(lst[len(lst)-1]+1)//2) - sum_of_list(lst)
lst = [1,2,4,5]
print(missing_number(lst))