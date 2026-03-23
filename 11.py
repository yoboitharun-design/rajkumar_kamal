import time

def findMinMax(arr, low, high):
    if low == high:
        return arr[low], arr[high]
    if low + 1 == high:
        return (min(arr[low], arr[high]), max(arr[low], arr[high]))
    mid = (low + high) // 2
    min1, max1 = findMinMax(arr, low, mid)
    min2, max2 = findMinMax(arr, mid + 1, high)
    return (min(min1, min2), max(max1, max2))

def findMaxMin(arr):
    n = len(arr)
    return findMinMax(arr, 0, n - 1)

def time_taken(arr):
    print("time of my program")
    s = time.time()
    min_val, max_val = findMaxMin(arr)
    return time.time() - s

arr = [3, 5, 2, 1, 4, 6, 8, 9, 10, 7]
print("Minimum:", findMaxMin(arr)[0])
print("Maximum:", findMaxMin(arr)[1])
print("Time taken:", time_taken(arr))