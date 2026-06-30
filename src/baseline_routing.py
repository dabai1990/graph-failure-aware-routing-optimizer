import numpy as np

def shortest_path_cost(graph):
    n = len(graph)
    total = 0

    for s in range(n):
        dist = [1e9]*n
        dist[s] = 0
        visited = set()

        for _ in range(n):
            u = -1
            for i in range(n):
                if i not in visited and (u == -1 or dist[i] < dist[u]):
                    u = i
            if u == -1:
                break
            visited.add(u)

            for v in range(n):
                if graph[u][v]:
                    dist[v] = min(dist[v], dist[u] + 1)

        total += sum([d for d in dist if d < 1e9])

    return total