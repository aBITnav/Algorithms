#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int findMedian(vector<vector<int>>& A);
};

int Solution::findMedian(vector<vector<int>>& A) {
    int m = static_cast<int>(A.size());
    int n = static_cast<int>(A[0].size());

    // median is the middle of a sorted list of numbers. So, median
    // is greater than or equal to half of N + 1 numbers or more
    // eg. 123 4 567, N = 7, median is greater than or equal 4 numbers
    // eg. 123 4 444, N = 7, median is greater than or equal to 7 numbers
    // So to find the median, we need to find a number that is
    // greater than or equal to at least half of N + 1 numbers
    int max_val = A[0][0], min_val = A[0][0];

    // Let's try to apply binary search to find that mid element
    // Let's find the min and max of the array. Since each row is
    // already sorted, the first element is the smallest and the last
    // element is the biggest in the row. So, we only need to compare
    // the first element of every row to find the smallest element and
    // compare the last element of every row to find the largest
    for (int i = 0; i < m; i++) {
        if (A[i][0] < min_val) min_val = A[i][0];
        if (A[i][n - 1] > max_val) max_val = A[i][n - 1];
    }

    // mid has to be greater than or equal half the elements
    int required = (m * n + 1) / 2;
    // min_val <= max_val will fail when we have the median no. before the mid
    // position to after the mid position
    // eg. 113 3 333, here, initially mid is 2, since its sum < required
    // min becomes 3. max is 3. mid is 3. Since sum > required for 3
    // max is 3. Again mid is 3, again max is 3.. this goes into an
    // infinite loop. And anyway if the median exists between 3 and 3
    // it means the median is 3!, we can exit the loop and print it
    while (min_val < max_val) {
        int sum = 0;
        int mid = min_val + (max_val - min_val) / 2;
        for (int i = 0; i < m; i++) {
            // Count the number of elements lower than or equal to mid
            // i.e How many numbers is mid greater than or equal to
            // in each row using upper_bound function in STL
            sum += static_cast<int>(upper_bound(A[i].begin(), A[i].end(), mid) - A[i].begin());
        }
        // If the element is more than or equal the required no. of elements
        // or more, then it is the median candidate (or upper bound on it)
        if (sum >= required) {
            max_val = mid;
        } else {
            min_val = mid + 1;
        }
    }
    // return max_val or min_val, they are the same since we exited the loop on that condition
    return max_val;
}

int main() {
    int m, n;
    if (!(cin >> m >> n) || m <= 0 || n <= 0) return 0;
    vector<vector<int>> A(m, vector<int>(n));
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            cin >> A[i][j];
        }
    }
    Solution sol;
    cout << sol.findMedian(A) << "\n";
    return 0;
}
