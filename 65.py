def occurances_words(s):
    words = s.lower().split()
    freq={}
    for word in words:
        if word in freq :
            freq[word] +=1
        else:
            freq[word] = 1
    return freq
s = input("Enter paragraph: ")
print(occurances_words(s))