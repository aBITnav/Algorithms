#include <algorithm>
#include <climits>
#include <iostream>
#include <string>

using namespace std;

using ll = long long;

const int N = 205001;

ll tree[4 * N], a[N];

void build(int n, int tl, int tr) {
    if (tl == tr) {
        tree[n] = a[tl];
        return;
    }
    int tm = (tl + tr) / 2;
    build(2 * n, tl, tm);
    build(2 * n + 1, tm + 1, tr);
    tree[n] = min(tree[2 * n], tree[2 * n + 1]);
}

ll query(int n, int tl, int tr, int l, int r) {
    if (l > r) return LLONG_MAX;
    if (tl == l && tr == r) return tree[n];
    int tm = (tl + tr) / 2;
    ll al = query(2 * n, tl, tm, l, min(r, tm));
    ll ar = query(2 * n + 1, tm + 1, tr, max(l, tm + 1), r);
    return min(al, ar);
}

void update(int n, int tl, int tr, int pos, ll x) {
    if (tl == tr) {
        tree[n] = x;
        return;
    }
    int tm = (tl + tr) / 2;
    if (pos <= tm) {
        update(2 * n, tl, tm, pos, x);
    } else {
        update(2 * n + 1, tm + 1, tr, pos, x);
    }
    tree[n] = min(tree[2 * n], tree[2 * n + 1]);
}

int main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int n, q;
    string s;
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> a[i];
    build(1, 1, n);
    cin >> q;
    getline(cin, s);
    for (int i = 0; i < q; i++) {
        getline(cin, s);
        size_t b1 = s.find(' ');
        if (b1 == string::npos) continue;
        size_t b2 = s.find(' ', b1 + 1);
        if (b2 != string::npos) {
            int l = stoi(s.substr(0, b1));
            int r = stoi(s.substr(b1 + 1, b2 - b1 - 1));
            ll x = stoll(s.substr(b2 + 1));
            update(1, 1, n, l, x);
            cout << l << " " << r << " " << x << "\n";
        } else {
            int l = stoi(s.substr(0, b1));
            int r = stoi(s.substr(b1 + 1));
            cout << query(1, 1, n, l, r) << "\n";
        }
    }
    return 0;
}
