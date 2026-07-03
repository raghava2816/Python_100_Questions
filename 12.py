def power(x,y):
    result = 1
    for i in range(y):
        result *= x
    return result
def order(n):
    t=0
    while(n>0):
        t+=1
        n=n//10
    return t
def armstrong(n):
    x = order(n)
    sum = 0
    temp = n
    while(temp>0):
        digit = temp%10
        sum += power(digit,x)
        temp//=10
    return sum == n
n = int(input("Enter a number: "))
if armstrong(n):
    print(n,"is an Armstrong number")   
else:
    print(n,"is not an Armstrong number")