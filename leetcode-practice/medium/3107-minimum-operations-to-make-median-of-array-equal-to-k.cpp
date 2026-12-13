// LeetCode 3107. Minimum Operations to Make Median of Array Equal to K — Medium
// https://leetcode.com/problems/minimum-operations-to-make-median-of-array-equal-to-k/
// Submission 2206692569 — Accepted, C++
//
// My thinking: same idea as the Python version — sort, then if
// the middle element is below k raise every element from the
// middle rightwards that is below k, and if it is above k lower
// every element up to the middle that is above k; the sum of the
// gaps is the minimum.

class Solution {
public:
    long long minOperationsToMakeMedianK(vector<int>& nums, int k) {
        sort(nums.begin(), nums.end());
        int m = nums.size() / 2;
        long long ans = 0;
        if (nums[m] < k) {
            for (int i = m; i < (int)nums.size(); i++) {
                if (nums[i] < k) ans += k - nums[i];
            }
        } else if (nums[m] > k) {
            for (int i = 0; i <= m; i++) {
                if (nums[i] > k) ans += nums[i] - k;
            }
        }
        return ans;
    }
};
