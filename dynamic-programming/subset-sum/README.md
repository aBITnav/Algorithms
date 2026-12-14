# Subset Sum Enumeration (Bitmask + Pruning)

![Subset Sum Animation](./animation.gif)

## What It Does & Core Intuition
Given an array of `N` positive integers and a target `K`, enumerate **every subset** whose elements sum to `K`.

Every integer `mask` in `[0 .. 2^N - 1]` maps cleanly to a unique subset: bit `j` is `1` iff element `a[j]` is included. While accumulating the subset sum, if all numbers are positive and `sum > K`, we prune early and `break`.

## Step-by-Step Walkthrough (Matches GIF)
Array `[2, 3, 5, 7]`, target `K = 10`:
- `mask = 0011₂` → `{2, 3}` (sum `5` ≠ 10).
- `mask = 0111₂` → `{2, 3, 5}` (sum `10` → **Match!**).
- `mask = 1010₂` → `{3, 7}` (sum `10` → **Match!**).
- `mask = 1100₂` → `{5, 7}` (sum `12 > 10` → **Pruned early!**).

## Complexity & Trade-offs
| Variant | Algorithm | Time |
| :--- | :--- | :---: |
| Enumerate all subsets (`N ≤ 20`) | **Bitmask / Backtracking (this repo)** | `O(N · 2^N)` |
| Decision / Count (`N ≤ 40`, large `K`) | Meet-in-the-Middle | `O(N · 2^(N/2))` |
| Decision / Count (`N · K ≤ 10⁷`) | 1D Boolean / Bitset DP | `O(N · K / 64)` |
| *Contiguous* Subarray Sum == `K` | Prefix Sum + Hash Map | `O(N)` |

## Common Pitfalls
- **Negative numbers disable `if (sum > target) break;` pruning!** Only prune early when all elements are non-negative.
- **Bit shift overflow:** `(1 << n)` overflows 32-bit `int` at `n >= 31`; use `1ULL << n` if needed (though `2^N` enumeration is only practical for `N ≤ 22`).

## Compile & Run
```bash
g++ -std=c++17 -O2 subset_sum.cpp -o subsum
printf "4 10\n2 3 5 7\n" | ./subsum
# Output:
# 2 3 5
# 3 7
```

## Practice Problems
- [CSES — Meet in the Middle](https://cses.fi/problemset/task/1628)
- [LeetCode 40 — Combination Sum II](https://leetcode.com/problems/combination-sum-ii/)
