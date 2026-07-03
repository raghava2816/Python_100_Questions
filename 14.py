def palindrome(n):
    temp =n
    reversed =0
    while(n>0):
        digit = n%10
        reversed = reversed*10 + digit
        n//=10
    return temp == reversed
n = int(input("Enter a number: "))  
print(palindrome(n))