// Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
// Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
// SPDX-License-Identifier: LicenseRef-EASL-1.0
// https://eabhisoft.github.io/eAbhiSoft/license.html

// Prefix Tree (Trie) with Insert, Search, and Prefix Autocomplete
// Bug fix from original: removed out-of-bounds loop over empty string array & added clean RAII memory management.
#include <array>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

using namespace std;

struct TrieNode {
    array<unique_ptr<TrieNode>, 26> next{};
    bool is_end = false;
};

class Trie {
public:
    Trie() : root_(make_unique<TrieNode>()) {}

    void insert(const string& word) {
        TrieNode* cur = root_.get();
        for (char ch : word) {
            if (ch < 'a' || ch > 'z') continue;
            int idx = ch - 'a';
            if (!cur->next[idx]) {
                cur->next[idx] = make_unique<TrieNode>();
            }
            cur = cur->next[idx].get();
        }
        cur->is_end = true;
    }

    bool search(const string& word) const {
        const TrieNode* node = traverse(word);
        return node != nullptr && node->is_end;
    }

    vector<string> autocomplete(const string& prefix) const {
        vector<string> results;
        const TrieNode* node = traverse(prefix);
        if (!node) return results;
        string buf = prefix;
        dfs(node, buf, results);
        return results;
    }

private:
    unique_ptr<TrieNode> root_;

    const TrieNode* traverse(const string& s) const {
        const TrieNode* cur = root_.get();
        for (char ch : s) {
            if (ch < 'a' || ch > 'z') return nullptr;
            int idx = ch - 'a';
            if (!cur->next[idx]) return nullptr;
            cur = cur->next[idx].get();
        }
        return cur;
    }

    void dfs(const TrieNode* node, string& cur, vector<string>& results) const {
        if (node->is_end) results.push_back(cur);
        for (int i = 0; i < 26; ++i) {
            if (node->next[i]) {
                cur.push_back(static_cast<char>('a' + i));
                dfs(node->next[i].get(), cur, results);
                cur.pop_back();
            }
        }
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    Trie trie;
    int n;
    if (!(cin >> n)) return 0;
    for (int i = 0; i < n; ++i) {
        string word;
        cin >> word;
        trie.insert(word);
    }

    string prefix;
    if (cin >> prefix) {
        for (const string& match : trie.autocomplete(prefix)) {
            cout << match << '\n';
        }
    }
    return 0;
}
