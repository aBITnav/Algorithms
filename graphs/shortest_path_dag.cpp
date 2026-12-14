#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int dag[1000][1000];
vector<int> ts;
vector<bool> visited;

void toposort(int i, int n) {
    visited[i] = false;
    for (int j = 0; j < n; j++) {
        if (visited[j] && dag[i][j] != -1) {
            toposort(j, n);
        }
    }
    ts.push_back(i);
}

int main() {
    const int INF = 10000000;
    int n;
    cin >> n;
    vector<int> dist(n, INF);

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            cin >> dag[i][j];
        }
    }

    visited.assign(n, true);
    toposort(0, n);
    reverse(ts.begin(), ts.end());

    dist[0] = 0;
    for (size_t i = 0; i < ts.size(); i++) {
        int u = ts[i];
        if (dist[u] == INF) continue;
        for (int j = 0; j < n; j++) {
            if (dag[u][j] != -1) {
                dist[j] = min(dist[j], dist[u] + dag[u][j]);
            }
        }
    }

    for (int i = 0; i < n; i++) {
        cout << dist[i] << " ";
    }
    cout << "\n";
    return 0;
}
