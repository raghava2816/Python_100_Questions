def balanced(s):
    stack=[]
    pairs = {')':'(', '}':'{', ']':'['}
    for ch in s:
        if ch in "({[":
            stack.append(ch)
        if ch in ")}]":
            if not stack or stack.pop() != pairs[ch] :
                return False
    return len(stack)==0
s = input("Enter the string: ")
print(balanced(s))