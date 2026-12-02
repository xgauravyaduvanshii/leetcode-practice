// LeetCode 3603. Minimum Cost Path with Alternating Directions II — Medium
// https://leetcode.com/problems/minimum-cost-path-with-alternating-directions-ii/
// Submission 2207870273 — Accepted, C++ (713/713)
//
// My thinking: same idea as the Python version — entering cell
// (i, j) always costs (i + 1) * (j + 1), and the path must
// alternate move, wait, move, wait, ... so every cell on the path
// except the start and the destination is waited on exactly once,
// paying its waitCost. The total is the sum of the entry costs
// along the path plus the waitCost of every path cell except the
// start and the destination. Entry costs are positive, so the
// cheapest path is a shortest path in the grid: dp[i][j] =
// min(dp[i-1][j], dp[i][j-1]) + entry(i, j) + waitCost[i][j],
// with dp[0][0] = 1. Only one row is kept. The destination's
// wait is never paid, so I subtract waitCost[m-1][n-1] at the
// end. Costs run in long long with a 4e18 INF so no intermediate
// overflows.
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long minCost(int m, int n, vector<vector<int>>& waitCost) {
        const long long INF = (long long)4e18;
        vector<long long> dp(n, INF);
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) {
                    dp[j] = 1;
                    continue;
                }
                long long best = INF;
                if (i > 0) best = min(best, dp[j]);
                if (j > 0) best = min(best, dp[j - 1]);
                dp[j] = best + (long long)(i + 1) * (j + 1) + waitCost[i][j];
            }
        }
        return dp[n - 1] - waitCost[m - 1][n - 1];
    }
};
