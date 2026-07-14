def permutations(s, ans=""):
    if len(s) == 0:
        print(ans)
        return

    for i in range(len(s)):
        ch = s[i]
        remaining = s[:i] + s[i+1:]
        permutations(remaining, ans + ch)

s = input("Enter a string: ")
permutations(s)