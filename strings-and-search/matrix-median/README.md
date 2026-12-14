# Matrix Median (Binary Search on Answer)

![Matrix Median Animation](./animation.gif)

## What It Does & Core Intuition
Given an `R × C` matrix (with `R · C` odd) where **each row is individually sorted**, find the overall median **without flattening or sorting** all `R · C` elements.

**Key Insight (Binary Search on Value Space):**
- The median is the **smallest value `x`** such that at least `required = (R · C + 1) / 2` elements in the matrix are `≤ x`.
- Because each row is sorted, counting elements `≤ mid` in row `r` takes just `O(log C)` via `std::upper_bound`!
- **Why not return immediately when `count == required`?** Because `mid` might not exist in the matrix (e.g., `mid = 4` on `[1, 3, 5]`). Keeping `hi = mid` until `lo == hi` guarantees we converge onto the *smallest* qualifying value—which is mathematically proven to exist inside the matrix!

## Step-by-Step Walkthrough (Matches GIF)
Matrix `[[1, 3, 5], [2, 6, 9], [3, 6, 9]]` (`required = 5`):
1. `[lo=1, hi=9]`, `mid = 5`: row counts `≤ 5` are `3 + 1 + 1 = 5 >= 5` → `hi = 5`.
2. `[lo=1, hi=5]`, `mid = 3`: counts `2 + 1 + 1 = 4 < 5` → `lo = 4`.
3. `[lo=4, hi=5]`, `mid = 4`: counts `2 + 1 + 1 = 4 < 5` → `lo = 5`.
4. `lo == hi == 5` → loop exits and returns **`5`**!

## Complexity & Trade-offs
- **Time:** `O(R · log(C) · log(max - min))` (~`32 · R · log C` for 32-bit ints)
- **Space:** **`O(1)`** auxiliary memory!
- **Comparison:** Flattening & sorting takes `O(R · C · log(R · C))` time and `O(R · C)` space; a min-heap K-way merge takes `O((R · C / 2) log R)`. Binary Search on Answer dominates when `C` is large and memory is tight.

## Common Pitfalls
- **Loop condition `while (lo < hi)`:** Using `lo <= hi` with `hi = mid` causes an infinite loop when `lo == hi`.
- **Overflow-safe midpoint:** Always compute `mid = lo + (hi - lo) / 2` (handles large or negative values cleanly).

## Compile & Run
```bash
g++ -std=c++17 -O2 matrix_median.cpp -o mmed
printf "3 3\n1 3 5\n2 6 9\n3 6 9\n" | ./mmed
# Output: 5
```

## Practice Problems
- [InterviewBit — Matrix Median](https://www.interviewbit.com/problems/matrix-median/)
- [LeetCode 378 — Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/)
