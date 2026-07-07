def remove_duplicate_values(dct):
    seen=set()
    result={}
    for key,value in dct.items():
        if value not in seen :
            result[key]=value
            seen.add(value)
    return result
d = {
    "a": 1,
    "b": 2,
    "c": 1,
    "d": 3,
    "e": 2
}
print(remove_duplicate_values(d))