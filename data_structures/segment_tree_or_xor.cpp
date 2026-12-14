// Codeforces 339D - Xenia and Bit Operations (Segment Tree with alternating OR/XOR)
#include <iostream>

using namespace std;

using ll = long long;

const int N = 140000;

ll tree[4 * N], a[N];

void build(int n, int tl, int tr, bool op) {
    if (tl == tr) {
        tree[n] = a[tl];
        return;
    }
    int tm = (tl + tr) / 2;
    build(2 * n, tl, tm, !op);
    build(2 * n + 1, tm + 1, tr, !op);
    if (op) tree[n] = tree[2 * n] | tree[2 * n + 1];
    else tree[n] = tree[2 * n] ^ tree[2 * n + 1];
}

void update(int n, int tl, int tr, int pos, ll x, bool op) {
    if (tl == tr) {
        tree[n] = x;
        return;
    }
    int tm = (tl + tr) / 2;
    if (pos <= tm) {
        update(2 * n, tl, tm, pos, x, !op);
    } else {
        update(2 * n + 1, tm + 1, tr, pos, x, !op);
    }
    if (op) tree[n] = tree[2 * n] | tree[2 * n + 1];
    else tree[n] = tree[2 * n] ^ tree[2 * n + 1];
}

int main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int n, q, l;
    ll r;
    cin >> n >> q;
    int p = n;
    int size = (1 << n);
    for (int i = 1; i <= size; i++) cin >> a[i];
    build(1, 1, size, p % 2 != 0);
    while (q--) {
        cin >> l >> r;
        a[l] = r;
        update(1, 1, size, l, r, p % 2 != 0);
        cout << tree[1] << "\n";
    }
    return 0;
}
