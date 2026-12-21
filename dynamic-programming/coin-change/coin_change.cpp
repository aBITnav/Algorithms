// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Coin Change — Number of Combinations to Form Target Sum
// Time: O(N * S) | Space: O(S)
#include <iostream>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, target;
    if (!(cin >> n >> target)) return 0;

    vector<int> coins(n);
    for (int i = 0; i < n; ++i) cin >> coins[i];

    vector<long long> dp(target + 1, 0);
    dp[0] = 1;

    // Outer loop over coins ensures combinations (order-independent)
    for (int coin : coins) {
        for (int sum = coin; sum <= target; ++sum) {
            dp[sum] += dp[sum - coin];
        }
    }

    cout << dp[target] << '\n';
    return 0;
}
