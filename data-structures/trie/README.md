# Trie (Prefix Tree & Autocomplete)

![Trie Animation](./animation.gif)

## What It Does & Core Intuition
A **Trie** stores a set of strings as a rooted tree where every edge corresponds to one character. Words that share a common prefix share the exact same path from the root:
- **Insert / Exact Search:** Walk one edge per character in `O(L)` time—completely independent of how many total words are stored!
- **Prefix Autocomplete:** Walk down the prefix path in `O(|prefix|)`, then run DFS over only that subtree to collect every matching word.

## Step-by-Step Walkthrough (Matches GIF)
1. Insert `"cat"` → creates path `root -> c -> a -> t` and marks `t` as `END`.
2. Insert `"car"` → reuses existing `c -> a` nodes and branches only for `r`.
3. Insert `"dog"` → allocates separate branch `d -> o -> g`.
4. `autocomplete("ca")` → walks `root -> c -> a` in 2 steps and DFS-collects `["car", "cat"]` without ever inspecting `"dog"`.

## Complexity & Trade-offs
| Operation | Time | Space |
| :--- | :---: | :---: |
| Insert / Search word of length `L` | `O(L)` | `O(L)` worst-case new nodes |
| Prefix lookup (`k` matching chars) | `O(|prefix| + output)` | — |

Compared to a hash map (`unordered_set`), a Trie supports **prefix queries, lexicographical iteration, and longest-common-prefix** natively without hash collisions, at the cost of higher memory per node (`26` child pointers for lowercase ASCII).

## Common Pitfalls (Bug Fixed From Original!)
- **Raw `new` memory leaks & out-of-bounds initialization:** Modern C++ `std::unique_ptr<TrieNode>` automatically cleans up the entire tree on destruction. Always validate characters (`'a' <= ch <= 'z'`) before indexing `next[ch - 'a']`.

## Compile & Run
```bash
g++ -std=c++17 -O2 trie.cpp -o trie
printf "3\ncat\ncar\ndog\nca\n" | ./trie
# Output:
# car
# cat
```

## Practice Problems
- [LeetCode 208 — Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)
- [LeetCode 212 — Word Search II](https://leetcode.com/problems/word-search-ii/)
