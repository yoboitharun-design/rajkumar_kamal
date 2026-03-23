import time

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None
    print("matplotlib not available; plotting will be skipped.")

def quick_sort(arr, start, end):
    if start < end:
        pivot = partition(arr, start, end)
        quick_sort(arr, start, pivot - 1)
        quick_sort(arr, pivot + 1, end)

def partition(arr, start, end):
    # choose middle element as pivot to prevent worst-case on reversed input
    mid = (start + end) // 2
    arr[mid], arr[end] = arr[end], arr[mid]
    pivot = arr[end]
    i = start - 1
    for j in range(start, end):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[end] = arr[end], arr[i + 1]
    return i + 1

def time_quick_sort(n):
    arr = [i for i in range(n, 0, -1)]
    start_time = time.time()
    quick_sort(arr, 0, n - 1)
    return time.time() - start_time

n_values = [100, 200, 500, 1000, 2000, 5000, 10000]
times = []

for n in n_values:
    times.append(time_quick_sort(n))

print(n_values)
print(times)

if plt:
    plt.plot(n_values, times, marker='o', label="Quick Sort")
    plt.xlabel("Number of elements (n)")
    plt.ylabel("Time taken (s)")
    plt.title("Quick Sort Performance")
    plt.legend()
    plt.show()
else:
    print("Plotting skipped due to missing matplotlib.")