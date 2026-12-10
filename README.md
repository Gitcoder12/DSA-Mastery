# DSA-Mastery

An implementation-first map of data structures and algorithms: foundations, interview patterns, production techniques, and current research.

## Start
1. Read ALGORITHM_CATALOG.md.
2. Implement one algorithm from scratch.
3. Complete a matching lab in PRACTICAL_LABS.md.
4. Record correctness, complexity, benchmarks, and real-world use.

## Learning tracks
- Foundations: complexity, arrays, strings, lists, stacks, queues, hashing.
- Structures: trees, heaps, tries, union-find, range-query structures.
- Core algorithms: sorting, searching, graphs, greedy, dynamic programming, backtracking.
- Advanced: string indexes, geometry, randomized, approximation, and streaming algorithms.
- Research: algorithms with predictions, learned indexes, graph learning, graph transformers, streaming optimization.

## Quality rules
Every implementation must include constraints, edge cases, tests, complexity, and a runnable example. Benchmarks must identify the baseline and environment. Label methods Established, Production technique, Research/experimental, or Theory. A paper is not automatically production-ready.

## Run it (Windows PowerShell 5.1)

```powershell
.\go.ps1 help
.\go.ps1 setup
.\go.ps1 run
.\go.ps1 test
.\go.ps1 check
```

The runner uses Python's standard library; no third-party packages are required for the starter labs. You can also run the cross-platform entry point with `python go.py help`, `python go.py run`, `python go.py test`, or `python go.py check`.

## Command reference
- help — show the learning tracks and catalogue.
- setup — install the selected lab's dependencies.
- run — run the selected algorithm or lab.
- test — run correctness and edge-case tests.
- check — run configured formatting and static checks.

See COMMANDS.md for the command contract. This repository currently contains the catalogue and lab plan; do not claim executable commands until launchers and tests have been added.
