# Knuth-Morris-Pratt (KMP) Pattern Matching

![KMP Animation](./animation.gif)

## What It Does & Core Intuition
Naive substring matching takes `O(N · M)` in the worst case (e.g., searching `"AAAAB"` in `"AAAAAAAAAB"`) because every mismatch throws away all matched work and rewinds the text pointer.

**KMP** achieves guaranteed **`O(N + M)`** time by precomputing the **Prefix Function `π[]`** (also called the LPS — *Longest Proper Prefix which is also a Suffix* — array):
- `π[i]` = length of the longest proper prefix of `s[0..i]` that matches a suffix of `s[0..i]`.
- On a mismatch after `j` matched characters, instead of rewinding the text, we fall back to `j = π[j - 1]` — reusing the longest suffix we ALREADY know matches!
- By forming `pattern + '#' + text` (where `#` never appears in either string), every position where `π[i] == |pattern|` marks an exact match!

## Step-by-Step Walkthrough (Matches GIF)
Searching `pattern = "ABABA"` (`π = [0, 0, 1, 2, 3]`) in `text = "ABABCABABA"`:
1. At index `0`: `"ABAB"` matches (`j = 4`), then `text[4] = 'C' != 'A'`.
2. Instead of shifting by 1 and re-scanning, KMP reads `π[3] = 2` → immediately aligns prefix `"AB"` with the already-matched suffix `"AB"`.
3. `'C'` still doesn't match, so scanning resumes cleanly at index `5`.
4. Full match `"ABABA"` found at **index `5`** — the text pointer never moved backwards once!

## Complexity & Trade-offs
- **Time:** `O(N + M)` (amortized: `j` increases at most `N + M` times, so the `while` fallback loop can decrease `j` at most `N + M` times total!)
- **Space:** `O(N + M)` (or `O(M)` if streaming `text` without concatenation).
- **Bonus uses of `π[]`:** Finding the smallest repeating period of a string (`n - π[n - 1]`), counting distinct substrings, and building finite-state string automata.

## Common Pitfalls
- **Sentinel character `'#'`:** Ensure the separator character cannot appear inside `pattern` or `text` (otherwise `π[i]` could exceed `|pattern|`).

## Compile & Run
```bash
g++ -std=c++17 -O2 kmp.cpp -o kmp
printf "ABABCABABA\nABABA\n" | ./kmp
# Output: 5
```

## Practice Problems
- [CSES — String Matching](https://cses.fi/problemset/task/1753)
- [LeetCode 28 — Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/)
- [Codeforces 126B — Password](https://codeforces.com/problemset/problem/126/B)
