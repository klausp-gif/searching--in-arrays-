def seq_search(key, array):
    index = 0
    
    while index < len(array):
        if array[index] == key:
            return True
        index += 1
    
    return False

array = [-5, 11, -1, 16, 2]
print(seq_search(2, array))
print(seq_search(67, array))