# Dijkstra's Shortest-Path Algorithm

**Status:** Established  
**Current verdict:** Keep for non-negative edge weights. Reject negative weights; choose another algorithm when the problem violates that precondition.

## What problem does it solve?

Find shortest distances from one source in a weighted graph where every edge weight is non-negative. A min-priority queue always expands the currently cheapest known route.

The current implementation uses Python's `heapq` and lazy deletion: outdated heap entries are skipped when popped.

## Example 1 — delivery routes

Edges: A→B (4), A→C (1), C→B (2), B→D (1), C→D (7).

- Start: A=0; others=∞.
- Visit C at cost 1; improve B to 3 and D to 8.
- Visit B at cost 3; improve D to 4.
- Final distances: A=0, C=1, B=3, D=4.

The direct A→B edge costs 4, but A→C→B costs 3.

## Example 2 — cloud network latency

Treat routers/services as vertices and measured non-negative link latency as edge weights. Dijkstra finds the minimum-sum latency route from one source. This is not necessarily the route with the lowest tail latency under congestion; live routing needs current measurements and operational constraints.

## Example 3 — unreachable service

If a vertex is in the graph but disconnected, its distance remains infinity. A caller must handle that explicitly rather than trying to use infinity as a real route cost.

## Example 4 — negative edge

A graph containing an edge of weight -2 violates Dijkstra's assumption. The current implementation raises `ValueError` when it encounters a negative edge. This fail-fast behavior is intentional; do not remove it to make the algorithm "accept more inputs".

## Complexity and limits

For an adjacency list and binary heap, typical bound is O((V + E) log V); memory is O(V + E) for graph plus distance/heap state. Actual behavior depends on graph density and duplicate heap entries.

The current implementation returns distances, not predecessor paths. It also assumes graph nodes are mutually orderable when equal-distance heap entries require tuple tie-breaking; arbitrary mixed Python node types may raise `TypeError`.

## Alternatives: can we do better?

| Situation | Better fit |
|---|---|
| All edges equal | BFS; O(V + E) |
| Weights are only 0 and 1 | 0-1 BFS; O(V + E) |
| Negative edges, no reachable negative cycle | Bellman-Ford |
| Many sources / all-pairs on a small dense graph | Floyd-Warshall may be simpler |
| Single target and a valid admissible heuristic | A* can explore fewer nodes |
| Very dense graph | Array-based O(V²) Dijkstra can beat heap overhead in some workloads |

## Is the current implementation safe for now?

**Algorithmically yes, within the non-negative-weight contract, but the API needs hardening before broader use.** Add validation for malformed edges and non-numeric weights, support arbitrary node labels with a stable heap tie-break counter, define whether neighbors absent from the initial mapping are allowed, and test zero-weight edges, disconnected nodes, equal-cost alternatives, negative edges, and large graphs.

Do not replace Dijkstra until benchmarks on representative graph shapes show a better choice. Keep correctness tests identical across alternatives.

## Runnable example

```python
from dsa_mastery.algorithms import dijkstra

graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("D", 1)],
    "C": [("B", 2), ("D", 7)],
    "D": [],
}
print(dijkstra(graph, "A"))
# {'A': 0, 'B': 3, 'C': 1, 'D': 4}
```
