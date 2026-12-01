// LeetCode 3316. Find Maximum Removals From Source String — Medium
// https://leetcode.com/problems/find-maximum-removals-from-source-string/
// Submission 2207105734 — Accepted, C++
//
// My thinking: a set of target indices can be removed exactly when the
// pattern still matches in what is left, so the best I can do is remove
// every target index except the ones some matching of the pattern is
// forced to use. I therefore find the matching of the pattern into the
// source that uses the fewest target indices: a one-dimensional DP over
// the pattern prefix, scanning the source once, where matching a source
// character costs 1 if its index is a target and 0 otherwise. The
// answer is the number of target indices minus that minimum cost.

class Solution {
public:
    int maxRemovals(string source, string pattern, vector<int>& targetIndices) {
        int n = source.size();
        int m = pattern.size();
        vector<char> isTarget(n, 0);
        for (int idx : targetIndices) isTarget[idx] = 1;
        const int INF = 1e9;
        vector<int> dp(m + 1, INF);
        dp[0] = 0;
        for (int i = 0; i < n; i++) {
            int cost = isTarget[i] ? 1 : 0;
            for (int j = m - 1; j >= 0; j--) {
                if (source[i] == pattern[j] && dp[j] != INF) {
                    dp[j + 1] = min(dp[j + 1], dp[j] + cost);
                }
            }
        }
        return (int)targetIndices.size() - dp[m];
    }
};
