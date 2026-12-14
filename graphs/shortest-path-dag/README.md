# Shortest Path in a Directed Acyclic Graph (DAG)

![DAG Shortest Path Animation](./animation.gif)

## What It Does & Core Intuition
When a weighted directed graph has **no cycles (a DAG)**, we can find single-source shortest paths in **linear `O(V + E)` time**—faster than Dijkstra and even supporting **negative edge weights**!

**Why it works:**
1. Run **Topological Sort** (DFS post-order reversed) so every edge `u → v` points strictly left-to-right (`pos[u] < pos[v]`).
2. Sweep through the topological order once and relax every outgoing edge of `u`. Because all incoming edges to `u` have already been processed before we reach `u`, `dist[u]` is guaranteed to be final—no priority queue needed!

## Step-by-Step Walkthrough (Matches GIF)
1. Topological sort yields `[0, 1, 2, 3, 4]`.
2. Process `0`: `dist[1] = 2`, `dist[2] = 6`.
3. Process `1`: `dist[2]` improves `6 → 5`; `dist[3] = 9`.
4. Process `2`: `dist[3]` improves `9 → 6`.
5. Process `3`: `dist[4] = 8`. Every edge is relaxed **exactly once**.

## Complexity & Trade-offs
- **Time:** `O(V + E)` (optimal!)
- **Space:** `O(V + E)`
- **Longest Path in a DAG:** Simply negate weights (or replace `min` with `max` and init to `-INF`)—something NP-hard on general graphs becomes linear on DAGs!

## Common Pitfalls (Bug Fixed From Original!)
- Always guard `if (dist[u] == INF) continue;` before relaxing outgoing edges of `u` (especially when negative edges exist).
- Make sure topological DFS starts from every unvisited node `0..n-1`, not only from node `0`, so unreachable subgraphs don't corrupt ordering.

## Compile & Run
```bash
g++ -std=c++17 -O2 shortest_path_dag.cpp -o dagsp
printf "5 6\n0 1 2\n0 2 6\n1 2 3\n1 3 7\n2 3 1\n3 4 2\n" | ./dagsp
# Output: 0 2 5 6 8
```

## Practice Problems
- [CSES — Longest Flight Route](https://cses.fi/problemset/task/1680)
- [LeetCode 2050 — Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/)
