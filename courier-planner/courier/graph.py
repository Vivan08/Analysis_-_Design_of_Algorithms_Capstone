"""Phase 3: Customer graph and Dijkstra's shortest path algorithm."""
import heapq


class Graph:
    """Undirected weighted graph stored as an adjacency list."""

    def __init__(self):
        self.adj = {}

    def add_edge(self, u, v, weight):
        self.adj.setdefault(u, []).append((v, weight))
        self.adj.setdefault(v, []).append((u, weight))

    @property
    def nodes(self):
        return list(self.adj)


def dijkstra(graph, source):
    """Shortest distances from source to all nodes. O((V + E) log V).

    Returns (dist, prev). Use reconstruct_path() to rebuild a path.
    """
    dist = {node: float("inf") for node in graph.adj}
    prev = {node: None for node in graph.adj}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                      # stale heap entry
        for v, w in graph.adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def reconstruct_path(prev, target):
    """Build the node list from the source to target using the prev map."""
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path
