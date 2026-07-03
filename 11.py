def sum_of_digits(n):
    total =0;
    while(n>0):
        total += n%10
        n=n//10
    return total
n = int(input("Enter a number: "))
print("The sum of digits is:", sum_of_digits(n))