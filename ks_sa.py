"""
ks_sa.py — Simulated Annealing for 0/1 Knapsack
"""

import math
import random
from typing import List, Tuple
from utils import Sol, ks_value, ks_fitness, ks_repair


# ─────────────────────────────────────────────────────────────
#  5. Simulated Annealing
# ─────────────────────────────────────────────────────────────
def simulated_annealing(
    values: List[int],
    weights: List[int],
    capacity: int,
    T0: float = 50.0,
    cooling: float = 0.99,
    max_iter: int = 4000,
    seed: int = 55
) -> Tuple[Sol, int, int]:
    """
    Neighbourhood : flip one random bit.
    Infeasible solutions are rejected outright (hard constraint).
    Acceptance    : always accept improvements;
                    accept worse solution with prob = exp(delta/T).
    Cooling       : geometric schedule T = T * cooling each step.

    T0       : initial temperature
    cooling  : cooling rate  (0 < cooling < 1)
    max_iter : total iterations
    """
    rng = random.Random(seed)
    n   = len(values)

    # Random feasible starting solution
    sol = [rng.randint(0, 1) for _ in range(n)]
    sol = ks_repair(sol, values, weights, capacity)

    current_val           = ks_value(sol, values)
    best_sol, best_val    = sol[:], current_val
    T                     = T0

    for _ in range(max_iter):
        i           = rng.randint(0, n - 1)
        neighbor    = sol[:]
        neighbor[i] = 1 - neighbor[i]

        f = ks_fitness(neighbor, values, weights, capacity)
        if f < 0:           # infeasible — skip
            T *= cooling
            continue

        delta = f - current_val

        # Metropolis criterion
        if delta > 0 or rng.random() < math.exp(delta / T):
            sol         = neighbor
            current_val = f

        if current_val > best_val:
            best_sol = sol[:]
            best_val = current_val

        T *= cooling

    return best_sol, best_val, max_iter
