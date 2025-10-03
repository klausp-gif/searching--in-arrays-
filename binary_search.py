def bin_search(key, array):
    lo = 0
    hi = len(array)-1
    
    while lo <= hi:
        mid = (lo+hi) // 2
        val = array[mid]
        if val == key:
            return True
        elif val > key:
            hi = mid - 1
        else:
            lo = mid + 1
        print(val)
        
    return False

array = [-2, 9, 11, 12, 13, 14, 15, 22, 142]
print(bin_search(15, array))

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