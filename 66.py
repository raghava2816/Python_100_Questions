def duplicate_char(s):
    freq = {}
    for i in range(len(s)):
        if s[i] in freq :
            freq[s[i]] +=1
        else :
            freq[s[i]] = 1
    result = []
    for key,value in freq.items() :
        if value > 1 :
            result.append(key)
    return result
s = input("Enter input: ")
print(duplicate_char(s))
