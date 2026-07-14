def longest_palindrome(s):
    largest=""
    for i in range(len(s)):
        for j in range(i,len(s)):
            sub = s[i:j+1]
            if sub == sub[::-1]:
                if len(sub)>len(largest):
                    largest = sub
    return largest
s = input("Enter the string: ")
print(longest_palindrome(s))
