// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// 2D Fenwick Tree (2D Binary Indexed Tree)
// Supports point updates and 2D submatrix sum queries in O(log N * log M).
// Bug fix from original: preserve inner column index `j` across outer `i` iterations.
#include <iostream>
#include <string>
#include <vector>

using namespace std;

struct FenwickTree2D {
    int n, m;
    vector<vector<long long>> bit;

    FenwickTree2D(int n, int m) : n(n), m(m), bit(n + 1, vector<long long>(m + 1, 0)) {}

    // Add `delta` at (row, col) [1-indexed]
    void update(int row, int col, long long delta) {
        for (int i = row; i <= n; i += i & -i) {
            for (int j = col; j <= m; j += j & -j) {
                bit[i][j] += delta;
            }
        }
    }

    // Sum of submatrix (1, 1) to (row, col) [1-indexed]
    long long prefix_sum(int row, int col) const {
        long long sum = 0;
        for (int i = row; i > 0; i -= i & -i) {
            for (int j = col; j > 0; j -= j & -j) {
                sum += bit[i][j];
            }
        }
        return sum;
    }

    // Sum of submatrix (r1, c1) to (r2, c2) [1-indexed, inclusive]
    long long range_sum(int r1, int c1, int r2, int c2) const {
        return prefix_sum(r2, c2)
             - prefix_sum(r1 - 1, c2)
             - prefix_sum(r2, c1 - 1)
             + prefix_sum(r1 - 1, c1 - 1);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    if (!(cin >> t)) return 0;
    while (t--) {
        int n;
        cin >> n;
        FenwickTree2D ft(n, n);
        vector<vector<long long>> grid(n, vector<long long>(n, 0));

        string cmd;
        while (cin >> cmd && cmd != "END") {
            if (cmd == "SET") {
                int r, c;
                long long val;
                cin >> r >> c >> val;
                long long delta = val - grid[r][c];
                grid[r][c] = val;
                ft.update(r + 1, c + 1, delta);
            } else if (cmd == "SUM") {
                int r1, c1, r2, c2;
                cin >> r1 >> c1 >> r2 >> c2;
                cout << ft.range_sum(r1 + 1, c1 + 1, r2 + 1, c2 + 1) << '\n';
            }
        }
    }
    return 0;
}
