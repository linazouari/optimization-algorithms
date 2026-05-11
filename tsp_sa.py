"""
tsp_sa.py — Simulated Annealing for TSP
"""

import math
import random
from typing import List, Tuple
from utils import City, Tour, tour_length, two_opt_swap


# ─────────────────────────────────────────────────────────────
#  5. Simulated Annealing
# ─────────────────────────────────────────────────────────────
def simulated_annealing(
    cities: List[City],
    T0: float = 100.0,
    cooling: float = 0.995,
    max_iter: int = 6000,
    seed: int = 99
) -> Tuple[Tour, float, int]:
    """
    Neighbourhood : random 2-opt swap each iteration.
    Acceptance    : always accept improvements;
                    accept worse solution with prob = exp(-delta/T).
    Cooling       : geometric schedule T = T * cooling each step.

    T0       : initial temperature
    cooling  : cooling rate  (0 < cooling < 1)
    max_iter : total number of iterations
    """
    rng = random.Random(seed)
    n   = len(cities)

    tour        = list(range(n))
    current_len = tour_length(tour, cities)
    best_tour   = tour[:]
    best_len    = current_len
    T           = T0

    for iteration in range(max_iter):
        i = rng.randint(1, n - 2)
        k = rng.randint(1, n - 2)
        if i == k:
            T *= cooling
            continue

        new_tour = two_opt_swap(tour, min(i, k), max(i, k))
        new_len  = tour_length(new_tour, cities)
        delta    = new_len - current_len

        # Metropolis acceptance criterion
        if delta < 0 or rng.random() < math.exp(-delta / T):
            tour        = new_tour
            current_len = new_len

        if current_len < best_len:
            best_tour = tour[:]
            best_len  = current_len

        T *= cooling

    return best_tour, best_len, max_iter
