def convergence(costs):
    best = min(costs)
    for i, c in enumerate(costs):
        if c <= best * 1.2:
            return i
    return len(costs)