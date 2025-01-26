import array

def compare_arrays():
    my_list = [1, 2, 3, 4, 5]
    print(f"List: {my_list}, Type: {type(my_list)}")
    
    my_array = array.array('i', [1, 2, 3, 4, 5])
    print(f"Array: {my_array}, Type: {type(my_array)}")
    
    my_tuple = (1, 2, 3, 4, 5)
    print(f"Tuple: {my_tuple}, Type: {type(my_tuple)}")

compare_arrays()

#list is general storage for everything, array is memory efficient and tuple is immutable