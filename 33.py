def contains_digits(s):
    dict = ['1','2','3','4','5','6','7','8','9','0']
    for i in range(len(s)):
        if s[i] not in dict:
            return False
    return True
s = input("Enter string: ")
print(contains_digits(s))