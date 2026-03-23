import time

class Graph:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.adj_list = [[] for _ in range(num_vertices)]
    
    def add_edge(self, v, w):
        self.adj_list[v].append(w)
        self.adj_list[w].append(v)

    def dfs_util(self, vertex, visited):
        visited[vertex] = True
        print(vertex, end=" ")

        for v in self.adj_list[vertex]:
            if not visited[v]:
                self.dfs_util(v, visited)

    def dfs(self, vertex, visited):
        self.dfs_util(vertex, visited)

    def time_taken(self, vertex):
        print("time of my program:")
        start = time.time()
        visited = [False] * self.num_vertices
        self.dfs(vertex, visited)
        end = time.time()
        return end - start

if __name__ == "__main__":
    g = Graph(4)
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 2)
    g.add_edge(2, 0)
    g.add_edge(2, 3)
    g.add_edge(3, 3)

    print("Following is depth first traversal starting from vertex 2:")
    time_taken = g.time_taken(2)
    print(f"\nTime taken: {time_taken:.6f} seconds")