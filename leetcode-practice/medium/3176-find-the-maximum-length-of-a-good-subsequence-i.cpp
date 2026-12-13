// LeetCode 3176. Find the Maximum Length of a Good Subsequence I — Medium
// https://leetcode.com/problems/find-the-maximum-length-of-a-good-subsequence-i/
// Submission 2206752144 — Accepted, C++
//
// My thinking: same idea as the Python version — dp[t][x] is
// the best length of a good subsequence with t changes ending
// in value x; extending with x continues an x-ending
// subsequence or starts from the best (t - 1)-change
// subsequence ending in a different value, found in O(1) via
// the best and second-best ending values per t.

class Solution {
public:
    int maximumLength(vector<int>& nums, int k) {
        vector<unordered_map<int, int>> dp(k + 1);
        vector<pair<int, int>> best(k + 1, {-1, 0});
        vector<int> second(k + 1, 0);
        int ans = 0;
        for (int x : nums) {
            vector<int> nw(k + 1, 0);
            for (int t = 0; t <= k; t++) {
                int cand = 1;
                auto it = dp[t].find(x);
                if (it != dp[t].end()) cand = it->second + 1;
                if (t > 0) {
                    if (best[t - 1].first != x) cand = max(cand, best[t - 1].second + 1);
                    else cand = max(cand, second[t - 1] + 1);
                }
                nw[t] = cand;
            }
            for (int t = 0; t <= k; t++) {
                auto it = dp[t].find(x);
                int cur = (it == dp[t].end() ? 0 : it->second);
                if (nw[t] > cur) {
                    dp[t][x] = nw[t];
                    if (best[t].first == x) {
                        best[t].second = nw[t];
                    } else if (nw[t] > best[t].second) {
                        second[t] = best[t].second;
                        best[t] = {x, nw[t]};
                    } else if (nw[t] > second[t]) {
                        second[t] = nw[t];
                    }
                }
                ans = max(ans, nw[t]);
            }
        }
        return ans;
    }
};
