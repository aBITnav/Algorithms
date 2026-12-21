// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Subset Sum Enumeration via Bitmasks (with Early Pruning)
// Lists all subsets of `a` summing to target `k`.
// Time: O(N * 2^N) | Space: O(N)
#include <iostream>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long target;
    if (!(cin >> n >> target)) return 0;

    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];

    for (int mask = 0; mask < (1 << n); ++mask) {
        vector<long long> subset;
        long long sum = 0;
        bool exceeded = false;
        for (int j = 0; j < n; ++j) {
            if (mask & (1 << j)) {
                subset.push_back(a[j]);
                sum += a[j];
                if (sum > target) {
                    exceeded = true;
                    break;
                }
            }
        }
        if (!exceeded && sum == target) {
            for (size_t idx = 0; idx < subset.size(); ++idx) {
                cout << subset[idx] << (idx + 1 == subset.size() ? '\n' : ' ');
            }
        }
    }
    return 0;
}
