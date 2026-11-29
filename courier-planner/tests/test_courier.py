"""Correctness tests. Run:  python -m unittest discover -s tests -v"""
import itertools
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from courier.data_gen import DEPOT, generate_graph, generate_parcels
from courier.graph import Graph, dijkstra, reconstruct_path
from courier.knapsack import knapsack
from courier.models import Parcel
from courier.route import nearest_neighbor_route
from courier.sorting import insertion_sort, merge_sort


class TestSorting(unittest.TestCase):
    def test_matches_builtin(self):
        parcels = generate_parcels(200, ["A", "B"], seed=5)
        key = lambda p: (p.deadline, -p.priority)
        expected = [p.parcel_id for p in sorted(parcels, key=key)]
        self.assertEqual([p.parcel_id for p in merge_sort(parcels)], expected)
        self.assertEqual([p.parcel_id for p in insertion_sort(parcels)], expected)

    def test_empty_and_single(self):
        self.assertEqual(merge_sort([]), [])
        p = Parcel("P1", "A", 1, 1, 1)
        self.assertEqual(merge_sort([p]), [p])


class TestKnapsack(unittest.TestCase):
    def test_matches_brute_force(self):
        parcels = generate_parcels(10, ["A"], seed=9)
        cap = 30
        best = 0
        for r in range(len(parcels) + 1):
            for combo in itertools.combinations(parcels, r):
                if sum(p.weight for p in combo) <= cap:
                    best = max(best, sum(p.value for p in combo))
        selected, value, weight, _ = knapsack(parcels, cap)
        self.assertEqual(value, best)
        self.assertLessEqual(weight, cap)
        self.assertEqual(sum(p.value for p in selected), value)


class TestGraph(unittest.TestCase):
    def test_dijkstra_known(self):
        g = Graph()
        g.add_edge("A", "B", 4)
        g.add_edge("A", "C", 1)
        g.add_edge("C", "B", 2)
        g.add_edge("B", "D", 5)
        dist, prev = dijkstra(g, "A")
        self.assertEqual(dist["B"], 3)
        self.assertEqual(dist["D"], 8)
        self.assertEqual(reconstruct_path(prev, "D"), ["A", "C", "B", "D"])

    def test_route_visits_all_and_returns(self):
        g = generate_graph(20, seed=1)
        stops = ["N3", "N7", "N12", "N15"]
        order, path, total = nearest_neighbor_route(g, DEPOT, stops)
        self.assertEqual(set(order), set(stops))
        self.assertEqual(path[0], DEPOT)
        self.assertEqual(path[-1], DEPOT)
        self.assertGreater(total, 0)


if __name__ == "__main__":
    unittest.main()
