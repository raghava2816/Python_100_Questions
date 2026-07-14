def hexadecimal(n):
    if n==0:
        return '0'
    hex = ''
    while(n>0):
        rem = n % 16
        if rem<10:
            hex = (str)(rem) + hex
        else:
            if rem == 10:
                hex = 'A' + hex
            elif rem==11:
                hex = 'B' + hex
            elif rem==12:
                hex = 'C' + hex
            elif rem==13:
                hex = 'D' + hex
            elif rem==14:
                rem = 'E' + hex
            else :
                rem = 'F' + hex
        n//=16
    return hex
n = int(input("Enter deciaml value: "))
print(hexadecimal(n))
