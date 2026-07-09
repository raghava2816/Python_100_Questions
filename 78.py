def count_upper_lower(s):
    upper=0
    lower = 0
    for i in range(len(s)):
        if s[i].isupper():
            upper+=1
        if s[i].islower():
            lower+=1
    return upper,lower
s = input("Enter input: ")
print(count_upper_lower(s))