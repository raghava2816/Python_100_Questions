def common_keys(dict1,dict2):
    ans = dict1.keys()&dict2.keys()
    return ans
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 20, "c": 30, "d": 40}
print(common_keys(dict1,dict2))