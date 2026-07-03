def gcd(a,b):
    for i in range(1,min(a,b)+1):
        if a%i==0 and b%i==0:
            gcd=i
    return gcd
def lcm(a,b):
    return (a*b)//gcd(a,b)
a = int(input("Enter first number: "))  
b = int(input("Enter second number: "))
print("The LCM of", a, "and", b, "is:", lcm(a,b))
