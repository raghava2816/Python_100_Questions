def sort_by_value(s):
    return sorted(s.items(),key = lambda item:item[1])
s = {"a": 5, "b": 2, "c": 8, "d": 1}
print(sort_by_value(s))