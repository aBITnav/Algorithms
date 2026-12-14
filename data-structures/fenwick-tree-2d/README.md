# 2D Fenwick Tree (2D Binary Indexed Tree)

![2D Fenwick Tree Animation](./animation.gif)

## What It Does & Core Intuition
A **2D Fenwick Tree** extends the 1D BIT to grids: every `bit[i][j]` caches the sum of a rectangle of height `lowbit(i)` and width `lowbit(j)` ending at `(i, j)`.

To answer any submatrix sum `(r1, c1) .. (r2, c2)` in `O(log N · log M)` time, we apply **2D Inclusion-Exclusion** over 4 origin-anchored prefix queries:

```text
sum(r1..r2, c1..c2) = prefix(r2, c2)
                    - prefix(r1 - 1, c2)
                    - prefix(r2, c1 - 1)
                    + prefix(r1 - 1, c1 - 1)
```

## Step-by-Step Walkthrough (Matches GIF)
Querying submatrix `(2, 2) .. (4, 4)` on the 4×4 grid:
1. **`+ prefix(4, 4) = 38`**: includes the whole grid `(1, 1) .. (4, 4)`.
2. **`- prefix(1, 4) = -10`**: removes the top row outside `[2..4]`.
3. **`- prefix(4, 1) = -10`**: removes the left column outside `[2..4]`.
4. **`+ prefix(1, 1) = +2`**: adds back cell `(1, 1)`, which was subtracted twice → **Answer = `20`**.

## Complexity & Trade-offs
- **Point Update:** `O(log N · log M)`
- **Submatrix Sum Query:** `O(log N · log M)`
- **Space:** `O(N · M)`
- **Best for:** Dynamic grids up to ~`2000 × 2000` where both updates and rectangular sum queries are interleaved (e.g., SPOJ `MATSUM`).

## Common Pitfalls (Bug Fixed From Original!)
- **Resetting the inner loop variable `j`:** A classic 2D BIT bug is writing `for (; i > 0; i -= i & -i) for (; j > 0; j -= j & -j)`. On the second iteration of the outer `i` loop, `j` is already `0`, so the inner loop never runs again! Always use fresh loop variables `for (int i = row; ...)` and `for (int j = col; ...)`.
- **`SET` vs `ADD`:** A Fenwick Tree performs additive updates (`delta`). To implement `SET(r, c, new_val)`, track `grid[r][c]` and pass `delta = new_val - grid[r][c]`.

## Compile & Run
```bash
g++ -std=c++17 -O2 fenwick_tree_2d.cpp -o bit2d
printf "1\n4\nSET 1 1 5\nSET 2 2 7\nSUM 1 1 3 3\nEND\n" | ./bit2d
# Output: 12
```

## Practice Problems
- [SPOJ MATSUM — Matrix Summation](https://www.spoj.com/problems/MATSUM/)
- [LeetCode 308 — Range Sum Query 2D (Mutable)](https://leetcode.com/problems/range-sum-query-2d-mutable/)
