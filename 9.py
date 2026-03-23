import time
import matplotlib.pyplot as plt

def floydWarshall(graph):
    V = len(graph)
    dist = [row[:] for row in graph]
    for k in range(V):
        for i in range(V):
            for j in range(V):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    return dist

def time_taken(graph):
    print("time of my program")
    s = time.time()
    floydWarshall(graph)
    return time.time() - s

graph = [
    [0, 5, 99999, 99999],
    [50, 0, 15, 5],
    [30, 99999, 0, 99999],
    [15, 99999, 5, 0]
]

print(floydWarshall(graph))
print(time_taken(graph))