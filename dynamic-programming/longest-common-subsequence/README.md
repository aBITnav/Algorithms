# Longest Common Subsequence (LCS)

![LCS Animation](./animation.gif)

## What It Does & Core Intuition
Given two strings `X` (length `M`) and `Y` (length `N`), **LCS** finds the longest subsequence appearing in both in the same relative order (characters need not be contiguous).

`dp[i][j]` = LCS length of prefixes `X[0..i-1]` and `Y[0..j-1]`:
- **Characters match (`X[i-1] == Y[j-1]`):** extend the diagonal `dp[i-1][j-1] + 1` (recorded as numpad `dir = 7 ↖`).
- **Mismatch:** take the better of skipping a character from `X` (`dp[i-1][j]`, `dir = 8 ↑`) or from `Y` (`dp[i][j-1]`, `dir = 4 ←`).
- **Reconstruction:** Walk backwards from `(M, N)` following `dir[][]`, emitting `X[i-1]` on every diagonal (`7`) step, then reverse.

## Step-by-Step Walkthrough (Matches GIF)
Comparing `X = "ABCB"` and `Y = "BDCB"`:
1. Fill rows 1–4 using the 3 transition rules, reaching `dp[4][4] = 3`.
2. Backtrack diagonal matches at `(4, 4) = 'B'`, `(3, 3) = 'C'`, `(2, 1) = 'B'` → reverse to get **`"BCB"`**.

## Complexity & Trade-offs
- **Time:** `O(M · N)`
- **Space:** `O(M · N)` when reconstructing the actual subsequence; drops to `O(min(M, N))` if only the length is needed (or Hirschberg's algorithm for linear-space reconstruction).

## Common Pitfalls
- **Off-by-one indexing:** `dp` is `(M+1) × (N+1)` so row `0` / col `0` represent empty prefixes; string characters are `X[i - 1]` and `Y[j - 1]`.

## Compile & Run
```bash
g++ -std=c++17 -O2 lcs.cpp -o lcs
printf "ABCB\nBDCB\n" | ./lcs
# Output:
# 3
# BCB
```

## Practice Problems
- [LeetCode 1143 — Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)
- [AtCoder Educational DP — F: LCS](https://atcoder.jp/contests/dp/tasks/dp_f)
