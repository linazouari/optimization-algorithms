"""
tsp_greedy.py — Greedy algorithms for TSP
  1. Greedy Deterministic   (Nearest Neighbor from city 0)
  2. Greedy Non-Deterministic (Randomized NN with RCL restarts)
"""

import random
from typing import List, Tuple
from utils import City, Tour, euclidean, tour_length


# ─────────────────────────────────────────────────────────────
#  1. Greedy Deterministic
# ─────────────────────────────────────────────────────────────
def greedy_deterministic(cities: List[City]) -> Tuple[Tour, float]:
    """
    Start from city 0, always move to the closest unvisited city.
    - Deterministic: same result every run.
    - Time complexity: O(n^2)
    """
    n = len(cities)
    visited = [False] * n
    tour = [0]
    visited[0] = True

    for _ in range(1, n):
        current = tour[-1]
        best_city, best_dist = -1, float('inf')

        for j in range(n):
            if not visited[j]:
                d = euclidean(cities[current], cities[j])
                if d < best_dist:
                    best_dist = d
                    best_city = j

        tour.append(best_city)
        visited[best_city] = True

    return tour, tour_length(tour, cities)


# ─────────────────────────────────────────────────────────────
#  2. Greedy Non-Deterministic
# ─────────────────────────────────────────────────────────────
def greedy_nondeterministic(
    cities: List[City],
    alpha: float = 0.3,
    restarts: int = 5,
    seed: int = None
) -> Tuple[Tour, float]:
    """
    At each step, pick randomly from the best alpha-fraction of
    unvisited cities (Restricted Candidate List — RCL).
    Run `restarts` times from random starts, return best.

    alpha    : fraction of candidates in RCL (0 < alpha <= 1)
    restarts : number of random restarts
    - Time complexity: O(restarts x n^2)
    """
    rng = random.Random(seed)
    n = len(cities)
    best_tour, best_len = None, float('inf')

    for _ in range(restarts):
        start = rng.randint(0, n - 1)
        visited = [False] * n
        tour = [start]
        visited[start] = True

        for _ in range(1, n):
            current = tour[-1]
            candidates = sorted(
                [(euclidean(cities[current], cities[j]), j)
                 for j in range(n) if not visited[j]]
            )
            rcl_size = max(1, int(len(candidates) * alpha))
            _, chosen = rng.choice(candidates[:rcl_size])
            tour.append(chosen)
            visited[chosen] = True

        length = tour_length(tour, cities)
        if length < best_len:
            best_len = length
            best_tour = tour[:]

    return best_tour, best_len
