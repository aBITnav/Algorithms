# Algorithms

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A clean, portable C++17 reference collection of classic computer science algorithms and data structures, organized by topic. Every implementation uses standard C++17 headers and is verified to compile cleanly with `-Wall -Wextra -Wpedantic`.

## Repository Structure

```text
Algorithms/
├── arrays_and_search/   # Matrix binary search & subset enumeration
├── data_structures/     # Segment trees & 2D Fenwick tree
├── dp/                  # Classic dynamic programming problems
├── graphs/              # Shortest paths & travelling salesman
├── math/                # Bit manipulation techniques
├── strings/             # String matching & prefix trees
└── trees/               # Tree diameter, binary lifting & subtree DFS
```

## Algorithm Index

### Graphs

| Algorithm | File | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| Bellman-Ford Shortest Path | [`graphs/bellman_ford.cpp`](graphs/bellman_ford.cpp) | `O(V · E)` | `O(V + E)` |
| Floyd-Warshall All-Pairs Shortest Path | [`graphs/floyd_warshall.cpp`](graphs/floyd_warshall.cpp) | `O(V³)` | `O(V²)` |
| Shortest Path in a DAG (Topological Sort) | [`graphs/shortest_path_dag.cpp`](graphs/shortest_path_dag.cpp) | `O(V²)` | `O(V²)` |
| Travelling Salesman Problem (Brute-Force Permutations) | [`graphs/travelling_salesman_problem.cpp`](graphs/travelling_salesman_problem.cpp) | `O(V!)` | `O(V²)` |

### Trees

| Algorithm | File | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| Binary Lifting (`k`-th Ancestor Queries) | [`trees/binary_lifting.cpp`](trees/binary_lifting.cpp) | `O(N log N)` build, `O(log N)` query | `O(N log N)` |
| Tree Diameter (Two-Pass DFS) | [`trees/tree_diameter.cpp`](trees/tree_diameter.cpp) | `O(V)` | `O(V)` |
| Tree Subtree DFS Greedy *(CF 1336A)* | [`trees/tree_subtree_dfs.cpp`](trees/tree_subtree_dfs.cpp) | `O(V log V)` | `O(V)` |

### Dynamic Programming

| Algorithm | File | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| Coin Change / Dice Sum Ways | [`dp/coin_change.cpp`](dp/coin_change.cpp) | `O(D · S · K)` *(K = 6 faces)* | `O(D · S)` |
| 0/1 Knapsack (1D Space-Optimized) | [`dp/knapsack.cpp`](dp/knapsack.cpp) | `O(N · W)` | `O(W)` |
| Longest Common Subsequence (with Reconstruction) | [`dp/longest_common_subsequence.cpp`](dp/longest_common_subsequence.cpp) | `O(M · N)` | `O(M · N)` |

### Strings

| Algorithm | File | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| Knuth-Morris-Pratt (KMP) Prefix Function | [`strings/kmp.cpp`](strings/kmp.cpp) | `O(N)` | `O(N)` |
| Trie (Prefix Tree with Insert & Prefix Search) | [`strings/trie.cpp`](strings/trie.cpp) | `O(L)` per operation | `O(Σ · N · L)` *(Σ = 26)* |

### Arrays & Search

| Algorithm | File | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| Matrix Median (Row-Sorted Binary Search) | [`arrays_and_search/matrix_median.cpp`](arrays_and_search/matrix_median.cpp) | `O(M · log N · log(max - min))` | `O(M · N)` |
| Subset Sum Enumeration (Bitmasking) | [`arrays_and_search/subset_sum.cpp`](arrays_and_search/subset_sum.cpp) | `O(N · 2ⁿ)` | `O(N)` |

### Data Structures

| Algorithm | File | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| 2D Fenwick Tree (2D Binary Indexed Tree) | [`data_structures/fenwick_tree_2d.cpp`](data_structures/fenwick_tree_2d.cpp) | `O(log² N)` per update/query | `O(N²)` |
| Segment Tree (Range Minimum Query) | [`data_structures/segment_tree.cpp`](data_structures/segment_tree.cpp) | `O(N)` build, `O(log N)` update/query | `O(N)` |
| Segment Tree with Alternating OR/XOR *(CF 339D)* | [`data_structures/segment_tree_or_xor.cpp`](data_structures/segment_tree_or_xor.cpp) | `O(2ⁿ)` build, `O(N)` update | `O(2ⁿ)` |

### Math & Bit Manipulation

| Algorithm | File | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| Bit Manipulation — Transform `n` to `2ᵏ - 1` *(CF 1152B)* | [`math/bit_manipulation.cpp`](math/bit_manipulation.cpp) | `O(log² N)` | `O(log N)` |

## Building Locally

Compile any individual file with a C++17 compiler (`g++` or `clang++`):

```bash
g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic graphs/floyd_warshall.cpp -o floyd_warshall
./floyd_warshall
```

Or syntax-check every implementation in the repository at once:

```bash
find . -name '*.cpp' -print0 | xargs -0 -n1 g++ -std=c++17 -Wall -Wextra -Wpedantic -fsyntax-only
```

## License

This project is licensed under the [MIT License](LICENSE).
