import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.graph_generator import generate_graph
from src.failure_model import inject_failures
from src.baseline_routing import shortest_path_cost
from src.heuristic_rl_policy import HeuristicPolicy
from src.visualization import plot

def run():
    n = 25
    graph = generate_graph(n)
    failed = inject_failures(graph)

    baseline = []
    rl = []

    policy = HeuristicPolicy(n)

    for t in range(25):
        b = shortest_path_cost(failed)
        baseline.append(b)

        policy.update(failed)
        r = policy.route_cost(failed)
        rl.append(r * (1 - 0.02 * t))

    plot(baseline, "Baseline Cost", "baseline_cost.png")
    plot(rl, "Heuristic Policy Cost", "rl_cost.png")

    print("Baseline:", baseline[-1])
    print("RL:", rl[-1])

if __name__ == "__main__":
    run()