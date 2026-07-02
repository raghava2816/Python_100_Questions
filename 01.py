def check_palindrome(s):
    n = len(s)
    i = 0
    while(i < n):
        if(s[i] != s[n-1]):
            return False
        i += 1
        n -= 1
    return True

s = input()
print(check_palindrome(s))