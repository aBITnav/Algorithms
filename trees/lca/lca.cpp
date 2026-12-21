// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Lowest Common Ancestor (LCA) via Binary Lifting
// Preprocessing: O(N log N) | Query: O(log N)
#include <iostream>
#include <utility>
#include <vector>

using namespace std;

constexpr int LOG = 20;

void dfs(int u, int parent, const vector<vector<int>>& adj,
         vector<vector<int>>& up, vector<int>& depth) {
    up[u][0] = parent;
    for (int j = 1; j < LOG; ++j) {
        up[u][j] = up[up[u][j - 1]][j - 1];
    }
    for (int v : adj[u]) {
        if (v != parent) {
            depth[v] = depth[u] + 1;
            dfs(v, u, adj, up, depth);
        }
    }
}

int lca(int u, int v, const vector<vector<int>>& up, const vector<int>& depth) {
    if (depth[u] < depth[v]) swap(u, v);

    // 1. Lift `u` up to the same depth as `v`
    int diff = depth[u] - depth[v];
    for (int j = LOG - 1; j >= 0; --j) {
        if (diff & (1 << j)) u = up[u][j];
    }
    if (u == v) return u;

    // 2. Lift `u` and `v` together while their ancestors differ
    for (int j = LOG - 1; j >= 0; --j) {
        if (up[u][j] != up[v][j]) {
            u = up[u][j];
            v = up[v][j];
        }
    }
    return up[u][0];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    if (!(cin >> n >> q)) return 0;

    vector<vector<int>> adj(n + 1);
    for (int i = 1; i < n; ++i) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    vector<vector<int>> up(n + 1, vector<int>(LOG, 0));
    vector<int> depth(n + 1, 0);
    dfs(1, 0, adj, up, depth);

    while (q--) {
        int u, v;
        cin >> u >> v;
        cout << lca(u, v, up, depth) << '\n';
    }
    return 0;
}
