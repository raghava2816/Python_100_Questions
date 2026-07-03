def digits(n):
    t =0;
    while(n>0):
        t+=1
        n//=10
    return t
n = int(input("Enter a number: "))
print("The number of digits is:", digits(n))