def duplicates(lst):
    freq = {}
    for i in range(len(lst)):
        if lst[i] in freq:
            freq[lst[i]] += 1
        else:
            freq[lst[i]] = 1
    for key in freq:
        if freq[key] > 1:
            print(key)

lst = [1, 43, 43, 55, 55, 1, 23, 44]
duplicates(lst)