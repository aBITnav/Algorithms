# Visual Algorithms Handbook (C++17)

[![C++17 CI](https://github.com/eAbhiSoft/Algorithms/actions/workflows/cpp-ci.yml/badge.svg)](https://github.com/eAbhiSoft/Algorithms/actions/workflows/cpp-ci.yml)
[![License: eAbhiSoft EASL-1.0](https://img.shields.io/badge/License-eAbhiSoft_EASL--1.0-6366f1?style=flat-square)](https://eabhisoft.github.io/eAbhiSoft/license.html)

Clean, modern **C++17** implementations of core competitive-programming and systems algorithms—each paired with a **custom dark-mode animated GIF walkthrough**, intuition, step-by-step trace, complexity trade-offs, common pitfalls, and runnable examples.

> **Companion Competitive Programming Solutions:** Looking for 800+ judged solutions across Codeforces, AtCoder, LeetCode, and CodeChef? See [`aBITnav/Codeforces`](https://github.com/aBITnav/Codeforces).

---

## Visual Preview

| Segment Tree (RMQ & Update) | Bellman-Ford (Negative Edges) |
| :---: | :---: |
| ![Segment Tree](./data-structures/segment-tree/animation.gif) | ![Bellman-Ford](./graphs/bellman-ford/animation.gif) |
| **KMP Pattern Matching** | **Lowest Common Ancestor (Binary Lifting)** |
| ![KMP](./strings-and-search/kmp-pattern-matching/animation.gif) | ![LCA](./trees/lca/animation.gif) |

---

## Algorithm Index

### 1. Data Structures & Range Queries
| Algorithm | Guide + GIF | C++17 Source | Time | Space | Key Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1D Fenwick Tree (BIT)** | [Breakdown + GIF](./data-structures/fenwick-tree-1d/README.md) | [`fenwick_tree_1d.cpp`](./data-structures/fenwick-tree-1d/fenwick_tree_1d.cpp) | `O(log N)` | `O(N)` | Prefix sums & point updates with tiny constant factor |
| **2D Fenwick Tree (2D BIT)** | [Breakdown + GIF](./data-structures/fenwick-tree-2d/README.md) | [`fenwick_tree_2d.cpp`](./data-structures/fenwick-tree-2d/fenwick_tree_2d.cpp) | `O(log N log M)` | `O(N M)` | Dynamic 2D submatrix sum queries |
| **Segment Tree (RMQ)** | [Breakdown + GIF](./data-structures/segment-tree/README.md) | [`segment_tree.cpp`](./data-structures/segment-tree/segment_tree.cpp) · [`cf_339d.cpp`](./data-structures/segment-tree/examples/cf_339d.cpp) | `O(log N)` | `O(4N)` | Arbitrary associative range queries (min/max/GCD/OR/XOR) |
| **Trie (Prefix Tree)** | [Breakdown + GIF](./data-structures/trie/README.md) | [`trie.cpp`](./data-structures/trie/trie.cpp) | `O(L)` | `O(Σ · nodes)` | Prefix search & dictionary autocomplete |

### 2. Graphs & Shortest Paths
| Algorithm | Guide + GIF | C++17 Source | Time | Space | Key Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bellman-Ford** | [Breakdown + GIF](./graphs/bellman-ford/README.md) | [`bellman_ford.cpp`](./graphs/bellman-ford/bellman_ford.cpp) | `O(V · E)` | `O(V + E)` | Shortest paths with negative weights & negative cycle detection |
| **Floyd-Warshall** | [Breakdown + GIF](./graphs/floyd-warshall/README.md) | [`floyd_warshall.cpp`](./graphs/floyd-warshall/floyd_warshall.cpp) | `O(V³)` | `O(V²)` | All-pairs shortest paths on dense graphs (`V ≤ 500`) |
| **Shortest Path in a DAG** | [Breakdown + GIF](./graphs/shortest-path-dag/README.md) | [`shortest_path_dag.cpp`](./graphs/shortest-path-dag/shortest_path_dag.cpp) | `O(V + E)` | `O(V + E)` | Linear-time shortest/longest path on acyclic graphs |

### 3. Trees
| Algorithm | Guide + GIF | C++17 Source | Time | Space | Key Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tree Diameter (2-DFS)** | [Breakdown + GIF](./trees/tree-diameter/README.md) | [`tree_diameter.cpp`](./trees/tree-diameter/tree_diameter.cpp) | `O(N)` | `O(N)` | Longest simple path between any two tree nodes |
| **Binary Lifting** | [Breakdown + GIF](./trees/binary-lifting/README.md) | [`binary_lifting.cpp`](./trees/binary-lifting/binary_lifting.cpp) | `O(N log N)` / `O(log N)` | `O(N log N)` | Fast `k`-th ancestor queries on rooted trees |
| **Lowest Common Ancestor** | [Breakdown + GIF](./trees/lca/README.md) | [`lca.cpp`](./trees/lca/lca.cpp) | `O(N log N)` / `O(log N)` | `O(N log N)` | Tree path distance & ancestor queries |

### 4. Dynamic Programming
| Algorithm | Guide + GIF | C++17 Source | Time | Space | Key Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **0/1 Knapsack (1D DP)** | [Breakdown + GIF](./dynamic-programming/knapsack-01/README.md) | [`knapsack_01.cpp`](./dynamic-programming/knapsack-01/knapsack_01.cpp) | `O(N · W)` | `O(W)` | Capacity-constrained value maximization |
| **Coin Change (Combinations)** | [Breakdown + GIF](./dynamic-programming/coin-change/README.md) | [`coin_change.cpp`](./dynamic-programming/coin-change/coin_change.cpp) | `O(N · S)` | `O(S)` | Counting unordered ways to reach a target sum |
| **Longest Common Subsequence** | [Breakdown + GIF](./dynamic-programming/longest-common-subsequence/README.md) | [`lcs.cpp`](./dynamic-programming/longest-common-subsequence/lcs.cpp) | `O(M · N)` | `O(M · N)` | Diff engines, sequence alignment & DP backtracking |
| **Travelling Salesman (Held-Karp)** | [Breakdown + GIF](./dynamic-programming/travelling-salesman/README.md) | [`tsp.cpp`](./dynamic-programming/travelling-salesman/tsp.cpp) | `O(N² · 2^N)` | `O(N · 2^N)` | Exact shortest Hamiltonian cycle via bitmask DP |
| **Subset Sum (Bitmask)** | [Breakdown + GIF](./dynamic-programming/subset-sum/README.md) | [`subset_sum.cpp`](./dynamic-programming/subset-sum/subset_sum.cpp) | `O(N · 2^N)` | `O(N)` | Enumerating all subsets summing to `K` (`N ≤ 22`) |

### 5. Strings & Binary Search
| Algorithm | Guide + GIF | C++17 Source | Time | Space | Key Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **KMP Pattern Matching** | [Breakdown + GIF](./strings-and-search/kmp-pattern-matching/README.md) | [`kmp.cpp`](./strings-and-search/kmp-pattern-matching/kmp.cpp) | `O(N + M)` | `O(N + M)` | Linear-time exact substring search via prefix function `π` |
| **Matrix Median** | [Breakdown + GIF](./strings-and-search/matrix-median/README.md) | [`matrix_median.cpp`](./strings-and-search/matrix-median/matrix_median.cpp) | `O(R log C log V)` | `O(1)` | Finding exact median of a row-sorted matrix without flattening |

---

## Quick Start

### Compile & Run Any Implementation
```bash
g++ -std=c++17 -O2 -Wall -Wextra strings-and-search/kmp-pattern-matching/kmp.cpp -o kmp
printf "ababcababa\nababa\n" | ./kmp
# Output: 5
```

### Regenerate All 17 Animated GIFs
Every animation is reproducibly generated from Python (`Pillow`):
```bash
pip install pillow
python3 scripts/generate_gifs.py
```

---

## License & Copyright

[![License: eAbhiSoft EASL-1.0](https://img.shields.io/badge/License-eAbhiSoft_EASL--1.0-6366f1?style=flat-square)](https://eabhisoft.github.io/eAbhiSoft/license.html)

**Copyright © 2018–2026 [eAbhiSoft](https://eabhisoft.github.io/eAbhiSoft/) — Founded by [Abhinav Jha (`aBITnav`)](https://github.com/aBITnav)**

This project is an official artifact under the **eAbhiSoft** umbrella, licensed under the **[eAbhiSoft Public License v1.0 (`EASL-1.0`)](LICENSE)** (`LicenseRef-EASL-1.0`) — see [COPYRIGHT.md](COPYRIGHT.md), [NOTICE](NOTICE), and the [Interactive License Portal](https://eabhisoft.github.io/eAbhiSoft/license.html).
