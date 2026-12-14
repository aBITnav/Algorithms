// Tree DFS with subtree-size greedy selection (Codeforces 1336A - Linova and Kingdom)
#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

#define ll long long
#define vi vector<int>
#define pb push_back
#define pii pair<int, int>
#define Fastio ios_base::sync_with_stdio(false); cin.tie(NULL);

using namespace std;

bool comp(pii a, pii b) {
    return a.second > b.second;
}

void countDfs(const vector<vector<int>>& tree, vi& count, vi& visited, int node) {
    visited[node] = 1;
    for (size_t i = 0; i < tree[node].size(); i++) {
        int next = tree[node][i];
        if (visited[next] == 0) {
            countDfs(tree, count, visited, next);
            count[node] += (count[next] + 1);
        }
    }
}

void dfs(const vector<vector<int>>& tree, const vi& isTourist, vi& visited, int node,
         int d, vi& dep, int noOfTourAbove, vi& tourArr) {
    visited[node] = 1;
    dep[node] = d;
    tourArr[node] = noOfTourAbove;

    for (size_t i = 0; i < tree[node].size(); i++) {
        int next = tree[node][i];
        if (visited[next] == 0) {
            int t = noOfTourAbove;
            if (isTourist[node]) ++t;
            dfs(tree, isTourist, visited, next, d + 1, dep, t, tourArr);
            dep[next] = d + 1;
        }
    }
}

int main() {
    Fastio
    int n, k;
    cin >> n >> k;

    vector<vector<int>> tree(n + 1);
    for (int i = 1; i < n; i++) {
        int u, v;
        cin >> u >> v;
        tree[u].pb(v);
        tree[v].pb(u);
    }

    int x = n - k;

    vi count(n + 1, 0);
    vi visited(n + 1, 0);

    countDfs(tree, count, visited, 1);

    vector<pii> arr;
    for (int i = 1; i <= n; i++) {
        arr.pb(make_pair(i, count[i]));
    }
    sort(arr.begin(), arr.end(), comp);

    vector<int> isTourist(n + 1, 0);
    for (int i = 0; i < x; i++) {
        isTourist[arr[i].first] = 1;
    }

    visited.assign(n + 1, 0);
    vi dep(n + 1, 0);
    vi tourArr(n + 1, 0);
    dfs(tree, isTourist, visited, 1, 0, dep, 0, tourArr);

    ll ans = 0;
    for (int i = 1; i <= n; i++) {
        if (isTourist[i] == 0) {
            ans += tourArr[i];
        }
    }
    cout << ans << "\n";

    return 0;
}
