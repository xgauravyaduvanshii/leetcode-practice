// LeetCode 4050. Minimum Days to Score Exactly N Points — Medium
// https://leetcode.com/problems/minimum-days-to-score-exactly-n-points/
// Submission 2209344343 — Accepted, C++
//
// My thinking: same idea as the Python version — each earning streak
// of length L scores the triangular number L * (L + 1) / 2 and costs
// L + 1 days (the L earning days plus the skip that resets the streak
// before it). So the problem is an unbounded knapsack over the
// triangular numbers: dp[s] is the minimum days to score exactly s,
// and every streak length L is an item worth T_L points at cost L + 1.
// The final streak needs no trailing skip, so the answer is dp[n] - 1.
class Solution {
public:
    int minDays(int n) {
        const int INF = 1e9;
        vector<int> dp(n + 1, INF);
        dp[0] = 0;
        for (int L = 1; L * (L + 1) / 2 <= n; ++L) {
            int pts = L * (L + 1) / 2;
            int cost = L + 1;
            for (int s = pts; s <= n; ++s) {
                dp[s] = min(dp[s], dp[s - pts] + cost);
            }
        }
        return dp[n] - 1;
    }
};
