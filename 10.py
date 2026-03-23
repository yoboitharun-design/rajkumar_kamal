import time
import matplotlib.pyplot as plt

def transitiveClosure(graph):
    V = len(graph)
    reach = [row[:] for row in graph]
    for k in range(V):
        for i in range(V):
            for j in range(V):
                reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
    return reach

def time_taken(graph):
    print("Time taken to compute transitive closure:")
    start = time.time()
    transitiveClosure(graph)
    end = time.time()
    return end - start

graph = [
    [1, 1, 0, 1],
    [0, 1, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
]

print(transitiveClosure(graph))
print(time_taken(graph))