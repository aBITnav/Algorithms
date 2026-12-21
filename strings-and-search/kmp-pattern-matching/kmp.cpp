// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Knuth-Morris-Pratt (KMP) Prefix Function & Pattern Matching
// Time: O(N + M) | Space: O(N + M)
#include <iostream>
#include <string>
#include <vector>

using namespace std;

// Computes pi[i] = length of the longest proper prefix of s[0..i]
// that is also a suffix of s[0..i].
vector<int> prefix_function(const string& s) {
    int n = static_cast<int>(s.size());
    vector<int> pi(n, 0);
    for (int i = 1; i < n; ++i) {
        int j = pi[i - 1];
        while (j > 0 && s[i] != s[j]) {
            j = pi[j - 1];
        }
        if (s[i] == s[j]) ++j;
        pi[i] = j;
    }
    return pi;
}

vector<int> kmp_search(const string& text, const string& pattern) {
    if (pattern.empty()) return {};
    string combined = pattern + '#' + text;
    vector<int> pi = prefix_function(combined);
    int m = static_cast<int>(pattern.size());

    vector<int> matches;
    for (int i = m + 1; i < static_cast<int>(combined.size()); ++i) {
        if (pi[i] == m) {
            matches.push_back(i - 2 * m);  // 0-indexed start in `text`
        }
    }
    return matches;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string text, pattern;
    if (!(cin >> text >> pattern)) return 0;

    vector<int> positions = kmp_search(text, pattern);
    for (size_t i = 0; i < positions.size(); ++i) {
        cout << positions[i] << (i + 1 == positions.size() ? '\n' : ' ');
    }
    return 0;
}
