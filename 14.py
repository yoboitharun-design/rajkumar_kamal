import numpy as np
import time

def tsp_dp(graph, n):
    dp = np.ones((1 << n, n)) * np.inf
    dp[1][0] = 0
    for mask in range(1, 1 << n):
        for i in range(n):
            if not (mask & (1 << i)):
                continue
            for j in range(n):
                if i == j or not (mask & (1 << j)):
                    continue
                dp[mask][i] = min(dp[mask][i], dp[mask ^ (1 << i)][j] + graph[j][i])
    return min([dp[(1 << n) - 1][i] + graph[i][0] for i in range(n)])

def tsp_nn(graph, n):
    visited = [0] * n
    visited[0] = 1
    curr = 0
    ans = 0
    for _ in range(n - 1):
        next_city = -1
        for j in range(n):
            if visited[j] == 0 and (next_city == -1 or graph[curr][j] < graph[curr][next_city]):
                next_city = j
        ans += graph[curr][next_city]
        curr = next_city
        visited[curr] = 1
    ans += graph[curr][0]
    return ans

def tsp_error(graph, n):
    opt = tsp_dp(graph, n)
    approx = tsp_nn(graph, n)
    return (approx - opt) / opt * 100

def time_taken(graph, n):
    start = time.time()
    tsp_dp(graph, n)
    end = time.time()
    return end - start

n = 4
graph = np.array([
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
])

print("Optimal Solution:", tsp_dp(graph, n))
print("Approximation:", tsp_nn(graph, n))
print("Error:", tsp_error(graph, n), "%")
print("Time taken:", time_taken(graph, n), "seconds")