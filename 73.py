def seperate_even_odd(lst):
    even =[]
    odd =[]
    for num in lst :
        if num%2==0:
            even.append(num)
        else :
            odd.append(num)
    return even,odd
n = int(input("Enter size of input: "))
lst =[]
for _ in range(n):
    lst.append(int(input()))
print(seperate_even_odd(lst))