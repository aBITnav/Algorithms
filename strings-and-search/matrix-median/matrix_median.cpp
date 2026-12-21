// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Median of a Row-Wise Sorted Matrix (Binary Search on Answer)
// Time: O(R * log(C) * log(max - min)) | Space: O(1) auxiliary
#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int find_matrix_median(const vector<vector<int>>& matrix) {
    int rows = static_cast<int>(matrix.size());
    int cols = static_cast<int>(matrix[0].size());

    int lo = matrix[0][0];
    int hi = matrix[0][cols - 1];
    for (int r = 1; r < rows; ++r) {
        lo = min(lo, matrix[r][0]);
        hi = max(hi, matrix[r][cols - 1]);
    }

    // Median is the smallest value `x` with at least (R*C + 1) / 2 elements <= x
    int required = (rows * cols + 1) / 2;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        int count_le = 0;
        for (int r = 0; r < rows; ++r) {
            count_le += static_cast<int>(
                upper_bound(matrix[r].begin(), matrix[r].end(), mid) - matrix[r].begin()
            );
        }
        if (count_le >= required) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    return lo;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int r, c;
    if (!(cin >> r >> c)) return 0;
    vector<vector<int>> matrix(r, vector<int>(c));
    for (int i = 0; i < r; ++i) {
        for (int j = 0; j < c; ++j) {
            cin >> matrix[i][j];
        }
    }

    cout << find_matrix_median(matrix) << '\n';
    return 0;
}
