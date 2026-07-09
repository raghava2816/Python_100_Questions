def product_of_elements(lst):
    product = 1
    for num in lst:
        product *=num
    return product
n = int(input("Enter size of list: "))
lst = []
for _ in range(n):
    lst.append(int(input()))
print(product_of_elements(lst))
