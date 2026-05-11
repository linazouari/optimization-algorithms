"""
ks_genetic.py — Genetic Algorithm for 0/1 Knapsack
"""

import random
from typing import List, Tuple
from utils import Sol, ks_value, ks_repair


# ─────────────────────────────────────────────────────────────
#  6. Genetic Algorithm
# ─────────────────────────────────────────────────────────────
def genetic_algorithm(
    values: List[int],
    weights: List[int],
    capacity: int,
    pop_size: int = 30,
    generations: int = 200,
    elite_size: int = 8,
    mutation_rate: float = 0.1,
    seed: int = 33
) -> Tuple[Sol, int, int]:
    """
    Representation : binary string (0 = exclude, 1 = include).
    Crossover      : uniform crossover (each gene chosen randomly).
    Mutation       : flip one random bit.
    Repair         : drop random items until solution is feasible.
    Selection      : elitism — top elite_size survive unchanged.

    pop_size      : number of individuals in population
    generations   : number of generations to evolve
    elite_size    : number of best individuals kept each generation
    mutation_rate : probability of mutation per offspring
    """
    rng = random.Random(seed)
    n   = len(values)

    # ── helpers ──────────────────────────────────────────────
    def random_sol() -> Sol:
        s = [rng.randint(0, 1) for _ in range(n)]
        return ks_repair(s, values, weights, capacity)

    def uniform_crossover(p1: Sol, p2: Sol) -> Sol:
        return [p1[i] if rng.random() < 0.5 else p2[i] for i in range(n)]

    def mutate(sol: Sol) -> Sol:
        s = sol[:]
        if rng.random() < mutation_rate:
            i    = rng.randint(0, n - 1)
            s[i] = 1 - s[i]
        return ks_repair(s, values, weights, capacity)

    # ── main loop ────────────────────────────────────────────
    population          = [random_sol() for _ in range(pop_size)]
    best_sol, best_val  = None, -1

    for gen in range(generations):
        population.sort(key=lambda s: ks_value(s, values), reverse=True)

        val = ks_value(population[0], values)
        if val > best_val:
            best_val = val
            best_sol = population[0][:]

        elites   = population[:elite_size]
        children = []
        while len(children) < pop_size - elite_size:
            p1, p2 = rng.choices(elites, k=2)
            children.append(mutate(uniform_crossover(p1, p2)))

        population = elites + children

    return best_sol, best_val, generations
