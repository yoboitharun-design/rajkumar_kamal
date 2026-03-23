import time
import matplotlib.pyplot as plt

def linear_search(arr, x):
    for i in range(len(arr)):
        if arr[i] == x:
            return i
    return -1

def measure_time(n):
    arr = [i for i in range(n)]
    start_time = time.time()
    linear_search(arr, n + 1)  # searching for element not in list
    return time.time() - start_time

def time_taken(arr, x):
    start_time = time.time()
    linear_search(arr, x)
    return time.time() - start_time

if __name__ == "__main__":   # corrected from "main"
    n_values = [10, 100, 10000, 100000, 1000000]
    times = [measure_time(n) for n in n_values]  # corrected function name

    print(n_values)
    print(times)

    arr = [i for i in range(1000000)]
    x = 999999
    print(f"time taken to find {x} in arr using linear search: {time_taken(arr, x)} seconds")

    plt.plot(n_values, times, marker="o")
    plt.xlabel("n - number of elements in list")
    plt.ylabel("time taken (in seconds)")
    plt.title("Linear Search Performance")
    plt.show()