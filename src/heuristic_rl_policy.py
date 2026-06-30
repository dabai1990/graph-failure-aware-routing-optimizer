import numpy as np

class HeuristicPolicy:
    def __init__(self, n):
        self.n = n
        self.score = np.random.rand(n, n)

    def update(self, graph):
        self.score = self.score * 0.95 + graph * 0.05

    def route_cost(self, graph):
        cost = 0
        n = self.n
        for i in range(n):
            for j in range(n):
                if graph[i][j]:
                    cost += 1.0 / (self.score[i][j] + 1e-6)
        return cost