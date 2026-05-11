"""
tsp_genetic.py — Genetic Algorithm for TSP
"""

import random
from typing import List, Tuple
from utils import City, Tour, tour_length


# ─────────────────────────────────────────────────────────────
#  6. Genetic Algorithm
# ─────────────────────────────────────────────────────────────
def genetic_algorithm(
    cities: List[City],
    pop_size: int = 40,
    generations: int = 250,
    elite_size: int = 12,
    mutation_rate: float = 0.15,
    seed: int = 77
) -> Tuple[Tour, float, int]:
    """
    Representation : permutation of city indices.
    Crossover      : Order Crossover (OX).
    Mutation       : swap two random positions.
    Selection      : elitism — top elite_size survive unchanged.

    pop_size      : number of individuals in population
    generations   : number of generations to evolve
    elite_size    : number of best individuals kept each generation
    mutation_rate : probability of mutation per offspring
    """
    rng = random.Random(seed)
    n   = len(cities)

    # ── helpers ──────────────────────────────────────────────
    def random_tour() -> Tour:
        t = list(range(n))
        rng.shuffle(t)
        return t

    def ox_crossover(p1: Tour, p2: Tour) -> Tour:
        """Order Crossover: copy a slice from p1, fill rest from p2."""
        s = rng.randint(0, n - 2)
        e = rng.randint(s + 1, n - 1)
        child = [-1] * n
        child[s:e] = p1[s:e]
        ptr = 0
        for gene in p2:
            if gene not in child:
                while child[ptr] != -1:
                    ptr += 1
                child[ptr] = gene
        return child

    def mutate(tour: Tour) -> Tour:
        t = tour[:]
        if rng.random() < mutation_rate:
            a, b = rng.sample(range(n), 2)
            t[a], t[b] = t[b], t[a]
        return t

    # ── main loop ────────────────────────────────────────────
    population          = [random_tour() for _ in range(pop_size)]
    best_tour, best_len = None, float('inf')

    for gen in range(generations):
        population.sort(key=lambda t: tour_length(t, cities))

        if tour_length(population[0], cities) < best_len:
            best_tour = population[0][:]
            best_len  = tour_length(best_tour, cities)

        elites   = population[:elite_size]
        children = []
        while len(children) < pop_size - elite_size:
            p1, p2 = rng.choices(elites, k=2)
            children.append(mutate(ox_crossover(p1, p2)))

        population = elites + children

    return best_tour, best_len, generations
