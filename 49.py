def inverted_dict(dct):
    inverted ={}
    for key,value in dct.items():
        inverted[value]=key
    return inverted
dct = {101: 'Ravi', 102: 'Anu', 103: 'John'}
print(inverted_dict(dct))