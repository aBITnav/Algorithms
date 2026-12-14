# Coin Change (Number of Combinations)

![Coin Change Animation](./animation.gif)

## What It Does & Core Intuition
Counts the number of **distinct unordered combinations** of coins (with unlimited supply of each denomination) that add up to a target `S`.

**The Golden Rule of Loop Order:**
- **Outer loop = coins, Inner loop = sums (`coin .. target`)** → counts **combinations** (`{1, 2}` and `{2, 1}` counted once) because coins are introduced in a fixed canonical order.
- **Outer loop = sums, Inner loop = coins** → counts **permutations** (`1+2` and `2+1` counted separately).

## Step-by-Step Walkthrough (Matches GIF)
Coins `[1, 2, 5]`, Target `S = 5`, base case `dp[0] = 1`:
1. Coin `1`: `dp = [1, 1, 1, 1, 1, 1]`.
2. Coin `2`: `dp = [1, 1, 2, 2, 3, 3]` (using `{1, 2}`, sum `5` has 3 ways).
3. Coin `5`: `dp[5] += dp[0]` → **`4`** total combinations (`1×5`, `2+1×3`, `2+2+1`, `5`).

## Complexity & Trade-offs
- **Time:** `O(N · S)`
- **Space:** `O(S)`

## Common Pitfalls
- **Swapping the two loops** accidentally switches between combinations and permutations.
- **Overflow:** Number of combinations grows rapidly; use `long long` (or take modulo `10⁹ + 7` when required).

## Compile & Run
```bash
g++ -std=c++17 -O2 coin_change.cpp -o coins
printf "3 5\n1 2 5\n" | ./coins
# Output: 4
```

## Practice Problems
- [LeetCode 518 — Coin Change II](https://leetcode.com/problems/coin-change-ii/)
- [CSES — Coin Combinations II](https://cses.fi/problemset/task/1636)
