// LeetCode 2944. Minimum Number of Coins for Fruits — Medium
// https://leetcode.com/problems/minimum-number-of-coins-for-fruits/
// Submission 2206050604 — Accepted, C++
//
// My thinking: same idea as the Python version — buying fruit i
// pays its price and makes the next i fruits free, so the next
// fruit to pay for lies in [i+1, 2i+1]. dp[i] is the price of
// fruit i plus the cheapest dp[j] over that range; dp[1] is the
// answer.
class Solution {
public:
    int minimumCoins(vector<int>& prices) {
        int n = prices.size();
        const int INF = 1e9;
        vector<int> dp(n + 2, 0);
        for (int i = n; i >= 1; --i) {
            int best = INF;
            for (int j = i + 1; j <= min(2 * i + 1, n + 1); ++j) {
                best = min(best, dp[j]);
            }
            dp[i] = prices[i - 1] + best;
        }
        return dp[1];
    }
};
