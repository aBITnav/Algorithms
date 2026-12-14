// Count ways to reach sum s using d throws of a 6-sided die (bounded coin change / dice sum DP)
#include <iostream>
#include <vector>

using namespace std;

signed main() {
    int f[] = {1, 2, 3, 4, 5, 6};
    int s, d;
    cin >> s >> d;
    vector<vector<int>> dp(d + 1, vector<int>(s + 1, 0));
    dp[0][0] = 1;
    for (int k = 1; k <= d; k++) {
        for (int i : f) {
            for (int j = i; j <= s; j++) {
                dp[k][j] += dp[k - 1][j - i];
            }
        }
    }

    cout << dp[d][s] << "\n";
    return 0;
}
