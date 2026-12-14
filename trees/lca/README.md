# Lowest Common Ancestor (LCA via Binary Lifting)

![LCA Animation](./animation.gif)

## What It Does & Core Intuition
The **Lowest Common Ancestor** of nodes `u` and `v` in a rooted tree is the deepest node that is an ancestor of both. Using a [Binary Lifting](../binary-lifting/README.md) table `up[u][j]` plus node `depth[]`, any LCA query runs in **`O(log N)`** in two clean phases:

1. **Equalize depths:** Lift the deeper node up by `depth[u] - depth[v]` using binary jumps. If `u == v`, we're done!
2. **Lift together safely:** Iterate `j` from `LOG - 1` down to `0`. Whenever `up[u][j] != up[v][j]`, lift BOTH `u` and `v` by `2^j`. Why `!=`? Because jumping only when ancestors still *differ* guarantees both pointers stop **exactly one edge below their LCA**!
3. Return `up[u][0]`.

## Step-by-Step Walkthrough (Matches GIF)
Query `LCA(u = 10, v = 9)`:
1. `depth[10] = 4`, `depth[9] = 3` → lift `u = 10` by `1` to node `7`.
2. Now both are at depth `3`. Jumping `2¹ = 2` would make `up[7][1] == up[9][1] == 2` (same!), so we skip `j = 1`.
3. At `j = 0`, `up[7][0] = 4 != up[9][0] = 5` → lift `7 → 4` and `9 → 5`.
4. Return parent `up[4][0] = 2` → **`LCA(10, 9) = 2`**.

## Complexity & Trade-offs
| Method | Preprocess | Query | Notes |
| :--- | :---: | :---: | :--- |
| **Binary Lifting (this repo)** | `O(N log N)` | `O(log N)` | Simplest to code; also supports path aggregates |
| Euler Tour + Sparse Table | `O(N log N)` | **`O(1)`** | Fastest when answering millions of pure LCA queries |
| Heavy-Light Decomposition | `O(N)` | `O(log N)` | Best when combined with path updates |

## Common Pitfalls
- **Checking `if (u == v) return u;` after Phase 1:** Skipping this causes Phase 2 to return `parent(u)` instead of `u` when one node is an ancestor of the other!
- **Distance between any two tree nodes:** `dist(u, v) = depth[u] + depth[v] - 2 * depth[lca(u, v)]`.

## Compile & Run
```bash
g++ -std=c++17 -O2 lca.cpp -o lca
printf "10 2\n1 2\n1 3\n2 4\n2 5\n3 6\n4 7\n4 8\n5 9\n7 10\n10 9\n10 4\n" | ./lca
# Output:
# 2
# 4
```

## Practice Problems
- [CSES — Company Queries II](https://cses.fi/problemset/task/1688)
- [LeetCode 236 — Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)
