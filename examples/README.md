# Worked Algorithm Examples

This directory contains worked examples for algorithms that currently have executable reference implementations. Each guide includes:
- a small hand-worked example;
- a realistic engineering use case;
- edge cases and constraints;
- complexity and operational trade-offs;
- alternatives and a decision on whether the current implementation is sufficient.

**Scope:** the executable starter package currently implements binary search, breadth-first search (BFS), and Dijkstra. The wider catalogue is a learning roadmap, not a claim that every listed algorithm is implemented. Add a guide beside each new implementation as it is introduced.

## Guides

| Algorithm | Guide | Current implementation verdict |
|---|---|---|
| Binary search | [binary-search/README.md](algorithms/binary-search/README.md) | Keep for sorted random-access sequences; use lower/upper bound variants for range queries |
| BFS | [breadth-first-search/README.md](algorithms/breadth-first-search/README.md) | Keep for unweighted shortest paths/reachability; use 0-1 BFS or Dijkstra when edge costs differ |
| Dijkstra | [dijkstra/README.md](algorithms/dijkstra/README.md) | Keep for non-negative weights; use Bellman-Ford for negative edges and A* when a useful admissible heuristic exists |

## Required format for future guides

1. Problem and assumptions
2. Intuition in plain language
3. Worked example with state changes
4. At least two additional examples
5. Real system/application and why this algorithm fits
6. Complexity and scaling limits
7. Edge cases and tests
8. Alternatives and when they are better
9. Current implementation verdict: keep, optimize, or replace
10. Evidence required before claiming an improvement

Do not call an alternative "better" without specifying the workload and measuring correctness, runtime, and memory on equivalent inputs.
