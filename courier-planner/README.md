# Intelligent Courier Planning System

A Python prototype that, given parcels and a road graph, produces an **ordered delivery route**
and an **optimised packing plan**. It integrates sorting, dynamic programming, graph algorithms
and an approximation algorithm.

> Status: Phases 1-4 complete (design, prioritisation + packing, routing, performance testing).

## Project structure
```
courier-planner/
├── courier/
│   ├── models.py      # Parcel data model
│   ├── sorting.py     # Merge Sort (+ Insertion Sort baseline)
│   ├── knapsack.py    # 0/1 Knapsack DP
│   ├── graph.py       # Graph + Dijkstra
│   ├── route.py       # Nearest-Neighbor TSP approximation
│   └── data_gen.py    # Seeded random graph / parcel generators
├── docs/DESIGN.md     # Phase 1 design document
├── tests/             # Unit tests
├── results/           # Phase 4 runtime CSV + chart
├── main.py            # Demo of the full pipeline
└── benchmark.py       # Phase 4 performance testing
```

## How to run
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows   (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt # only needed for the benchmark chart

python main.py                                  # run the demo
python -m unittest discover -s tests -v         # run tests
python benchmark.py                             # Phase 4 timings + chart
```

## Phase summary
| Phase | What was done | Where |
|-------|---------------|-------|
| 1 | Problem design, data model, graph format, algorithm plan | `docs/DESIGN.md`, `courier/models.py` |
| 2 | Merge Sort by deadline/priority; 0/1 Knapsack DP for packing | `courier/sorting.py`, `courier/knapsack.py` |
| 3 | Graph, Dijkstra, Nearest-Neighbor TSP route | `courier/graph.py`, `courier/route.py` |
| 4 | Runtime tests on small and large inputs + optimisation notes | `benchmark.py`, `results/` |

## Phase 4: Performance results
Measured on the author's machine (best of 3 runs). Full data: `results/runtime.csv`; chart: `results/runtime_chart.png`.

![Runtime chart](results/runtime_chart.png)

| Step | Small input | Large input | Observation |
|------|-------------|-------------|-------------|
| Merge Sort | n=100: 0.18 ms | n=4000: 8.10 ms | Grows ~ n log n |
| Insertion Sort (baseline) | n=100: 0.39 ms | n=4000: 468.71 ms | Grows ~ n², 58x slower than Merge Sort at n=4000 |
| Knapsack DP | n=50: 2.69 ms | n=400: 205.87 ms | Grows with n x capacity (quadratic here) |
| Dijkstra | V=100: 0.06 ms | V=5000: 5.55 ms | Near-linear thanks to the min-heap |
| Nearest-Neighbor TSP | k=10: 4.18 ms | k=100: 38.98 ms | Linear in the number of stops (one Dijkstra per stop) |

### Optimisation suggestions for future work
1. **Knapsack:** use a 1-D DP array (O(W) memory instead of O(n*W)), and scale weights to reduce table width.
2. **TSP:** improve the nearest-neighbor tour with **2-opt** local search, or use Christofides for a 1.5x guarantee.
3. **Dijkstra:** stop early when all needed stops are settled, or use A* when coordinates are known.
4. **Repeated Dijkstra:** precompute an all-pairs distance matrix for the stops once (already cached per run).
5. **Sorting:** for very large n, switch to Python's built-in Timsort (also stable, implemented in C).
6. **Multiple vehicles:** run knapsack repeatedly on the remaining parcels to plan several trips.

## Sample output
Run `python main.py` to see the sorted parcels, selected packing plan and final route.

<!-- Phase 5 (to add later): screenshots, final explanation and demonstration. -->
