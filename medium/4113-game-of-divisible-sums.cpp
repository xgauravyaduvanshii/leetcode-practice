// LeetCode 4113. Game of Divisible Sums — Medium
// https://leetcode.com/problems/game-of-divisible-sums/
// Submission 2209508715 — Accepted, C++
//
// My thinking: same idea as the Python version — let dp[i] be the
// best (current player minus other player) score difference
// achievable from the suffix starting at i. Taking one or two numbers
// with sum s: if s is divisible by 3 the turn passes, so the
// difference is s - dp[next]; otherwise the same player moves again,
// so it is s + dp[next]. I take the better of the two takes.
class Solution {
public:
    long long maxDifference(vector<int>& nums) {
        int n = (int)nums.size();
        vector<long long> dp(n + 2, 0);
        for (int i = n - 1; i >= 0; --i) {
            long long s1 = nums[i];
            long long best = (s1 % 3 == 0) ? (s1 - dp[i + 1]) : (s1 + dp[i + 1]);
            if (i + 1 < n) {
                long long s2 = (long long)nums[i] + nums[i + 1];
                long long cand = (s2 % 3 == 0) ? (s2 - dp[i + 2]) : (s2 + dp[i + 2]);
                if (cand > best) best = cand;
            }
            dp[i] = best;
        }
        return dp[0];
    }
};
