// LeetCode 3196. Maximize Total Cost of Alternating Subarrays — Medium
// https://leetcode.com/problems/maximize-total-cost-of-alternating-subarrays/
// Submission 2206763386 — Accepted, C++
//
// My thinking: same idea as the Python version — dp0/dp1 track
// the best total with the current element added or subtracted;
// a new subarray restarts the sign at +, a continuation flips
// it. long long guards the running sums.

class Solution {
public:
    long long maximumTotalCost(vector<int>& nums) {
        int n = nums.size();
        if (n == 1) return nums[0];
        long long dp0 = (long long)nums[0] + nums[1];
        long long dp1 = (long long)nums[0] - nums[1];
        for (int i = 2; i < n; i++) {
            long long ndp0 = max(dp0, dp1) + nums[i];
            long long ndp1 = dp0 - nums[i];
            dp0 = ndp0;
            dp1 = ndp1;
        }
        return max(dp0, dp1);
    }
};
