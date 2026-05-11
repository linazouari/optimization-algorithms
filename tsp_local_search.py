"""
tsp_local_search.py — Local Search algorithms for TSP
  3. First Improvement  (2-opt: accept first improving swap)
  4. Best Improvement   (2-opt: accept best swap in full scan)
"""

from typing import List, Tuple
from utils import City, Tour, tour_length, two_opt_swap


# ─────────────────────────────────────────────────────────────
#  3. Local Search — First Improvement
# ─────────────────────────────────────────────────────────────
def first_improvement(cities: List[City]) -> Tuple[Tour, float, int]:
    """
    Neighbourhood : all 2-opt swaps.
    Strategy      : accept the FIRST swap that improves the tour,
                    then restart the scan from the beginning.
    Stops when a full pass finds no improvement.
    - Time complexity: O(n^2) per iteration
    """
    n = len(cities)
    tour = list(range(n))
    current_len = tour_length(tour, cities)
    iterations = 0
    improved = True

    while improved:
        improved = False
        iterations += 1
        for i in range(1, n - 1):
            for k in range(i + 1, n):
                new_tour = two_opt_swap(tour, i, k)
                new_len  = tour_length(new_tour, cities)
                if new_len < current_len - 1e-10:
                    tour = new_tour
                    current_len = new_len
                    improved = True
                    break           # <-- first improvement: restart
            if improved:
                break

    return tour, current_len, iterations


# ─────────────────────────────────────────────────────────────
#  4. Local Search — Best Improvement
# ─────────────────────────────────────────────────────────────
def best_improvement(cities: List[City]) -> Tuple[Tour, float, int]:
    """
    Neighbourhood : all 2-opt swaps.
    Strategy      : scan ALL neighbours each iteration,
                    apply only the BEST improving swap found.
    Fewer iterations but heavier per iteration vs First Improvement.
    - Time complexity: O(n^2) per iteration
    """
    n = len(cities)
    tour = list(range(n))
    current_len = tour_length(tour, cities)
    iterations = 0
    improved = True

    while improved:
        improved = False
        iterations += 1
        best_tour = tour
        best_len  = current_len

        for i in range(1, n - 1):
            for k in range(i + 1, n):
                new_tour = two_opt_swap(tour, i, k)
                new_len  = tour_length(new_tour, cities)
                if new_len < best_len - 1e-10:
                    best_len  = new_len
                    best_tour = new_tour
                    improved  = True    # keep scanning for even better

        if improved:
            tour = best_tour
            current_len = best_len

    return tour, current_len, iterations
