def occurances(lst):
    freq = {}
    for i in range(len(lst)):
        if lst[i] in freq:
            freq[lst[i]] += 1
        else:
            freq[lst[i]] = 1

    max_count = 0
    element = None

    for key in freq:
        if freq[key] > max_count:
            max_count = freq[key]
            element = key

    return element

lst = []
n = int(input("Enter size of list: "))

for i in range(n):
    lst.append(int(input()))

print(occurances(lst))