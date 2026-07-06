def factorial(n) :
    if n ==0 or n == 1:
        return 1
    else :
        return n * factorial(n-1)
def strong_number(n):
    temp = n
    num =0
    while(temp>0):
        num = num + factorial(temp%10)
        temp=temp//10
    return n==num
n = int(input("Enter number: "))
print(strong_number(n))