// LeetCode 2871. Split Array Into Maximum Number of Subarrays — Medium
// https://leetcode.com/problems/split-array-into-maximum-number-of-subarrays/
// Submission 2205953771 — Accepted, C++
//
// My thinking: same idea as the Python version — if the AND of the
// whole array is not 0, no split can give every part AND 0, so the
// answer is 1. Otherwise cut the shortest prefix whose AND is 0
// and repeat: the shortest first cut leaves the most room for
// further parts, so the greedy cuts are optimal.
class Solution {
public:
    int maxSubarrays(vector<int>& nums) {
        int total = nums[0];
        for (int x : nums) total &= x;
        if (total != 0) return 1;
        int ans = 0;
        int cur = -1;
        for (int x : nums) {
            cur &= x;
            if (cur == 0) {
                ans++;
                cur = -1;
            }
        }
        return ans;
    }
};
