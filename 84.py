def binary(n):
    if n==0:
        return '0'
    bin=''
    while n>0 :
        bin = (str)(n%2) + bin
        n//=2
    return bin
n = int(input("Enter the number: "))
print(binary(n))