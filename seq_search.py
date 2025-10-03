def seq_search(key, array):
    index = 0
    
    while index < len(array):
        if array[index] == key:
            return True
        index += 1
    
    return False

def time_search(algo, n, /, sort_data=False):
    import random, time

    # n samples with replacement from [0,1,...,n-1]
    data = random.choices(range(n), k=n)
    if sort_data: data.sort()
    key = n # never found, ensures worst case

    start = time.process_time()
    algo(key, data)
    end = time.process_time()
    return end - start


array = [-5, 11, -1, 16, 2]
print(seq_search(2, array))
print(seq_search(67, array))
print(time_search(seq_search, 10**3))