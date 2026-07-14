def decimal(s):
    i = len(s)-1
    dec = 0
    while(i>=0):
        if s[i] == '1':
            dec = dec + (2**(len(s)-i-1))
        i-=1
    return dec
s = input("Enter binary number: ")
print(decimal(s))