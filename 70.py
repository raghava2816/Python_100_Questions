def longest_consecutive_sequence(lst):
    seen = set(lst)
    longest = 0

    for num in seen:
        # Start of a new sequence
        if num - 1 not in seen:
            current = num
            length = 1

            while current + 1 in seen:
                current += 1
                length += 1

            longest = max(longest, length)

    return longest


n = int(input())
lst = []

for _ in range(n):
    lst.append(int(input()))

print(longest_consecutive_sequence(lst))