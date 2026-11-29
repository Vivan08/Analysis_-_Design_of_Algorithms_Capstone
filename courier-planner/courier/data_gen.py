"""Helpers that generate reproducible test datasets (seeded random)."""
import random
from .graph import Graph
from .models import Parcel

DEPOT = "Depot"


def generate_graph(num_nodes, extra_edge_ratio=1.0, seed=42):
    """Random connected graph: a random spanning tree plus extra edges.

    Node names: Depot, N1, N2, ... Edge weights are distances in km (1-20).
    """
    rng = random.Random(seed)
    names = [DEPOT] + [f"N{i}" for i in range(1, num_nodes)]
    g = Graph()
    for i in range(1, num_nodes):                       # spanning tree => connected
        g.add_edge(names[i], names[rng.randrange(i)], rng.randint(1, 20))
    for _ in range(int(num_nodes * extra_edge_ratio)):  # extra edges for alternate paths
        a, b = rng.sample(names, 2)
        g.add_edge(a, b, rng.randint(1, 20))
    return g


def generate_parcels(count, destinations, seed=42):
    rng = random.Random(seed)
    return [
        Parcel(
            parcel_id=f"P{i:04d}",
            destination=rng.choice(destinations),
            weight=rng.randint(1, 15),
            priority=rng.randint(1, 5),
            deadline=rng.randint(1, 24),
        )
        for i in range(1, count + 1)
    ]
