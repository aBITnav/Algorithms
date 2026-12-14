# Travelling Salesman Problem (Held-Karp Bitmask DP)

![TSP Animation](./animation.gif)

## What It Does & Core Intuition
Given `N` cities and a pairwise cost matrix, find the minimum-cost tour starting at city `0`, visiting every other city **exactly once**, and returning to `0`.

Brute-force permutation search takes `O(N!)` (impossible past `N = 11`). **Held-Karp Bitmask DP** collapses redundant permutations that visited the *exact same subset* of cities and ended at the *same city*:
- `dp[mask][u]` = minimum cost to start at `0`, visit the exact set of cities whose bits are `1` in `mask`, and finish at city `u`.
- Transition: for every unvisited city `v` (`!(mask & (1 << v))`), relax `dp[mask | (1 << v)][v]`.
- Final answer: `min over u of (dp[(1 << N) - 1][u] + cost[u][0])`.

## Step-by-Step Walkthrough (Matches GIF)
On the 4-city distance matrix `[[0,10,15,20], [10,0,35,25], [15,35,0,30], [20,25,30,0]]`:
1. Start: `dp[0001][0] = 0`.
2. Visit `1`: `dp[0011][1] = 10`.
3. Visit `3`: `dp[1011][3] = 10 + 25 = 35`.
4. Visit `2`: `dp[1111][2] = 35 + 30 = 65`.
5. Close tour back to `0` (`+15`) → **Minimum Tour Cost = `80`** (`0 → 1 → 3 → 2 → 0`).

## Complexity & Trade-offs
| Approach | Time | Max Practical `N` |
| :--- | :---: | :---: |
| Brute-force (`next_permutation`) | `O(N!)` | `N ≤ 11` |
| **Held-Karp Bitmask DP (this repo)** | **`O(N² · 2^N)`** | **`N ≤ 20`** |

For `N = 20`, Held-Karp cuts work from `2.4 × 10¹⁸` operations down to `~4 × 10⁸`—a **6-billion-fold speedup**!

## Common Pitfalls
- **Single-city edge case (`N = 1`):** Handle `n == 1` returning `0`.
- **Memory for `N = 20`:** `2²⁰ × 20 × 8 bytes ≈ 168 MB`; watch memory limits on tight online judges.

## Compile & Run
```bash
g++ -std=c++17 -O2 tsp.cpp -o tsp
printf "4\n0 10 15 20\n10 0 35 25\n15 35 0 30\n20 25 30 0\n" | ./tsp
# Output: 80
```

## Practice Problems
- [CSES — Hamiltonian Flights](https://cses.fi/problemset/task/1690)
- [LeetCode 943 — Find the Shortest Superstring](https://leetcode.com/problems/find-the-shortest-superstring/)
