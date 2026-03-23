import heapq
import time

def dijkstra(graph, start):
    distances = [float('inf')] * len(graph)
    distances[start] = 0
    heap = [(0, start)]
    
    while heap:
        dist, curr = heapq.heappop(heap)
        if dist > distances[curr]:
            continue
        for neighbor, weight in graph[curr].items():
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))
    return distances

def time_taken(graph, start):
    print("Time taken by dijkstra function:")
    start_time = time.time()
    dijkstra(graph, start)
    end_time = time.time()
    return end_time - start_time

if __name__ == "__main__":
    graph = {
        0: {1: 4, 7: 8},
        1: {0: 4, 2: 8, 7: 11},
        2: {1: 8, 3: 7, 8: 2, 5: 4},
        3: {2: 7, 4: 9, 5: 14},
        4: {3: 9, 5: 10},
        5: {2: 4, 3: 14, 4: 10, 6: 2},
        6: {5: 2, 7: 1, 8: 6},
        7: {0: 8, 1: 11, 6: 1, 8: 7},
        8: {2: 2, 6: 6, 7: 7}
    }

    start = 0
    distances = dijkstra(graph, start)
    print(f"The shortest distances from vertex {start} to all other vertices are: {distances}")
    
    elapsed = time_taken(graph, start)
    print(f"Time taken by dijkstra function: {elapsed:.6f} seconds")