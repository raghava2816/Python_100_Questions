def occurances(s):
    hashtable = {}
    for i in range(len(s)):
        if s[i] in hashtable:
            hashtable[s[i]]  = hashtable[s[i]]+1
        else :
            hashtable[s[i]] = 1
    return hashtable
s = input("Enter String: ")
print(occurances(s))