# Bellman-Ford Shortest Path

![Bellman-Ford Animation](./animation.gif)

## What It Does & Core Intuition
**Bellman-Ford** computes single-source shortest paths in directed graphs that may contain **negative edge weights**—and detects **negative-weight cycles**.

**Key Invariant:** Any simple shortest path in a `V`-vertex graph has at most `V - 1` edges. After pass `k` of relaxing every edge `(u, v, w)`, `dist[v]` is guaranteed to be at most the length of any shortest path from `src` to `v` using `≤ k` edges.
- Therefore, after `V - 1` passes, all shortest distances are final.
- If a **`V`-th pass** can still relax any edge, a **negative-weight cycle** is reachable from `src`!

## Step-by-Step Walkthrough (Matches GIF)
Graph with edges `(0→1, 4)`, `(0→2, 5)`, `(2→1, -3)`, `(1→3, 2)`, `(2→3, 6)`:
1. Start with `dist = [0, INF, INF, INF]`.
2. Pass 1 relaxes `0→1` (`dist[1]=4`), `0→2` (`dist[2]=5`), then the negative edge `2→1` drops `dist[1]` from `4 → 2`!
3. Pass 2 propagates the improved `dist[1] = 2` across `1→3` to tighten `dist[3]` from `6 → 4`.
4. Pass 3 & the `V`-th check perform zero relaxations → final shortest distances `[0, 2, 5, 4]`, no negative cycle.

## Complexity & Trade-offs
| Algorithm | Time | Handles Negative Edges? | Detects Neg Cycles? |
| :--- | :---: | :---: | :---: |
| **Bellman-Ford** | `O(V · E)` | **Yes** | **Yes** |
| Dijkstra (Binary Heap) | `O((V + E) log V)` | No | No |
| DAG Shortest Path | `O(V + E)` | Yes (acyclic only) | N/A |

## Common Pitfalls (Bug Fixed From Original!)
- **`INF + weight` overflow:** Always check `if (dist[u] != INF)` before evaluating `dist[u] + w < dist[v]`. Without this guard, an unreachable vertex with a negative outgoing edge produces `INF - 3 < INF` and falsely marks unreachable nodes!
- **Early termination:** If an entire pass makes zero updates, `break` early—often cutting runtime dramatically on sparse graphs.

## Compile & Run
```bash
g++ -std=c++17 -O2 bellman_ford.cpp -o bf
printf "4 5\n0 1 4\n0 2 5\n2 1 -3\n1 3 2\n2 3 6\n" | ./bf
# Output: 0 2 5 4
```

## Practice Problems
- [CSES — High Score](https://cses.fi/problemset/task/1673)
- [LeetCode 787 — Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/)
