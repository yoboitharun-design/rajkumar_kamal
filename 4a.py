import random
import time
import matplotlib.pyplot as plt

def insertion_sort(arr):
    for i in range(1, len(arr)):
        j = i - 1
        while j >= 0 and arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            j -= 1

n_values = [10, 100, 1000, 10000]
times = []

for n in n_values:
    arr = [random.randint(0, 1000) for _ in range(n)]  # fixed typo
    start_time = time.time()
    insertion_sort(arr)
    end_time = time.time()
    elapsed_time = end_time - start_time
    times.append(elapsed_time)
    print("n={} : {} seconds".format(n, elapsed_time))  # safer than f-string

plt.plot(n_values, times, marker="o")
plt.xlabel("n")
plt.ylabel("time (seconds)")
plt.title("Insertion Sort Performance")
plt.show()