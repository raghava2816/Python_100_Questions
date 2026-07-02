def freq_of_each_element(lst):
    freq_dict = {}
    for item in lst:
        if item in freq_dict:
            freq_dict[item] += 1
        else:
            freq_dict[item] = 1
    return freq_dict
list = [1, 2, 3, 2, 1, 3, 1]
print(freq_of_each_element(list))