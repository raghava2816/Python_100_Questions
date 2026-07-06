def first_non_repeating(s):
    hashtable = {}
    s = s.lower()
    for i in range(len(s)):
        if s[i] in hashtable:
            hashtable[s[i]]  = hashtable[s[i]]+1
        else :
            hashtable[s[i]] = 1
    for i in range(len(s)):
        if hashtable[s[i]]==1:
            return s[i]
s = input("Enter input: ")
print(first_non_repeating(s))