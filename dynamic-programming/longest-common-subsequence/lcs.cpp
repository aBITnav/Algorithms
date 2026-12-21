// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Longest Common Subsequence (LCS) with Direction-Table Reconstruction
// Time: O(M * N) | Space: O(M * N)
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string x, y;
    if (!(cin >> x >> y)) return 0;

    int m = static_cast<int>(x.size());
    int n = static_cast<int>(y.size());

    vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));
    // Direction markers (numpad convention from original): 7 = diag, 8 = up, 4 = left
    vector<vector<int>> dir(m + 1, vector<int>(n + 1, 0));

    for (int i = 1; i <= m; ++i) {
        for (int j = 1; j <= n; ++j) {
            if (x[i - 1] == y[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1] + 1;
                dir[i][j] = 7;
            } else if (dp[i - 1][j] >= dp[i][j - 1]) {
                dp[i][j] = dp[i - 1][j];
                dir[i][j] = 8;
            } else {
                dp[i][j] = dp[i][j - 1];
                dir[i][j] = 4;
            }
        }
    }

    // Reconstruct LCS string by walking backwards along `dir`
    string result;
    int i = m, j = n;
    while (i > 0 && j > 0) {
        if (dir[i][j] == 7) {
            result.push_back(x[i - 1]);
            --i;
            --j;
        } else if (dir[i][j] == 8) {
            --i;
        } else {
            --j;
        }
    }
    reverse(result.begin(), result.end());

    cout << dp[m][n] << '\n' << result << '\n';
    return 0;
}
