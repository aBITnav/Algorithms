// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Binary Lifting — k-th Ancestor Queries on a Rooted Tree
// Preprocessing: O(N log N) | Query: O(log N)
#include <iostream>
#include <vector>

using namespace std;

constexpr int LOG = 20;

void dfs(int u, int parent, const vector<vector<int>>& adj, vector<vector<int>>& up) {
    up[u][0] = parent;
    for (int j = 1; j < LOG; ++j) {
        up[u][j] = up[up[u][j - 1]][j - 1];
    }
    for (int v : adj[u]) {
        if (v != parent) dfs(v, u, adj, up);
    }
}

int kth_ancestor(int node, int k, const vector<vector<int>>& up) {
    for (int j = LOG - 1; j >= 0; --j) {
        if (k & (1 << j)) {
            node = up[node][j];
            if (node == 0) return -1;
        }
    }
    return node == 0 ? -1 : node;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    if (!(cin >> n >> q)) return 0;

    vector<vector<int>> adj(n + 1);
    for (int i = 2; i <= n; ++i) {
        int parent;
        cin >> parent;
        adj[i].push_back(parent);
        adj[parent].push_back(i);
    }

    vector<vector<int>> up(n + 1, vector<int>(LOG, 0));
    dfs(1, 0, adj, up);

    while (q--) {
        int node, k;
        cin >> node >> k;
        cout << kth_ancestor(node, k, up) << '\n';
    }
    return 0;
}
