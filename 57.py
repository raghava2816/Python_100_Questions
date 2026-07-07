def word_freq(s):
    words = s.lower().split()
    dct={}
    for word in words:
        if word in dct:
            dct[word]+=1
        else:
            dct[word]=1
    return dct
s = input("Enter input: ")
print(word_freq(s))