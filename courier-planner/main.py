"""Intelligent Courier Planning System - demo (Phases 1-3 pipeline).

Run:  python main.py
"""
from courier.data_gen import DEPOT, generate_graph, generate_parcels
from courier.sorting import merge_sort
from courier.knapsack import knapsack
from courier.route import nearest_neighbor_route

VEHICLE_CAPACITY = 50      # kg
NUM_NODES = 12
NUM_PARCELS = 15


def main():
    graph = generate_graph(NUM_NODES, seed=7)
    destinations = [n for n in graph.nodes if n != DEPOT]
    parcels = generate_parcels(NUM_PARCELS, destinations, seed=7)

    print("=" * 70)
    print("STEP 1: Input parcels")
    print("=" * 70)
    for p in parcels:
        print(f"  {p.parcel_id}  dest={p.destination:<4} weight={p.weight:>2}kg "
              f"priority={p.priority} deadline={p.deadline:>2}h value={p.value}")

    print("\n" + "=" * 70)
    print("STEP 2a: Parcels sorted by deadline, then priority (Merge Sort)")
    print("=" * 70)
    sorted_parcels = merge_sort(parcels)
    for p in sorted_parcels:
        print(f"  {p.parcel_id}  deadline={p.deadline:>2}h priority={p.priority} weight={p.weight}kg")

    print("\n" + "=" * 70)
    print(f"STEP 2b: Packing plan (0/1 Knapsack DP, capacity={VEHICLE_CAPACITY}kg)")
    print("=" * 70)
    selected, value, weight, _ = knapsack(sorted_parcels, VEHICLE_CAPACITY)
    for p in selected:
        print(f"  {p.parcel_id}  dest={p.destination:<4} weight={p.weight:>2}kg value={p.value}")
    print(f"  -> {len(selected)} parcels, total weight {weight}/{VEHICLE_CAPACITY}kg, total value {value}")

    print("\n" + "=" * 70)
    print("STEP 3: Route (Dijkstra + Nearest-Neighbor TSP)")
    print("=" * 70)
    stops = [p.destination for p in selected]
    order, full_path, total = nearest_neighbor_route(graph, DEPOT, stops)
    print("  Stop order :", " -> ".join([DEPOT] + order + [DEPOT]))
    print("  Full path  :", " -> ".join(full_path))
    print(f"  Total route length: {total} km")


if __name__ == "__main__":
    main()
