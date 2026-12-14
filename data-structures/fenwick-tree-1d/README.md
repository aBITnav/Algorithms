# 1D Fenwick Tree (Binary Indexed Tree)

![1D Fenwick Tree Animation](./animation.gif)

## What It Does & Core Intuition
A **Fenwick Tree** (Binary Indexed Tree / BIT) maintains an array of numbers while supporting **point updates** and **prefix sum queries** in `O(log N)` time using only a single `N + 1` array.

The magic trick is the **lowest set bit**, `lowbit(i) = i & -i`:
- Every 1-indexed cell `BIT[i]` stores the sum of a contiguous block ending at `i` of length `i & -i`: specifically `[i - (i & -i) + 1 .. i]`.
- **Query `prefix_sum(i)`:** Strip off the lowest set bit repeatedly (`i -= i & -i`). Each jump skips an entire pre-summed power-of-2 block. Since `i` has at most `log₂(N)` set bits, a query finishes in `≤ log₂(N)` additions.
- **Update `update(i, delta)`:** Add the lowest set bit repeatedly (`i += i & -i`) to visit every larger block whose range covers index `i`.

## Step-by-Step Walkthrough (Matches GIF)
Given `A[1..8] = [3, 2, -1, 6, 5, 4, -3, 3]`:
1. **`prefix_sum(7)`** (`7 = 0111₂`):
   - `i = 7`: add `BIT[7] = -3` (covers `[7..7]`), jump `7 - 1 = 6`.
   - `i = 6`: add `BIT[6] = 9` (covers `[5..6]`), jump `6 - 2 = 4`.
   - `i = 4`: add `BIT[4] = 10` (covers `[1..4]`), jump `4 - 4 = 0` → **Total = `16`**.
2. **`update(3, +5)`** (`3 = 0011₂`):
   - Update `BIT[3]` (`+5`), jump `3 + 1 = 4` → update `BIT[4]` (`+5`), jump `4 + 4 = 8` → update `BIT[8]` (`+5`).

## Complexity & Trade-offs
| Operation | Fenwick Tree | Segment Tree | Prefix Sum Array |
| :--- | :---: | :---: | :---: |
| Build | `O(N log N)` (or `O(N)`) | `O(N)` | `O(N)` |
| Point Update | **`O(log N)`** (tiny constant) | `O(log N)` | `O(N)` |
| Range Sum Query | **`O(log N)`** | `O(log N)` | `O(1)` |
| Memory | **`1 × N`** | `4 × N` | `1 × N` |

Choose a **Fenwick Tree** over a Segment Tree whenever your operation is **invertible** (like `+` or `XOR`)—it uses 4× less memory, ~10 lines of code, and runs noticeably faster in practice.

## Common Pitfalls
- **Always use 1-based indexing!** Index `0` causes an infinite loop in `update` because `0 + (0 & 0) == 0`.
- **Non-invertible queries:** You cannot compute arbitrary `range_min(l, r)` with `prefix(r) - prefix(l-1)`—use a [Segment Tree](../segment-tree/README.md) instead.

## Compile & Run
```bash
g++ -std=c++17 -O2 fenwick_tree_1d.cpp -o bit1d
printf "8 2\n3 2 -1 6 5 4 -3 3\n2 1 7\n1 3 5\n" | ./bit1d
# Output: 16
```

## Practice Problems
- [CSES — Dynamic Range Sum Queries](https://cses.fi/problemset/task/1648)
- [LeetCode 307 — Range Sum Query (Mutable)](https://leetcode.com/problems/range-sum-query-mutable/)
- [Codeforces — Inversion Counting via BIT](https://codeforces.com/problemset/problem/61/E)
