#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int n, x, y;
vector<int> g[10002], dis(10002);

void dfs(int u, int p) {
    for (int i : g[u]) {
        if (i != p) {
            dis[i] = dis[u] + 1;
            dfs(i, u);
        }
    }
}

signed main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n;
    for (int i = 1; i < n; i++) {
        cin >> x >> y;
        g[x].push_back(y);
        g[y].push_back(x);
    }
    dfs(1, 0);
    int mx = 0, mxi = 1;
    for (int i = 1; i <= n; i++) {
        if (dis[i] >= mx) {
            mx = dis[i];
            mxi = i;
        }
    }
    for (int i = 1; i <= n; i++) dis[i] = 0;
    dfs(mxi, 0);
    mx = 0;
    for (int i = 1; i <= n; i++) {
        mx = max(mx, dis[i]);
    }
    cout << mx << "\n";
    return 0;
}
