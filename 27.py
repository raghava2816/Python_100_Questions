def consonants(s):
    dict = ['a','e','i','o','u','A','E']
    count=0
    for i in range(len(s)):
        if s[i] in dict :
            count+=1
    return len(s)-count
s = input("Enter string: ")
print(consonants(s))