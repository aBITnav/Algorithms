#include <iostream>
#include <vector>

using namespace std;

const int N = 200100;

vector<int> g[N];
vector<vector<int>> up(N, vector<int>(20));

void dfs(int s, int p) {
    up[s][0] = p;
    for (int i = 1; i < 20; i++) up[s][i] = up[up[s][i - 1]][i - 1];
    for (int i : g[s]) {
        if (i != p) dfs(i, s);
    }
}

int par(int s, long long k) {
    for (int i = 19; i >= 0; i--) {
        if (k >= (1ll << i)) s = up[s][i], k -= (1ll << i);
    }
    return s;
}

int main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int n, q, x;
    cin >> n >> q;
    for (int i = 2; i <= n; i++) {
        cin >> x;
        g[i].push_back(x);
        g[x].push_back(i);
    }
    dfs(1, 0);
    while (q--) {
        int node;
        long long k;
        cin >> node >> k;
        int ans = par(node, k);
        if (!ans) cout << "-1\n";
        else cout << ans << "\n";
    }
    return 0;
}
