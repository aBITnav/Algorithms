#include <iostream>
#include <string>
#include <vector>

using namespace std;

void reconstruct_lcs(const vector<vector<int>>& di, const string& x, int m, int n, int l, string& s) {
    if (l > 0 && di[m][n] >= 1) {
        if (di[m][n] == 7) {
            s[l - 1] = x[m - 1];
            m -= 1;
            n -= 1;
            l -= 1;
        } else if (di[m][n] == 4) {
            n -= 1;
        } else if (di[m][n] == 8) {
            m -= 1;
        }
        reconstruct_lcs(di, x, m, n, l, s);
    }
}

int main() {
    string x, y;
    cin >> x >> y;
    int m = static_cast<int>(x.size());
    int n = static_cast<int>(y.size());
    vector<vector<int>> c(m + 1, vector<int>(n + 1, 0));
    vector<vector<int>> di(m + 1, vector<int>(n + 1, 0));

    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (x[i - 1] == y[j - 1]) {
                c[i][j] = c[i - 1][j - 1] + 1;
                di[i][j] = 7;
            } else if (c[i - 1][j] >= c[i][j - 1]) {
                c[i][j] = c[i - 1][j];
                di[i][j] = 8;
            } else {
                c[i][j] = c[i][j - 1];
                di[i][j] = 4;
            }
        }
    }

    string s(c[m][n], ' ');
    reconstruct_lcs(di, x, m, n, c[m][n], s);
    cout << c[m][n] << "\n";
    cout << s << "\n";
    return 0;
}
