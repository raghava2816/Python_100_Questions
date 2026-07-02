def second_largest(numbers):
    unique = list(set(numbers))
    unique.sort(reverse=True)
    return unique[1] if len(unique) > 1 else None
n = int(input("Enter the number of elements in the list: "))
numbers = []
for i in range(n):
    ele = int(input())
    numbers.append(ele)
print("The second largest number is:", second_largest(numbers))