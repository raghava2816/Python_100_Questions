def power(n,p):
    res = 1
    for i in range(p):
        res = res * n
    return res
n = int(input("Enter the base: "))
p = int(input("Enter the power: "))
print(power(n,p))