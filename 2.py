import time
import matplotlib.pyplot as plt

def binary_search_recursive(arr, x, left, right):
    if right >= left:
        mid = (left + right) // 2
        if arr[mid] == x:   # check equality
            return mid
        elif arr[mid] > x:
            return binary_search_recursive(arr, x, left, mid - 1)
        else:
            return binary_search_recursive(arr, x, mid + 1, right)
    else:
        return -1

def measure_time(n):
    arr = [i for i in range(1, n + 1)]
    x = arr[-1]  # search for last element
    start = time.time()
    binary_search_recursive(arr, x, 0, len(arr) - 1)
    end = time.time()
    return end - start

n_values = [10, 100, 1000, 10000, 100000, 1000000]
time_values = [measure_time(n) for n in n_values]

print(n_values)
print(time_values)

plt.plot(n_values, time_values, marker="o")
plt.xscale('log')
plt.xlabel("Number of elements (log scale)")
plt.ylabel("Time taken (seconds)")
plt.title("Recursive Binary Search Performance")
plt.show()
