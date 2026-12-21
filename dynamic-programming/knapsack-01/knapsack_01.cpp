// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// 0/1 Knapsack (Space-Optimized 1D Dynamic Programming)
// Time: O(N * W) | Space: O(W)
// Bug fix from original: dp[j] = max(dp[j], dp[j - w[i]] + v[i]) instead of max(dp[j - 1], ...).
#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, capacity;
    if (!(cin >> n >> capacity)) return 0;

    vector<int> weight(n);
    vector<long long> value(n);
    for (int i = 0; i < n; ++i) {
        cin >> weight[i] >> value[i];
    }

    vector<long long> dp(capacity + 1, 0);
    for (int i = 0; i < n; ++i) {
        // Iterate backwards so each item is used at most once
        for (int w = capacity; w >= weight[i]; --w) {
            dp[w] = max(dp[w], dp[w - weight[i]] + value[i]);
        }
    }

    cout << dp[capacity] << '\n';
    return 0;
}
