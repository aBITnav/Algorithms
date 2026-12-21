// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Shortest Path in a Directed Acyclic Graph (Topological Sort + Relaxation)
// Time: O(V + E) | Space: O(V + E)
// Bug fix from original: fixed undeclared `a[i][j]` (was `dag[i][j]`) and converted to adjacency list with INF guard.
#include <algorithm>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>

using namespace std;

void dfs_topo(int u, const vector<vector<pair<int, long long>>>& adj,
              vector<bool>& visited, vector<int>& order) {
    visited[u] = true;
    for (const auto& [v, w] : adj[u]) {
        if (!visited[v]) dfs_topo(v, adj, visited, order);
    }
    order.push_back(u);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, src = 0;
    if (!(cin >> n >> m)) return 0;

    vector<vector<pair<int, long long>>> adj(n);
    for (int i = 0; i < m; ++i) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        adj[u].push_back({v, w});
    }

    vector<bool> visited(n, false);
    vector<int> order;
    for (int i = 0; i < n; ++i) {
        if (!visited[i]) dfs_topo(i, adj, visited, order);
    }
    reverse(order.begin(), order.end());

    const long long INF = numeric_limits<long long>::max() / 4;
    vector<long long> dist(n, INF);
    dist[src] = 0;

    for (int u : order) {
        if (dist[u] == INF) continue;
        for (const auto& [v, w] : adj[u]) {
            dist[v] = min(dist[v], dist[u] + w);
        }
    }

    for (int i = 0; i < n; ++i) {
        if (dist[i] == INF) cout << "INF";
        else cout << dist[i];
        cout << (i + 1 == n ? '\n' : ' ');
    }
    return 0;
}
