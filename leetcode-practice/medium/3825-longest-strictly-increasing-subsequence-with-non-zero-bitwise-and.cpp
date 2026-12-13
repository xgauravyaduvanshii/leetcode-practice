// LeetCode 3825. Longest Strictly Increasing Subsequence With Non-Zero Bitwise AND — Medium
// https://leetcode.com/problems/longest-strictly-increasing-subsequence-with-non-zero-bitwise-and/
// Submission 2208585439 — Accepted, C++ (1016/1016)
//
// My thinking: the AND of a subsequence is non-zero exactly when
// some bit is set in every element of it. So I try each of the 31
// bit positions in turn: among the numbers that have that bit set,
// the longest strictly increasing subsequence is just the classic
// patience-sorting LIS (lower_bound on tails), because every element
// in that filtered list shares the bit and the AND stays non-zero.
// The best LIS over all 31 bits is the answer.
class Solution {
public:
    int longestSubsequence(vector<int>& nums) {
        int ans = 0;
        for (int b = 0; b < 31; ++b) {
            int mask = 1 << b;
            vector<int> tails;
            for (int x : nums) {
                if (x & mask) {
                    auto it = lower_bound(tails.begin(), tails.end(), x);
                    if (it == tails.end()) tails.push_back(x);
                    else *it = x;
                }
            }
            ans = max(ans, (int)tails.size());
        }
        return ans;
    }
};
