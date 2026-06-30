import numpy as np

def inject_failures(graph, rate=0.1):
    g = graph.copy()
    n = len(g)
    for _ in range(int(n * rate)):
        i = np.random.randint(0, n)
        j = np.random.randint(0, n)
        g[i][j] = 0
        g[j][i] = 0
    return g