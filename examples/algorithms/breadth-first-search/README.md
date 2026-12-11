# Breadth-First Search (BFS)

**Status:** Established  
**Current verdict:** Keep for unweighted reachability and shortest paths. It is not the right shortest-path algorithm when edges have different costs.

## What problem does it solve?

BFS explores a graph layer by layer. It visits every node one edge farther from the start before moving to the next distance layer.

The current implementation accepts an adjacency mapping and returns nodes in traversal order. It marks a node seen when enqueuing it, preventing duplicate queue entries.

## Example 1 — social network degrees

Edges: A–B, A–C, B–D, C–E. Starting at A:

- Layer 0: A
- Layer 1: B, C
- Layer 2: D, E

BFS order is one valid ordering such as `A, B, C, D, E`. It finds minimum number of connections from A in an unweighted network.

## Example 2 — maze with equal-cost moves

Each move costs one step. BFS explores all cells one step away, then two steps away, and so on. The first time it reaches the exit, the path has the fewest moves. To reconstruct the actual path, store a `parent[child] = current` mapping; the current function returns only visit order.

## Example 3 — dependency reachability

Starting from a package, BFS can discover all packages reachable through dependency edges. It is useful for impact analysis ("what can this component affect?"). For build ordering, use topological sorting instead: reachability and valid ordering are different problems.

## Example 4 — disconnected graph

If node Z is not reachable from A, BFS starting at A never visits Z. The current implementation returns only reachable nodes. If the start key is absent from the graph, it returns an empty list.

## Complexity and limits

- Time: O(V + E) for adjacency-list representation.
- Space: O(V) for visited set and queue.
- The graph must fit in memory for this implementation.
- Neighbor iteration order affects traversal order, but not reachability.

## Alternatives: can we do better?

| Requirement | Better fit |
|---|---|
| Unweighted shortest path | BFS |
| Weighted non-negative edges | Dijkstra |
| Edge weights only 0 or 1 | 0-1 BFS using a deque |
| Negative edge weights | Bellman-Ford (with negative-cycle handling) |
| Explore deeply with low frontier memory | DFS, but not shortest path |
| Very large implicit state space with a good heuristic | A* or bidirectional search, after validating heuristic/termination assumptions |

## Is the current implementation safe for now?

**Yes for traversal order/reachability on a finite in-memory graph.** It does not return distances or a path, and it assumes adjacency values are iterable. For production graph APIs, add optional parent/distance output, deterministic neighbor ordering if reproducible traces matter, input validation, and tests for cycles, self-loops, duplicate edges, disconnected nodes, and absent starts.

## Runnable example

```python
from dsa_mastery.algorithms import breadth_first_search

graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["E"],
    "D": [],
    "E": [],
}
print(breadth_first_search(graph, "A"))
# ['A', 'B', 'C', 'D', 'E']
```
