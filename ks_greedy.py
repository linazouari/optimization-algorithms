"""
ks_greedy.py — Greedy algorithms for 0/1 Knapsack
  1. Greedy Deterministic    (sort by v/w ratio)
  2. Greedy Non-Deterministic (probabilistic selection)
"""

import random
from typing import List, Tuple
from utils import Sol, ks_value, ks_weight


# ─────────────────────────────────────────────────────────────
#  1. Greedy Deterministic
# ─────────────────────────────────────────────────────────────
def greedy_deterministic(
    values: List[int],
    weights: List[int],
    capacity: int
) -> Tuple[Sol, int]:
    """
    Sort items by value/weight ratio descending.
    Greedily include each item if it fits.
    - Deterministic: same result every run.
    - Time complexity: O(n log n)
    """
    n = len(values)
    indices = sorted(range(n),
                     key=lambda i: values[i] / weights[i],
                     reverse=True)
    sol       = [0] * n
    remaining = capacity

    for i in indices:
        if weights[i] <= remaining:
            sol[i]     = 1
            remaining -= weights[i]

    return sol, ks_value(sol, values)


# ─────────────────────────────────────────────────────────────
#  2. Greedy Non-Deterministic
# ─────────────────────────────────────────────────────────────
def greedy_nondeterministic(
    values: List[int],
    weights: List[int],
    capacity: int,
    restarts: int = 5,
    seed: int = None
) -> Tuple[Sol, int]:
    """
    Process items in random order; include each item with
    probability proportional to its value/weight ratio.
    Run `restarts` times, return the best feasible solution.
    - Time complexity: O(restarts x n)
    """
    rng = random.Random(seed)
    n = len(values)
    max_ratio = max(values[i] / weights[i] for i in range(n))
    best_sol, best_val = None, -1

    for _ in range(restarts):
        order = list(range(n))
        rng.shuffle(order)
        sol       = [0] * n
        remaining = capacity

        for i in order:
            prob = (values[i] / weights[i]) / max_ratio * 0.8 + 0.1
            if weights[i] <= remaining and rng.random() < prob:
                sol[i]     = 1
                remaining -= weights[i]

        val = ks_value(sol, values)
        if val > best_val:
            best_val = val
            best_sol = sol[:]

    return best_sol, best_val
