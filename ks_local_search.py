"""
ks_local_search.py — Local Search algorithms for 0/1 Knapsack
  3. First Improvement  (bit-flip: accept first improving flip)
  4. Best Improvement   (bit-flip: accept best flip in full scan)
"""

from typing import List, Tuple
from utils import Sol, ks_value, ks_weight, ks_fitness


def _greedy_init(values, weights, capacity) -> Sol:
    """Build initial feasible solution by greedy ratio sort."""
    n = len(values)
    sol = [0] * n
    for i in sorted(range(n), key=lambda i: values[i]/weights[i], reverse=True):
        if ks_weight(sol, weights) + weights[i] <= capacity:
            sol[i] = 1
    return sol


# ─────────────────────────────────────────────────────────────
#  3. Local Search — First Improvement
# ─────────────────────────────────────────────────────────────
def first_improvement(
    values: List[int],
    weights: List[int],
    capacity: int
) -> Tuple[Sol, int, int]:
    """
    Neighbourhood : flip one bit (include/exclude one item).
    Strategy      : accept the FIRST neighbour that strictly
                    improves the objective value, then restart.
    - Time complexity: O(n) per iteration
    """
    sol         = _greedy_init(values, weights, capacity)
    current_val = ks_value(sol, values)
    iterations  = 0
    improved    = True

    while improved:
        improved = False
        iterations += 1
        for i in range(len(sol)):
            neighbor    = sol[:]
            neighbor[i] = 1 - neighbor[i]
            f = ks_fitness(neighbor, values, weights, capacity)
            if f > current_val:
                sol         = neighbor
                current_val = f
                improved    = True
                break               # <-- first improvement: restart

    return sol, current_val, iterations


# ─────────────────────────────────────────────────────────────
#  4. Local Search — Best Improvement
# ─────────────────────────────────────────────────────────────
def best_improvement(
    values: List[int],
    weights: List[int],
    capacity: int
) -> Tuple[Sol, int, int]:
    """
    Neighbourhood : flip one bit (include/exclude one item).
    Strategy      : scan ALL neighbours each iteration,
                    apply only the BEST improving flip found.
    - Time complexity: O(n) per iteration
    """
    sol         = _greedy_init(values, weights, capacity)
    current_val = ks_value(sol, values)
    iterations  = 0
    improved    = True

    while improved:
        improved      = False
        iterations   += 1
        best_neighbor = sol
        best_val      = current_val

        for i in range(len(sol)):
            neighbor    = sol[:]
            neighbor[i] = 1 - neighbor[i]
            f = ks_fitness(neighbor, values, weights, capacity)
            if f > best_val:
                best_val      = f
                best_neighbor = neighbor
                improved      = True    # keep scanning

        if improved:
            sol         = best_neighbor
            current_val = best_val

    return sol, current_val, iterations
