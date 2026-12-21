// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Diameter of a Tree (Two-Pass DFS)
// Time: O(N) | Space: O(N)
#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

void dfs(int u, int parent, const vector<vector<int>>& adj, vector<int>& dist) {
    for (int v : adj[u]) {
        if (v != parent) {
            dist[v] = dist[u] + 1;
            dfs(v, u, adj, dist);
        }
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<vector<int>> adj(n + 1);
    for (int i = 1; i < n; ++i) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    // Pass 1: Find farthest node `u` from arbitrary root 1
    vector<int> dist(n + 1, 0);
    dfs(1, 0, adj, dist);
    int endpoint_u = 1;
    for (int i = 1; i <= n; ++i) {
        if (dist[i] > dist[endpoint_u]) endpoint_u = i;
    }

    // Pass 2: Find farthest distance from `endpoint_u`
    fill(dist.begin(), dist.end(), 0);
    dfs(endpoint_u, 0, adj, dist);
    int diameter = *max_element(dist.begin() + 1, dist.end());

    cout << diameter << '\n';
    return 0;
}
