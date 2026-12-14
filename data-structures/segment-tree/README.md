# Segment Tree (Range Minimum Query & Point Update)

![Segment Tree Animation](./animation.gif)

## What It Does & Core Intuition
A **Segment Tree** is a binary tree over an array where each node stores the aggregate result (here `min`) of a contiguous range `[tl..tr]`:
- Leaves represent single elements `[i..i]`.
- Every internal node merges its left child `[tl..tm]` and right child `[tm+1..tr]`.
- Because any query interval `[l..r]` decomposes into at most **`4 · log₂(N)`** completely-covered tree nodes, both range queries and point updates run in **`O(log N)`** time.

## Step-by-Step Walkthrough (Matches GIF)
Given `A[1..8] = [5, 2, 8, 1, 4, 7, 3, 6]`:
1. **`query(2, 6)`**:
   - Root `[1..8]` splits into `[1..4]` and `[5..8]`.
   - `[5..6]` is completely inside `[2..6]` → returns `4` without recursing further; `[7..8]` is disjoint → returns `+INF`.
   - `[3..4]` returns `1` and `[2]` returns `2`.
   - Combine: `min(2, 1, 4) = 1`.
2. **`update(4, 9)`**:
   - Descend straight to leaf `[4]`, change `1 → 9`, and recompute only its 3 ancestors (`[3..4]=8`, `[1..4]=2`, `[1..8]=2`).

## Complexity & Trade-offs
- **Build:** `O(N)`
- **Range Query / Point Update:** `O(log N)`
- **Space:** `O(4N)`
- **Works for ANY associative operation:** `min`, `max`, `sum`, `gcd`, matrix multiplication, or even alternating `OR`/`XOR` by tree depth (see the included worked example [`examples/cf_339d.cpp`](./examples/cf_339d.cpp) for Codeforces 339D!).

## Common Pitfalls (Bug Fixed From Original!)
- **Identity element for empty intervals:** For Range *Minimum* Query, `if (l > r)` **must return `+INF` (`LLONG_MAX`)**, NOT `0`! Returning `0` corrupts every query on positive arrays since `min(val, 0) == 0`.
- **Tree array sizing:** Allocate `4 * N` nodes (not `2 * N`) for recursive 1-indexed segment trees so non-power-of-two sizes never overflow.

## Compile & Run
```bash
g++ -std=c++17 -O2 segment_tree.cpp -o segtree
printf "8\n5 2 8 1 4 7 3 6\n3\n2 2 6\n1 4 9\n2 2 6\n" | ./segtree
# Output:
# 1
# 2
```

## Practice Problems
- [Codeforces 339D — Xenia and Bit Operations](./examples/cf_339d.cpp) *(included!)*
- [CSES — Dynamic Range Minimum Queries](https://cses.fi/problemset/task/1649)
