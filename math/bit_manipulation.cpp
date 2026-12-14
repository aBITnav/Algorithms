// Bit Manipulation: Transform n into (2^k - 1) via alternating XOR and +1 (Codeforces 1152B)
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

string bin(int n) {
    string s;
    while (n) {
        s += static_cast<char>(n % 2 + '0');
        n /= 2;
    }
    reverse(s.begin(), s.end());
    return s;
}

signed main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int n;
    cin >> n;
    vector<int> v;
    int c = 0;
    while (n & (n + 1)) {
        c++;
        if (c % 2) {
            string s = bin(n);
            int i = 0;
            while (i < static_cast<int>(s.size()) && s[i] == '1') i++;
            i = static_cast<int>(s.size()) - i;
            n = n ^ ((1 << i) - 1);
            v.push_back(i);
        } else {
            n++;
        }
    }
    cout << c << "\n";
    for (int i : v) cout << i << " ";
    cout << "\n";
    return 0;
}
