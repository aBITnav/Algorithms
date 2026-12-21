// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Travelling Salesman Problem — Held-Karp Bitmask DP
// Upgrades original O(V!) permutation search to O(V^2 * 2^V) exact DP.
#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;

    vector<vector<long long>> cost(n, vector<long long>(n));
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            cin >> cost[i][j];
        }
    }

    const long long INF = numeric_limits<long long>::max() / 4;
    int full_mask = (1 << n) - 1;
    // dp[mask][u] = min cost to start at city 0, visit cities in `mask`, and end at `u`
    vector<vector<long long>> dp(1 << n, vector<long long>(n, INF));
    dp[1][0] = 0;

    for (int mask = 1; mask <= full_mask; ++mask) {
        if (!(mask & 1)) continue;
        for (int u = 0; u < n; ++u) {
            if (dp[mask][u] == INF) continue;
            for (int v = 0; v < n; ++v) {
                if (mask & (1 << v)) continue;
                int next_mask = mask | (1 << v);
                dp[next_mask][v] = min(dp[next_mask][v], dp[mask][u] + cost[u][v]);
            }
        }
    }

    long long ans = INF;
    for (int u = 1; u < n; ++u) {
        if (dp[full_mask][u] != INF) {
            ans = min(ans, dp[full_mask][u] + cost[u][0]);
        }
    }
    if (n == 1) ans = 0;

    cout << ans << '\n';
    return 0;
}
