# Diameter of a Tree (Two-Pass DFS)

![Tree Diameter Animation](./animation.gif)

## What It Does & Core Intuition
The **diameter** of a tree is the length of the longest simple path between any two nodes. Instead of trying all `O(N²)` pairs, we find it in just **two linear DFS traversals (`O(N)`)**:

1. **Pass 1:** Run DFS from any arbitrary node (e.g., node `1`) and find the farthest node `u`.
2. **Pass 2:** Run DFS starting from `u` and find the maximum distance `d(u, v)` — that is the diameter!

**Why does Pass 1 guarantee an endpoint?**
Suppose `(x, y)` is a true diameter and `u` is farthest from root `r`. If paths `r→u` and `x→y` meet (or via their unique connecting path in a tree), a quick exchange argument proves that either `d(u, x)` or `d(u, y)` is at least `d(x, y)`—so `u` MUST be an endpoint of some diameter!

## Step-by-Step Walkthrough (Matches GIF)
1. Pass 1 DFS from root `1`: farthest node is **`6`** (distance 4).
2. Pass 2 DFS from **`6`**: farthest node is **`3`** (and `1`), giving diameter **`4`** along `6 - 5 - 4 - 2 - 3`.

## Complexity & Trade-offs
- **Time:** `O(N)`
- **Space:** `O(N)`
- **Alternative (Tree DP):** If edges can have **negative weights**, the two-pass greedy theorem breaks—use bottom-up Tree DP tracking the two deepest subtrees at each node instead.

## Common Pitfalls
- **Forgetting to reset `dist[]` between Pass 1 and Pass 2.**
- **1-node tree:** Ensure `endpoint_u` initializes to `1` so `N = 1` cleanly outputs `0`.

## Compile & Run
```bash
g++ -std=c++17 -O2 tree_diameter.cpp -o diam
printf "7\n1 2\n2 3\n2 4\n4 5\n5 6\n4 7\n" | ./diam
# Output: 4
```

## Practice Problems
- [CSES — Tree Diameter](https://cses.fi/problemset/task/1131)
- [LeetCode 543 — Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)
