# Binary Lifting (`k`-th Ancestor Queries)

![Binary Lifting Animation](./animation.gif)

## What It Does & Core Intuition
Walking parent-by-parent to find the `k`-th ancestor of a tree node takes `O(N)` per query. **Binary Lifting** reduces each query to **`O(log N)`** by precomputing power-of-two jump pointers:

- `up[u][j]` = the `2^j`-th ancestor of node `u`.
- Base case: `up[u][0] = parent(u)`.
- Transition: jumping `2^j` steps equals jumping `2^(j-1)` steps twice:
  ```cpp
  up[u][j] = up[up[u][j - 1]][j - 1];
  ```
- **Query `kth_ancestor(u, k)`:** Decompose `k` into binary! Whenever bit `j` of `k` is set, jump `u = up[u][j]`.

## Step-by-Step Walkthrough (Matches GIF)
Querying the **`5`-th ancestor of node `8`** on chain `1–2–3–4–5–6–7–8`:
1. Write `k = 5 = 101₂ = 4 + 1 = 2² + 2⁰`.
2. Bit 2 is `1` → jump 4 steps at once: `8 → up[8][2] = 4` (`k` becomes `1`).
3. Bit 1 is `0` → skip.
4. Bit 0 is `1` → jump 1 step: `4 → up[4][0] = 3` → **Answer = `3`** in 2 jumps!

## Complexity & Trade-offs
- **Preprocessing:** `O(N log N)` time and space (`LOG = 20` covers `N ≤ 10⁶`).
- **Query:** `O(log N)`
- **Extends effortlessly** to [LCA](../lca/README.md) and path-aggregate queries (e.g., max edge weight between `u` and `v`).

## Common Pitfalls
- **Sentinel node `0`:** Setting `up[0][j] = 0` lets out-of-range jumps safely stay at `0` without bounds errors, then return `-1` when `node == 0`.
- **Use `1 << j` carefully** (or `1LL << j` if `k` can exceed `2³⁰`, e.g., functional graphs).

## Compile & Run
```bash
g++ -std=c++17 -O2 binary_lifting.cpp -o blift
printf "8 2\n1 2 3 4 5 6 7\n8 5\n8 9\n" | ./blift
# Output:
# 3
# -1
```

## Practice Problems
- [CSES — Company Queries I](https://cses.fi/problemset/task/1687)
- [LeetCode 1483 — Kth Ancestor of a Tree Node](https://leetcode.com/problems/kth-ancestor-of-a-tree-node/)
