def pangram(s):
    seen = set()
    for ch in s.lower() :
        if ch.isalpha():
            seen.add(ch)
    if len(seen) == 26 :
        return True
    return False
s = input("Enter input: ")
print(pangram(s))