def anagram(s1,s2):
    s1=s1.lower()
    s2=s2.lower();
    return sorted(s1) == sorted(s2)
s1 = input()
s2 = input()
print(anagram(s1,s2))