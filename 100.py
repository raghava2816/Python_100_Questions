def combinations(s, index=0, current=""):
    if current:
        print(current)

    for i in range(index, len(s)):
        combinations(s, i + 1, current + s[i])

s = input("Enter a string: ")
combinations(s)