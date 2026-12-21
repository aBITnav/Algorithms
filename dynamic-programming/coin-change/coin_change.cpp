// Coin Change — Number of Combinations to Form Target Sum
// Time: O(N * S) | Space: O(S)
#include <iostream>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, target;
    if (!(cin >> n >> target)) return 0;

    vector<int> coins(n);
    for (int i = 0; i < n; ++i) cin >> coins[i];

    vector<long long> dp(target + 1, 0);
    dp[0] = 1;

    // Outer loop over coins ensures combinations (order-independent)
    for (int coin : coins) {
        for (int sum = coin; sum <= target; ++sum) {
            dp[sum] += dp[sum - coin];
        }
    }

    cout << dp[target] << '\n';
    return 0;
}
