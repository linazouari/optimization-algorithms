"""
utils.py — Shared utility functions for TSP and Knapsack
"""

import math
import time
from typing import List, Tuple

City = Tuple[float, float]
Tour = List[int]
Sol  = List[int]


def euclidean(a: City, b: City) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def tour_length(tour: Tour, cities: List[City]) -> float:
    n = len(tour)
    return sum(euclidean(cities[tour[i]], cities[tour[(i+1) % n]])
               for i in range(n))


def two_opt_swap(tour: Tour, i: int, k: int) -> Tour:
    """Reverse the segment tour[i..k]."""
    return tour[:i] + tour[i:k+1][::-1] + tour[k+1:]


def ks_value(sol: Sol, values: List[int]) -> int:
    return sum(v for v, s in zip(values, sol) if s)


def ks_weight(sol: Sol, weights: List[int]) -> int:
    return sum(w for w, s in zip(weights, sol) if s)


def ks_fitness(sol: Sol, values: List[int], weights: List[int], capacity: int) -> int:
    """Return value if feasible, else -1."""
    return ks_value(sol, values) if ks_weight(sol, weights) <= capacity else -1


def ks_repair(sol: Sol, values: List[int], weights: List[int], capacity: int) -> Sol:
    """Drop random items until weight fits capacity."""
    import random
    sol = sol[:]
    while ks_weight(sol, weights) > capacity:
        ones = [i for i, s in enumerate(sol) if s]
        if not ones:
            break
        sol[random.choice(ones)] = 0
    return sol


def timeit(fn, *args, **kwargs):
    t0 = time.perf_counter()
    result = fn(*args, **kwargs)
    ms = (time.perf_counter() - t0) * 1000
    return result, ms


def print_table(title: str, headers: list, rows: list):
    col_w = [max(len(str(h)), max(len(str(r[i])) for r in rows))
             for i, h in enumerate(headers)]
    sep = "+-" + "-+-".join("-" * w for w in col_w) + "-+"
    fmt = "| " + " | ".join(f"{{:<{w}}}" for w in col_w) + " |"
    print(f"\n{'='*60}")
    print(f"  {title}")
    print('='*60)
    print(sep)
    print(fmt.format(*headers))
    print(sep)
    for row in rows:
        print(fmt.format(*row))
    print(sep)
