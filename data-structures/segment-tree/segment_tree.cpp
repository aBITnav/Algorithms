// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Segment Tree for Range Minimum Query (RMQ) & Point Update
// Build: O(N) | Query: O(log N) | Update: O(log N)
// Bug fix from original: return LLONG_MAX (identity for min) instead of 0 on empty segments.
#include <algorithm>
#include <climits>
#include <iostream>
#include <vector>

using namespace std;

struct SegmentTree {
    int n;
    vector<long long> tree;

    explicit SegmentTree(const vector<long long>& a) : n(static_cast<int>(a.size()) - 1), tree(4 * n + 4, LLONG_MAX) {
        if (n > 0) build(a, 1, 1, n);
    }

    void build(const vector<long long>& a, int node, int tl, int tr) {
        if (tl == tr) {
            tree[node] = a[tl];
            return;
        }
        int tm = tl + (tr - tl) / 2;
        build(a, 2 * node, tl, tm);
        build(a, 2 * node + 1, tm + 1, tr);
        tree[node] = min(tree[2 * node], tree[2 * node + 1]);
    }

    long long query(int node, int tl, int tr, int l, int r) const {
        if (l > r) return LLONG_MAX;
        if (tl == l && tr == r) return tree[node];
        int tm = tl + (tr - tl) / 2;
        long long left_min = query(2 * node, tl, tm, l, min(r, tm));
        long long right_min = query(2 * node + 1, tm + 1, tr, max(l, tm + 1), r);
        return min(left_min, right_min);
    }

    void update(int node, int tl, int tr, int pos, long long val) {
        if (tl == tr) {
            tree[node] = val;
            return;
        }
        int tm = tl + (tr - tl) / 2;
        if (pos <= tm) {
            update(2 * node, tl, tm, pos, val);
        } else {
            update(2 * node + 1, tm + 1, tr, pos, val);
        }
        tree[node] = min(tree[2 * node], tree[2 * node + 1]);
    }

    long long query(int l, int r) const { return query(1, 1, n, l, r); }
    void update(int pos, long long val) { update(1, 1, n, pos, val); }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    if (!(cin >> n)) return 0;
    vector<long long> a(n + 1);
    for (int i = 1; i <= n; ++i) cin >> a[i];

    SegmentTree st(a);
    cin >> q;
    // Queries:
    //   1 pos val  -> set a[pos] = val
    //   2 l r      -> print min(a[l..r])
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int pos;
            long long val;
            cin >> pos >> val;
            st.update(pos, val);
        } else {
            int l, r;
            cin >> l >> r;
            cout << st.query(l, r) << '\n';
        }
    }
    return 0;
}
