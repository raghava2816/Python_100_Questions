def pyramid(n):
    for i in range(n):
        print(" "*(n-i-1),end="")
        print("*"*(2*i+1))
n = int(input("Enter size of pyramid: "))
pyramid(n)