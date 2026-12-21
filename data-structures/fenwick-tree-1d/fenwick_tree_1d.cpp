// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// 1D Fenwick Tree (Binary Indexed Tree)
// Supports point updates and prefix / range sum queries in O(log N).
#include <iostream>
#include <vector>

using namespace std;

struct FenwickTree {
    int n;
    vector<long long> bit;

    explicit FenwickTree(int n) : n(n), bit(n + 1, 0) {}

    // Add `delta` to index `idx` (1-indexed)
    void update(int idx, long long delta) {
        for (; idx <= n; idx += idx & -idx) {
            bit[idx] += delta;
        }
    }

    // Prefix sum of elements in [1..idx]
    long long prefix_sum(int idx) const {
        long long sum = 0;
        for (; idx > 0; idx -= idx & -idx) {
            sum += bit[idx];
        }
        return sum;
    }

    // Range sum of elements in [l..r] (1-indexed, inclusive)
    long long range_sum(int l, int r) const {
        if (l > r) return 0;
        return prefix_sum(r) - prefix_sum(l - 1);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    if (!(cin >> n >> q)) return 0;

    FenwickTree ft(n);
    for (int i = 1; i <= n; ++i) {
        long long val;
        cin >> val;
        ft.update(i, val);
    }

    // Queries:
    //   1 idx delta  -> add delta to a[idx]
    //   2 l r        -> print sum of a[l..r]
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int idx;
            long long delta;
            cin >> idx >> delta;
            ft.update(idx, delta);
        } else {
            int l, r;
            cin >> l >> r;
            cout << ft.range_sum(l, r) << '\n';
        }
    }
    return 0;
}
