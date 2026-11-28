// LeetCode 2779. Maximum Beauty of an Array After Applying Operation — Medium
// https://leetcode.com/problems/maximum-beauty-of-an-array-after-applying-operation/
// Submission 2205273656 — Accepted, C++
//
// My thinking: same idea as the Python version — sort, then
// the widest window whose ends differ by at most 2k is the
// longest subsequence that can be made equal.
class Solution {
public:
    int maximumBeauty(vector<int>& nums, int k) {
        sort(nums.begin(), nums.end());
        int ans = 0, left = 0;
        for (int right = 0; right < (int)nums.size(); right++) {
            while (nums[right] - nums[left] > 2 * k) left++;
            ans = max(ans, right - left + 1);
        }
        return ans;
    }
};
