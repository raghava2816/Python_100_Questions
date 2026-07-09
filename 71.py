def sum_of_even(lst):
    sum =0
    for num in lst :
        if num%2==0:
            sum+=num
    return sum
n = int(input("Enter size of list: "))
lst =[]
for _ in range(n):
    lst.append(int(input()))
print(sum_of_even(lst))