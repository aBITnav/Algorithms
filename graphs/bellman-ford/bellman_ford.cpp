// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Bellman-Ford Single-Source Shortest Path (with Negative Cycle Detection)
// Time: O(V * E) | Space: O(V + E)
// Bug fix from original: separate V and E, guard against INF overflow, and detect negative cycles on pass V.
#include <iostream>
#include <limits>
#include <vector>

using namespace std;

struct Edge {
    int u, v;
    long long w;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int v_count, e_count, src = 0;
    if (!(cin >> v_count >> e_count)) return 0;

    vector<Edge> edges(e_count);
    for (int i = 0; i < e_count; ++i) {
        cin >> edges[i].u >> edges[i].v >> edges[i].w;
    }

    const long long INF = numeric_limits<long long>::max() / 4;
    vector<long long> dist(v_count, INF);
    dist[src] = 0;

    // Relax all edges V - 1 times
    for (int pass = 0; pass < v_count - 1; ++pass) {
        bool updated = false;
        for (const auto& edge : edges) {
            if (dist[edge.u] != INF && dist[edge.u] + edge.w < dist[edge.v]) {
                dist[edge.v] = dist[edge.u] + edge.w;
                updated = true;
            }
        }
        if (!updated) break;
    }

    // V-th pass: check for reachable negative-weight cycle
    for (const auto& edge : edges) {
        if (dist[edge.u] != INF && dist[edge.u] + edge.w < dist[edge.v]) {
            cout << "NEGATIVE CYCLE DETECTED\n";
            return 0;
        }
    }

    for (int i = 0; i < v_count; ++i) {
        if (dist[i] == INF) cout << "INF";
        else cout << dist[i];
        cout << (i + 1 == v_count ? '\n' : ' ');
    }
    return 0;
}
