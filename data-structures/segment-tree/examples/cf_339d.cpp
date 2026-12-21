// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Worked Example: Codeforces 339D — Xenia and Bit Operations
// Segment Tree where merge alternates between bitwise OR and bitwise XOR by depth.
#include <iostream>
#include <vector>

using namespace std;

vector<long long> seg_tree;
vector<long long> arr;

void build(int node, int tl, int tr, bool use_or) {
    if (tl == tr) {
        seg_tree[node] = arr[tl];
        return;
    }
    int tm = tl + (tr - tl) / 2;
    build(2 * node, tl, tm, !use_or);
    build(2 * node + 1, tm + 1, tr, !use_or);
    seg_tree[node] = use_or ? (seg_tree[2 * node] | seg_tree[2 * node + 1])
                            : (seg_tree[2 * node] ^ seg_tree[2 * node + 1]);
}

void update(int node, int tl, int tr, int pos, long long val, bool use_or) {
    if (tl == tr) {
        seg_tree[node] = val;
        return;
    }
    int tm = tl + (tr - tl) / 2;
    if (pos <= tm) {
        update(2 * node, tl, tm, pos, val, !use_or);
    } else {
        update(2 * node + 1, tm + 1, tr, pos, val, !use_or);
    }
    seg_tree[node] = use_or ? (seg_tree[2 * node] | seg_tree[2 * node + 1])
                            : (seg_tree[2 * node] ^ seg_tree[2 * node + 1]);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int p, q;
    if (!(cin >> p >> q)) return 0;
    int n = 1 << p;
    arr.assign(n + 1, 0);
    seg_tree.assign(4 * n + 4, 0);

    for (int i = 1; i <= n; ++i) cin >> arr[i];
    build(1, 1, n, (p % 2) == 1);

    while (q--) {
        int pos;
        long long val;
        cin >> pos >> val;
        arr[pos] = val;
        update(1, 1, n, pos, val, (p % 2) == 1);
        cout << seg_tree[1] << '\n';
    }
    return 0;
}
