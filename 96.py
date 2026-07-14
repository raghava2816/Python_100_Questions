def count(n):
    freq = [0]*10
    while n>0 :
        freq[n%10]+=1
        n//=10
    ans={}
    for i in range(len(freq)):
        if freq[i] >= 1:
            ans[i] = freq[i]
    return ans
n = int(input("Enter number: "))
print(count(n))