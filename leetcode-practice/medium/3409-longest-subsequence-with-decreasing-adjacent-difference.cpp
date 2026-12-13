// LeetCode 3409. Longest Subsequence With Decreasing Adjacent Difference — Medium
// https://leetcode.com/problems/longest-subsequence-with-decreasing-adjacent-difference/
// Submission 2207315515 — Accepted, C++
//
// My thinking: only the last value and the last absolute difference
// matter for what can come next, and values are at most 300, so I keep
// a table over (last value, last difference): f[v][d] is the longest
// valid subsequence ending with value v whose last difference is exactly
// d, and suf[v][d] is the best of those with last difference at least d.
// Scanning the array left to right, for the current value v every
// earlier value u is a possible predecessor with difference d = |v-u|:
// it extends any subsequence ending at u with last difference >= d to
// length suf[u][d] + 1, or starts a fresh pair of length 2. I collect
// the best length per d first, then merge them into f[v]; the suffix
// table for v is refreshed by walking down from each changed d and
// stopping as soon as the stored suffix best already covers the new
// length. A subsequence of length 1 or 2 is always valid, so the
// answer starts at 1.

class Solution {
public:
    int longestSubsequence(vector<int>& nums) {
        const int V = 300;
        vector<vector<int>> f(V + 1, vector<int>(V + 1, 0));
        vector<vector<int>> suf(V + 1, vector<int>(V + 1, 0));
        vector<int> seen(V + 1, 0);
        vector<int> seenVals;
        int ans = 1;
        for (int v : nums) {
            int cand[301];
            bool has[301] = {};
            for (int u : seenVals) {
                int d = abs(v - u);
                int best = suf[u][d];
                int nl = best ? best + 1 : 2;
                if (!has[d] || nl > cand[d]) {
                    cand[d] = nl;
                    has[d] = true;
                }
            }
            for (int d = 0; d <= V; d++) {
                if (!has[d]) continue;
                int nl = cand[d];
                if (nl > f[v][d]) {
                    f[v][d] = nl;
                    ans = max(ans, nl);
                    for (int d2 = d; d2 >= 0; d2--) {
                        if (suf[v][d2] >= nl) break;
                        suf[v][d2] = nl;
                    }
                }
            }
            if (!seen[v]) {
                seen[v] = 1;
                seenVals.push_back(v);
            }
        }
        return ans;
    }
};
