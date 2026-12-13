// LeetCode 3702. Longest Subsequence With Non-Zero Bitwise XOR — Medium
// https://leetcode.com/problems/longest-subsequence-with-non-zero-bitwise-xor/
// Submission 2208187242 — Accepted, C++ (1003/1003)
//
// My thinking: same idea as the Python version — the XOR of
// the whole array decides everything. If the total XOR is
// non-zero, the whole array works and the answer is n.
// Otherwise, if any element is non-zero, dropping one such
// element leaves a subsequence whose XOR is exactly that
// element, which is non-zero, so the answer is n - 1. If
// every element is 0, no subsequence has a non-zero XOR,
// so the answer is 0. O(n) time, O(1) extra space.
class Solution {
public:
    int longestSubsequence(vector<int>& nums) {
        int total = 0;
        bool hasNonzero = false;
        for (int value : nums) {
            total ^= value;
            if (value != 0) {
                hasNonzero = true;
            }
        }
        if (total != 0) {
            return static_cast<int>(nums.size());
        }
        if (hasNonzero) {
            return static_cast<int>(nums.size()) - 1;
        }
        return 0;
    }
};
