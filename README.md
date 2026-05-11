cat > README.md << 'EOF'
# Optimization Algorithms — TSP & Knapsack

Implementation and comparison of 6 classic optimization algorithms
applied to two well-known combinatorial problems.

## Problems
- **TSP** — Travelling Salesman Problem
- **Knapsack** — 0/1 Knapsack Problem

## Algorithms (per problem)
| # | Algorithm |
|---|-----------|
| 1 | Greedy Deterministic |
| 2 | Greedy Non-Deterministic |
| 3 | Local Search — First Improvement |
| 4 | Local Search — Best Improvement |
| 5 | Simulated Annealing |
| 6 | Genetic Algorithm |

## Project Structure
├── main.py               # Entry point — runs and compares all algorithms
├── utils.py              # Shared helpers (tour_length, ks_value, timeit...)
├── tsp_greedy.py         # TSP: Greedy algorithms
├── tsp_local_search.py   # TSP: Local Search (FI & BI)
├── tsp_sa.py             # TSP: Simulated Annealing
├── tsp_genetic.py        # TSP: Genetic Algorithm
├── ks_greedy.py          # Knapsack: Greedy algorithms
├── ks_local_search.py    # Knapsack: Local Search (FI & BI)
├── ks_sa.py              # Knapsack: Simulated Annealing
└── ks_genetic.py         # Knapsack: Genetic Algorithm
Implements 6 algorithms for both TSP and 0/1 Knapsack:
- Greedy (deterministic & non-deterministic)
- Local Search (first & best improvement, 2-opt / bit-flip)
- Simulated Annealing (geometric cooling schedule)
- Genetic Algorithm (OX crossover for TSP, uniform for KS)
  
