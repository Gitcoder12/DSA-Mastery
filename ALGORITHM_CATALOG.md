# DSA Algorithm Catalogue

Coverage map. Each entry states what to learn and where it is useful. Implementations should live in topic-specific folders.

Maturity: **Established** = standard method; **Production technique** = widely used engineering method; **Research/experimental** = active research; **Theory** = theoretical model or guarantee.

## Core structures
| Topic | Real-world application |
|---|---|
| Big-O and amortized analysis | Choosing structures under load |
| Dynamic arrays | Language lists and buffers |
| Linked lists | LRU cache internals |
| Stacks, queues, deques | Parsing, task queues, BFS |
| Hash tables | Dictionaries, caches, symbol tables |
| Binary/d-ary heaps | Schedulers, top-k, shortest paths |
| Union-find | Connectivity and Kruskal's MST |
| Tries and compressed tries | Autocomplete and routing prefixes |
| Bloom and Cuckoo filters | Avoiding unnecessary storage lookups |

## Trees and range queries
| Structure | Real-world application |
|---|---|
| BST, AVL, Red-Black trees | Ordered maps and sets |
| B-tree / B+ tree | Database and filesystem indexes |
| Segment tree | Range aggregates and analytics |
| Fenwick tree | Dynamic prefix sums |
| Interval tree | Calendar overlap queries |
| Sparse table | Static range-minimum queries |
| Merkle tree | Integrity proofs and content-addressed systems |

## Sorting and searching
| Algorithm | Real-world application |
|---|---|
| Linear/binary search, lower/upper bound | Lookup and range queries |
| Merge sort | Stable and external sorting |
| Quicksort / introsort | General-purpose in-memory sorting |
| Heapsort | In-place sorting with worst-case bound |
| Counting / radix sort | Fixed-width keys |
| TimSort | Partially ordered real-world data |
| Quickselect | Median and top-k selection |
| External merge sort | Data larger than RAM |

## Graph algorithms
| Algorithm | Real-world application |
|---|---|
| BFS / DFS | Reachability and dependency traversal |
| Topological sort | Build systems and task dependencies |
| Dijkstra | Non-negative shortest routes |
| Bellman-Ford | Shortest paths with negative edges |
| Floyd-Warshall | All-pairs paths on small dense graphs |
| A* | Maps and game pathfinding |
| Kruskal / Prim | Low-cost network design |
| Strongly connected components | Dependency-cycle analysis |
| Max-flow / min-cut | Network capacity and matching |
| PageRank | Link analysis and ranking |

## Greedy, dynamic programming, and search
| Algorithm / pattern | Real-world application |
|---|---|
| Interval scheduling | Room and resource allocation |
| Huffman coding | Lossless compression |
| Knapsack | Budget and capacity optimization |
| LIS / LCS / edit distance | Sequence analysis and diff tools |
| Matrix-chain optimization | Computation-order selection |
| Coin change | Minimum-cost composition |
| Backtracking / branch and bound | Constraint solving and planning |
| Meet-in-the-middle | Exact search on moderate inputs |

## Strings, geometry, numerical
| Algorithm | Real-world application |
|---|---|
| KMP / Z algorithm | Linear-time pattern matching |
| Rabin-Karp | Rolling-hash search |
| Aho-Corasick | Multi-keyword scanning and moderation |
| Suffix array / LCP | Text indexing |
| Convex hull | GIS and robot motion boundaries |
| Line sweep | Event overlap and geometry |
| FFT / NTT | Fast convolution and signal processing |

## Randomized, approximation, streaming
| Algorithm | Real-world application |
|---|---|
| Reservoir sampling | Uniform samples from unknown-length streams |
| Count-Min Sketch | Approximate frequency tracking |
| HyperLogLog | Approximate unique-user counting |
| Locality-sensitive hashing | Approximate nearest-neighbour search |
| Randomized quicksort / treaps | Expected-efficient sorting and indexing |
| Approximation algorithms | Scheduling and hard optimization |
| Online algorithms | Decisions without future knowledge |
| Submodular maximization | Coverage and resource selection |

## Emerging research watch
| Direction | Core idea | Potential application | Maturity |
|---|---|---|---|
| Algorithms with predictions | Use advice while retaining robustness guarantees | Caching, scheduling, online decisions | Research/experimental |
| Learned indexes | Learn key-to-storage-position mappings | Read-heavy database indexes | Research/experimental; workload-sensitive |
| Graph Transformers / graph structure learning | Learn graph relationships and structure | Molecules, fraud, recommendations, knowledge graphs | Research/experimental |
| Neural algorithm selection | Predict a suitable solver or heuristic | SAT, routing, optimization | Research/experimental |
| Streaming submodular optimization | Select valuable items under stream constraints | Sensor selection and coverage | Research/experimental |
| Adaptive data structures | Adapt layout/policy to observed workloads | Search and memory systems | Research/experimental |

## Required record for every algorithm
Problem and constraints; explanation; implementation; unit and edge-case tests; time/space complexity; runnable example; real application; benchmark where meaningful. Research entries also need paper title, authors, venue/year, stable URL/DOI, baseline, and reproduction notes.
