# Phase 1: Courier Problem Design and Planning

## 1. Problem statement
A courier starts at a **Depot** with a list of parcels. The vehicle can carry only a limited
weight. The system must decide (a) which parcels to deliver first, (b) which parcels to load
into the vehicle, and (c) in what order to visit the delivery points so that the trip is short.

## 2. Parcel attributes
| Attribute   | Type   | Meaning                                   |
|-------------|--------|-------------------------------------------|
| parcel_id   | str    | Unique id (P0001, P0002, ...)             |
| destination | str    | Node in the city graph                    |
| weight      | int kg | Used as the knapsack weight               |
| priority    | 1-5    | 5 = most urgent                           |
| deadline    | hours  | Time left to deliver                      |

Knapsack **value** = `priority * 10 + max(0, 24 - deadline)` (urgent parcels are worth more).

## 3. Delivery points / graph format
- Undirected weighted graph, stored as an **adjacency list** (`dict: node -> [(neighbour, km)]`).
- Nodes: `Depot`, `N1`, `N2`, ... Edge weight = road distance in km (1-20).
- Generated randomly (seeded) as a spanning tree plus extra edges, so the graph is always connected.

## 4. Algorithms and where they are used
| Step | Algorithm | Why | Complexity |
|------|-----------|-----|------------|
| Prioritise parcels | **Merge Sort** (by deadline, then priority) | Stable, guaranteed O(n log n) | O(n log n) |
| Choose parcels to load | **0/1 Knapsack (DP)** | Exact optimum for capacity-limited loading | O(n * W) |
| Distances between points | **Dijkstra** (min-heap) | Shortest paths on weighted graph | O((V+E) log V) |
| Visiting order | **Nearest-Neighbor TSP** (approximation) | TSP is NP-hard; fast heuristic | O(k (V+E) log V) |

## 5. Pipeline (how the pieces work together)
```
Parcels --> Merge Sort --> Knapsack DP --> selected parcels --> their destinations
                                                                       |
City graph ----------------> Dijkstra (shortest paths) <---------------+
                                    |
                          Nearest-Neighbor TSP
                                    |
                    Final route + total length (km)
```

## 6. Assumptions
- Single vehicle, single trip, round trip starting and ending at the Depot.
- Weights are integers (required for the DP table).
- Graph is connected and undirected.
