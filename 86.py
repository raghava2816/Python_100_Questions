def octal(n):
    if n==0:
        return '0'
    oct = ''
    while(n>0):
        oct = (str)(n%8)+oct
        n//=8
    return oct
n = int(input("Enter the decimal number: "))
print(octal(n))