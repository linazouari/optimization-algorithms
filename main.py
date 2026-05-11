"""
main.py — Run and compare all algorithms on TSP and Knapsack
"""

import random
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from utils import (tour_length, ks_value, ks_weight, timeit, print_table)

from tsp_greedy      import greedy_deterministic     as tsp_gd
from tsp_greedy      import greedy_nondeterministic  as tsp_gnd
from tsp_local_search import first_improvement       as tsp_fi
from tsp_local_search import best_improvement        as tsp_bi
from tsp_sa          import simulated_annealing      as tsp_sa
from tsp_genetic     import genetic_algorithm        as tsp_ga

from ks_greedy       import greedy_deterministic     as ks_gd
from ks_greedy       import greedy_nondeterministic  as ks_gnd
from ks_local_search import first_improvement        as ks_fi
from ks_local_search import best_improvement         as ks_bi
from ks_sa           import simulated_annealing      as ks_sa
from ks_genetic      import genetic_algorithm        as ks_ga


# ─────────────────────────────────────────────────────────────
#  Instance generators
# ─────────────────────────────────────────────────────────────
def generate_tsp(n: int, seed: int = 42):
    rng = random.Random(seed)
    return [(rng.uniform(0, 100), rng.uniform(0, 100)) for _ in range(n)]

def generate_ks(n: int, seed: int = 42):
    rng = random.Random(seed)
    values   = [rng.randint(1, 30) for _ in range(n)]
    weights  = [rng.randint(1, 20) for _ in range(n)]
    capacity = n * 5
    return values, weights, capacity


# ─────────────────────────────────────────────────────────────
#  TSP Benchmark
# ─────────────────────────────────────────────────────────────
def run_tsp(n: int = 12, seed: int = 42):
    cities = generate_tsp(n, seed)
    print(f"\n[TSP] {n} cities  |  seed={seed}")

    algos = [
        ("Greedy Det.",         lambda: tsp_gd(cities)  + (n,)),
        ("Greedy Non-Det.",     lambda: tsp_gnd(cities) + (5,)),
        ("Local Search FI",     lambda: tsp_fi(cities)),
        ("Local Search BI",     lambda: tsp_bi(cities)),
        ("Simulated Annealing", lambda: tsp_sa(cities)),
        ("Genetic Algorithm",   lambda: tsp_ga(cities)),
    ]

    results = []
    for name, fn in algos:
        (tour, dist, iters), ms = timeit(fn)
        results.append((name, dist, iters, ms))

    best_dist = min(r[1] for r in results)
    rows = []
    for name, dist, iters, ms in results:
        quality = f"{100 - (dist - best_dist) / best_dist * 100:.1f}%"
        rows.append((name, f"{dist:.3f}", str(iters), f"{ms:.2f} ms", quality))

    print_table("TSP Comparison", ["Algorithm", "Distance", "Iters", "Time", "Quality"], rows)


# ─────────────────────────────────────────────────────────────
#  Knapsack Benchmark
# ─────────────────────────────────────────────────────────────
def run_ks(n: int = 14, seed: int = 42):
    values, weights, capacity = generate_ks(n, seed)
    print(f"\n[Knapsack] {n} items  |  capacity={capacity}  |  seed={seed}")

    algos = [
        ("Greedy Det.",         lambda: ks_gd(values, weights, capacity)  + (n,)),
        ("Greedy Non-Det.",     lambda: ks_gnd(values, weights, capacity) + (5,)),
        ("Local Search FI",     lambda: ks_fi(values, weights, capacity)),
        ("Local Search BI",     lambda: ks_bi(values, weights, capacity)),
        ("Simulated Annealing", lambda: ks_sa(values, weights, capacity)),
        ("Genetic Algorithm",   lambda: ks_ga(values, weights, capacity)),
    ]

    results = []
    for name, fn in algos:
        (sol, val, *_), ms = timeit(fn)
        wt = ks_weight(sol, weights)
        results.append((name, val, wt, ms))

    best_val = max(r[1] for r in results)
    rows = []
    for name, val, wt, ms in results:
        quality = f"{val / best_val * 100:.1f}%"
        rows.append((name, str(val), f"{wt}/{capacity}", f"{ms:.2f} ms", quality))

    print_table("Knapsack Comparison", ["Algorithm", "Value", "Weight", "Time", "Quality"], rows)


# ─────────────────────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    run_tsp(n=12, seed=42)
    run_ks(n=14,  seed=42)
