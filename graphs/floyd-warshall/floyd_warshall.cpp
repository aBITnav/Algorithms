// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Floyd-Warshall All-Pairs Shortest Path
// Time: O(V^3) | Space: O(V^2)
// Bug fix from original: replaced non-standard VLA with std::vector and added INF overflow guard.
#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    const long long INF = 1e15;
    int n;
    if (!(cin >> n)) return 0;

    // Input: n x n adjacency matrix (use -1 for no direct edge)
    vector<vector<long long>> dist(n, vector<long long>(n, INF));
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            long long w;
            cin >> w;
            if (i == j) dist[i][j] = 0;
            else if (w != -1) dist[i][j] = w;
        }
    }

    for (int k = 0; k < n; ++k) {
        for (int i = 0; i < n; ++i) {
            if (dist[i][k] == INF) continue;
            for (int j = 0; j < n; ++j) {
                if (dist[k][j] == INF) continue;
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
            }
        }
    }

    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            if (dist[i][j] == INF) cout << "INF";
            else cout << dist[i][j];
            cout << (j + 1 == n ? '\n' : ' ');
        }
    }
    return 0;
}
