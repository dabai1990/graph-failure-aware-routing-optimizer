import numpy as np

def generate_graph(n=20, p=0.2):
    g = (np.random.rand(n, n) < p).astype(int)
    np.fill_diagonal(g, 0)
    return g