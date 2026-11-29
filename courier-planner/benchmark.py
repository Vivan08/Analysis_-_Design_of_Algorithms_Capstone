"""Phase 4: Performance testing - runtime of every major step vs input size.

Run:  python benchmark.py
Outputs: results/runtime.csv and results/runtime_chart.png
"""
import csv
import os
import time

from courier.data_gen import DEPOT, generate_graph, generate_parcels
from courier.graph import dijkstra
from courier.knapsack import knapsack
from courier.route import nearest_neighbor_route
from courier.sorting import insertion_sort, merge_sort

os.makedirs("results", exist_ok=True)


def timed(fn, *args, repeat=3):
    """Best-of-N runtime in milliseconds."""
    best = float("inf")
    for _ in range(repeat):
        t = time.perf_counter()
        fn(*args)
        best = min(best, time.perf_counter() - t)
    return best * 1000


def main():
    rows = []   # (step, input_size, ms)

    print("Sorting (n parcels)")
    for n in [100, 500, 1000, 2000, 4000]:
        parcels = generate_parcels(n, ["N1", "N2", "N3"], seed=1)
        t_m = timed(merge_sort, parcels)
        t_i = timed(insertion_sort, parcels)
        rows += [("Merge Sort", n, t_m), ("Insertion Sort", n, t_i)]
        print(f"  n={n:<5} merge={t_m:9.2f} ms   insertion={t_i:10.2f} ms")

    print("Knapsack DP (n parcels, capacity = 5n kg)")
    for n in [50, 100, 200, 400]:
        parcels = generate_parcels(n, ["N1", "N2", "N3"], seed=2)
        t = timed(knapsack, parcels, 5 * n, repeat=2)
        rows.append(("Knapsack DP", n, t))
        print(f"  n={n:<5} capacity={5*n:<5} {t:9.2f} ms")

    print("Dijkstra (V nodes)")
    for v in [100, 500, 1000, 5000]:
        g = generate_graph(v, seed=3)
        t = timed(dijkstra, g, DEPOT)
        rows.append(("Dijkstra", v, t))
        print(f"  V={v:<5} {t:9.2f} ms")

    print("Nearest-Neighbor TSP (k stops on a 500-node graph)")
    g = generate_graph(500, seed=4)
    dests = [n for n in g.nodes if n != DEPOT]
    for k in [10, 25, 50, 100]:
        stops = dests[:k]
        t = timed(nearest_neighbor_route, g, DEPOT, stops, repeat=2)
        rows.append(("Nearest-Neighbor TSP", k, t))
        print(f"  k={k:<5} {t:9.2f} ms")

    with open("results/runtime.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["step", "input_size", "runtime_ms"])
        w.writerows([(s, n, round(t, 4)) for s, n, t in rows])
    print("\nSaved results/runtime.csv")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed - skipping chart (pip install matplotlib)")
        return

    steps = list(dict.fromkeys(s for s, _, _ in rows))
    fig, axes = plt.subplots(1, 4, figsize=(18, 4))
    groups = [["Merge Sort", "Insertion Sort"], ["Knapsack DP"], ["Dijkstra"], ["Nearest-Neighbor TSP"]]
    xlabels = ["parcels (n)", "parcels (n)", "graph nodes (V)", "delivery stops (k)"]
    for ax, grp, xl in zip(axes, groups, xlabels):
        for s in grp:
            pts = [(n, t) for st, n, t in rows if st == s]
            ax.plot(*zip(*pts), marker="o", label=s)
        ax.set_xlabel(xl)
        ax.set_ylabel("runtime (ms)")
        ax.set_title(" vs ".join(grp))
        ax.grid(alpha=0.3)
        ax.legend()
    plt.tight_layout()
    plt.savefig("results/runtime_chart.png", dpi=150)
    print("Saved results/runtime_chart.png")


if __name__ == "__main__":
    main()
