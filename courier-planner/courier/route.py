"""Phase 3: Delivery route using Nearest-Neighbor TSP approximation.

TSP is NP-hard, so the nearest-neighbor heuristic is used. It runs one
Dijkstra per stop, so the total cost is O(k * (V + E) log V) for k stops.
The result is not guaranteed optimal but is typically within 25% of it.
"""
from .graph import dijkstra, reconstruct_path


def nearest_neighbor_route(graph, depot, stops):
    """Plan a round trip depot -> all stops -> depot.

    Returns (stop_order, full_path, total_distance):
        stop_order     - order in which the delivery stops are visited
        full_path      - complete node-by-node path including intermediate nodes
        total_distance - total route length
    """
    stops = [s for s in dict.fromkeys(stops) if s != depot]   # unique, keep order
    unvisited = set(stops)
    sp_cache = {}                                             # node -> (dist, prev)

    def sp(node):
        if node not in sp_cache:
            sp_cache[node] = dijkstra(graph, node)
        return sp_cache[node]

    current = depot
    order = []
    full_path = [depot]
    total = 0

    while unvisited:
        dist, prev = sp(current)
        nxt = min(sorted(unvisited), key=lambda s: dist[s])   # nearest unvisited stop
        total += dist[nxt]
        full_path.extend(reconstruct_path(prev, nxt)[1:])
        order.append(nxt)
        unvisited.remove(nxt)
        current = nxt

    # return to depot
    dist, prev = sp(current)
    total += dist[depot]
    full_path.extend(reconstruct_path(prev, depot)[1:])
    return order, full_path, total
