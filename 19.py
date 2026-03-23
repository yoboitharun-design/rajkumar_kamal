def bellman_ford(graph, source):
    distances = {v: float('inf') for v in graph}
    distances[source] = 0
    for i in range(len(graph) - 1):
        for u in graph:
            for v, w in graph[u].items():
                if distances[u] != float('inf') and distances[u] + w < distances[v]:
                    distances[v] = distances[u] + w
    for u in graph:
        for v, w in graph[u].items():
            if distances[u] != float('inf') and distances[u] + w < distances[v]:
                print("Graph contains negative-weight cycle")
                return
    for v in graph:
        print(v, distances[v])

graph = {
    'A': {'B': 6, 'D': 1},
    'B': {'C': 5},
    'C': {'D': 5},
    'D': {},
}
bellman_ford(graph, 'A')