def floyds_triangle(n):
    num=1
    for i in range(1,n+1):
        for i in range(i):
            print(num,end=" ")
            num+=1
        print("")
n = int(input("Enter number: "))
floyds_triangle(n)