def occurance(s,k):
    count=0
    for i in range(0,len(s)-len(k)+1):
        if s[i:i+len(k)]==k:
            count+=1
    return count
s = input("Enter the string: ")
k = input("Enter substring: ")
print(occurance(s,k))