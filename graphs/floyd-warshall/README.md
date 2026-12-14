# Floyd-Warshall (All-Pairs Shortest Path)

![Floyd-Warshall Animation](./animation.gif)

## What It Does & Core Intuition
**Floyd-Warshall** computes the shortest path between **every pair of vertices `(i, j)`** in just 3 nested loops using Dynamic Programming over allowed intermediate vertices:

> `dp[k][i][j]` = shortest path from `i` to `j` whose intermediate vertices belong only to `{0, 1, ..., k}`.

For each pivot `k`, either the best `i → j` path avoids `k`, or it routes through `k`:
```cpp
dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
```
Because updating row/col `k` never changes `dist[i][k]` or `dist[k][j]` (assuming no negative self-cycles), the 3D DP collapses cleanly into a single in-place `V × V` matrix.

## Step-by-Step Walkthrough (Matches GIF)
1. Start with direct edge weights (`INF` where no edge exists).
2. `k = 0`: paths routing through `0` unlock `(2→1) = 8`, `(3→1) = 5`, `(1→3) = 15`.
3. `k = 1`: routing through `1` unlocks `(0→2) = 5` and `(3→2) = 7`.
4. `k = 2`: routing through `2` tightens `(1→3)` from `15 → 3` and `(0→3)` from `7 → 6`.
5. `k = 3`: routing through `3` finalizes `(1→0) = 5` and `(2→0) = 3`.

## Complexity & Trade-offs
- **Time:** `O(V³)` (practical up to `V ≈ 400–500`)
- **Space:** `O(V²)`
- **Bonus check:** After completion, `dist[i][i] < 0` for any `i` immediately detects a negative cycle!

## Common Pitfalls
- **Loop order MUST have `k` outermost!** Putting `i, j` outside `k` breaks the DP invariant and produces wrong answers.
- **Overflow guard:** Check `dist[i][k] != INF && dist[k][j] != INF` before adding, especially with negative edges.

## Compile & Run
```bash
g++ -std=c++17 -O2 floyd_warshall.cpp -o fw
printf "4\n0 3 -1 7\n8 0 2 -1\n5 -1 0 1\n2 -1 -1 0\n" | ./fw
```

## Practice Problems
- [CSES — Shortest Routes II](https://cses.fi/problemset/task/1672)
- [LeetCode 1334 — Find the City With the Smallest Number of Neighbors](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)
