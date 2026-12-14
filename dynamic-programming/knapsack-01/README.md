# 0/1 Knapsack (Space-Optimized 1D DP)

![0/1 Knapsack Animation](./animation.gif)

## What It Does & Core Intuition
Given `N` items with `(weight[i], value[i])` and capacity `W`, choose each item **at most once** to maximize total value without exceeding `W`.

Rather than allocating a full `N × W` table, we compress it to a **1D array `dp[0..W]`**:
- `dp[w]` = best achievable value using items considered so far with capacity `≤ w`.
- **Why sweep `w` backwards (`W` down to `weight[i]`)?** When computing `dp[w] = max(dp[w], dp[w - weight[i]] + value[i])`, `dp[w - weight[i]]` has **not yet been updated** for item `i`, so it represents the previous row (`i - 1`), guaranteeing item `i` is picked at most once! (Sweeping *forwards* turns it into Unbounded Knapsack.)

## Step-by-Step Walkthrough (Matches GIF)
Items `(2, 3)`, `(3, 4)`, `(4, 5)` with capacity `W = 5`:
1. Item #1 `(w=2, v=3)`: backward sweep sets `dp[2..5] = 3`.
2. Item #2 `(w=3, v=4)`: `dp[5] = max(3, dp[2] + 4) = 7`, `dp[4] = 4`, `dp[3] = 4`.
3. Item #3 `(w=4, v=5)`: `dp[4]` improves `4 → 5`, `dp[5]` stays **`7`** (Items #1 + #2).

## Complexity & Trade-offs
- **Time:** `O(N · W)` (pseudo-polynomial)
- **Space:** `O(W)` (down from `O(N · W)`)
- **If `W` is huge (`10⁹`) but values are small:** Flip the DP state to `dp[val] = minimum weight to achieve value val`!

## Common Pitfalls (Bug Fixed From Original!)
- **`dp[w]` vs `dp[w - 1]`:** The transition MUST be `dp[w] = max(dp[w], dp[w - weight[i]] + value[i])`—comparing against `dp[w - 1]` instead of `dp[w]` accidentally discards better solutions already stored at capacity `w` from earlier items!

## Compile & Run
```bash
g++ -std=c++17 -O2 knapsack_01.cpp -o knapsack
printf "3 5\n2 3\n3 4\n4 5\n" | ./knapsack
# Output: 7
```

## Practice Problems
- [AtCoder Educational DP — D: Knapsack 1](https://atcoder.jp/contests/dp/tasks/dp_d)
- [LeetCode 416 — Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/)
