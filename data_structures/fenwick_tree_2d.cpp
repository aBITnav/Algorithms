#include <iostream>
#include <string>
#include <vector>

using namespace std;

using ll = long long;

ll query(const vector<vector<ll>>& bit, int i, int j) {
    ll x = 0;
    for (int ii = i; ii > 0; ii -= ii & -ii) {
        for (int jj = j; jj > 0; jj -= jj & -jj) {
            x += bit[ii][jj];
        }
    }
    return x;
}

void update(vector<vector<ll>>& bit, int l, int i, int j, ll x) {
    for (int ii = i; ii < l; ii += ii & -ii) {
        for (int jj = j; jj < l; jj += jj & -jj) {
            bit[ii][jj] += x;
        }
    }
}

int main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int t;
    cin >> t;
    while (t--) {
        int n, i, j, y;
        ll x;
        cin >> n;
        n++;
        vector<vector<ll>> bit(n, vector<ll>(n, 0));
        while (true) {
            string in;
            cin >> in;
            if (in == "END") {
                break;
            } else if (in == "SET") {
                cin >> i >> j >> x;
                update(bit, n, i + 1, j + 1, x);
            } else {
                int x1;
                cin >> x1 >> y >> i >> j;
                ll ans = query(bit, i + 1, j + 1) + query(bit, x1, y)
                       - query(bit, x1, j + 1) - query(bit, i + 1, y);
                cout << ans << "\n";
            }
        }
    }
    return 0;
}
