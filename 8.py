from __future__ import print_function
from collections import defaultdict
import time

INF = float('inf')

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)

    def addEdge(self, u, v, w):
        self.graph[u].append((v, w))
        self.graph[v].append((u, w))

    def primMST(self):
        key = [INF] * self.V
        parent = [None] * self.V
        key[0] = 0
        mstSet = [False] * self.V

        for cout in range(self.V):
            u = self.minKey(key, mstSet)
            mstSet[u] = True
            for v, weight in self.graph[u]:
                if not mstSet[v] and key[v] > weight:
                    key[v] = weight
                    parent[v] = u

        self.printMST(parent)

    def minKey(self, key, mstSet):
        minimum = INF
        min_index = -1
        for v in range(self.V):
            if key[v] < minimum and not mstSet[v]:
                minimum = key[v]
                min_index = v
        return min_index

    def printMST(self, parent):
        print("Edge \tWeight")
        for i in range(1, self.V):
            print(parent[i], "-", i, "\t", self.getWeight(i, parent[i]))

    def getWeight(self, i, parent):
        for v, weight in self.graph[i]:
            if v == parent:
                return weight


def time_taken(graph):
    """Measure how long primMST takes and return the elapsed seconds."""
    s = time.time()
    graph.primMST()
    return time.time() - s


def main():
    g = Graph(5)
    g.addEdge(0, 1, 2)
    g.addEdge(0, 3, 6)
    g.addEdge(1, 2, 3)
    g.addEdge(1, 3, 8)
    g.addEdge(1, 4, 5)
    g.addEdge(2, 4, 7)
    g.addEdge(3, 4, 9)

    t = time_taken(g)
    print("Time taken:", t)


if (__name__ == "__main__"):
    main()
