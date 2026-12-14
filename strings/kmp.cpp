#include <iostream>
#include <string>
#include <vector>

using namespace std;

vector<int> kmp(const string& s) {
    int n = static_cast<int>(s.size());
    vector<int> pi(n, 0);
    for (int i = 1; i < n; i++) {
        int j = pi[i - 1];
        while (j > 0 && s[i] != s[j]) {
            j = pi[j - 1];
        }
        if (s[i] == s[j]) j++;
        pi[i] = j;
    }
    return pi;
}

int main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    string s;
    if (cin >> s) {
        vector<int> pi = kmp(s);
        for (int x : pi) cout << x << " ";
        cout << "\n";
    }
    return 0;
}
