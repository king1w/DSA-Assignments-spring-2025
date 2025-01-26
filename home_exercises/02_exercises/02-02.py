def combine_lists(list_1, list_2, list_3):
    combined_list = []
    for lst in [list_1, list_2, list_3]:
        for element in lst:
            combined_list.append(element)
    
    return combined_list

list_1 = [1, 2, 3, 4, 5]
list_2 = [5, 4, 3, 2, 10]
list_3 = [None, 'a', 'b', 'c', 'd']

result = combine_lists(list_1, list_2, list_3)
print(result)
