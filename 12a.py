import random
import time
import matplotlib.pyplot as plt

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]
        merge_sort(L)
        merge_sort(R)
        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
    return arr

def time_taken(arr):
    start_time = time.time()
    merge_sort(arr)
    return time.time() - start_time

def plot_graph(n_values, merge_sort_times):
    plt.plot(n_values, merge_sort_times, label="Merge sort")
    plt.xlabel("Number of elements in the list (n)")
    plt.ylabel("Time taken (in seconds)")
    plt.title("Merge sort")
    plt.legend()
    plt.show()

if __name__ == "__main__":
    n_values = [100, 1000, 5000, 10000, 50000, 100000]
    merge_sort_times = [time_taken([random.randint(0, 100) for i in range(n)]) for n in n_values]
    print(n_values)
    print(merge_sort_times)
    plot_graph(n_values, merge_sort_times)