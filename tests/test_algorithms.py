import unittest
from dsa_mastery.algorithms import binary_search, breadth_first_search, dijkstra


class AlgorithmTests(unittest.TestCase):
    def test_binary_search(self):
        self.assertEqual(binary_search([1, 3, 5, 7], 5), 2)
        self.assertEqual(binary_search([], 5), -1)
        self.assertEqual(binary_search([1, 3, 5], 2), -1)

    def test_bfs(self):
        graph = {1: [2, 3], 2: [4], 3: [], 4: []}
        self.assertEqual(breadth_first_search(graph, 1), [1, 2, 3, 4])
        self.assertEqual(breadth_first_search(graph, 9), [])

    def test_dijkstra(self):
        graph = {"A": [("B", 4), ("C", 1)], "B": [("D", 1)], "C": [("B", 2)], "D": []}
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": 3, "C": 1, "D": 4})

    def test_dijkstra_rejects_negative_weight(self):
        with self.assertRaises(ValueError):
            dijkstra({"A": [("B", -1)], "B": []}, "A")


if __name__ == "__main__":
    unittest.main()
