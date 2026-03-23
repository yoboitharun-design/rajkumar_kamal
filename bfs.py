import time
from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def bfs(self, s):
        visited = [False] * (max(self.graph.keys()) + 1)
        queue = []
        queue.append(s)
        visited[s] = True

        while queue:
            node = queue.pop(0)
            print(node, end=" ")

            for i in self.graph[node]:
                if not visited[i]:
                    queue.append(i)
                    visited[i] = True

    def time_taken(self, s):
        print("\nTime taken to run BFS:")
        start_time = time.time()
        self.bfs(s)
        end_time = time.time()
        return end_time - start_time


if __name__ == "__main__":
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 2)
    g.add_edge(2, 0)
    g.add_edge(2, 3)
    g.add_edge(3, 3)

    print("Following is Breadth First Traversal starting from vertex 2:")
    time_taken = g.time_taken(2)
    print("Time taken:", time_taken)