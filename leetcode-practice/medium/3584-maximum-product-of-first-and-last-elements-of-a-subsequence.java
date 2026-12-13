// LeetCode 3584. Maximum Product of First and Last Elements of a Subsequence — Medium
// https://leetcode.com/problems/maximum-product-of-first-and-last-elements-of-a-subsequence/
// Submission 2207841632 — Accepted, Java (712/712)
//
// My thinking: same idea as the Python version — for a
// subsequence of size m, the first element sits at some i and
// the last at some j with j - i >= m - 1, so for a fixed last
// index j the first index can be any i <= j - m + 1. The best
// product with that j uses the largest or the smallest eligible
// first element, so I scan j from left to right, growing the
// eligible prefix by one index at a time and keeping its running
// max and min, and take the best of nums[j] * prefixMax and
// nums[j] * prefixMin. Products can pass Int range, so the
// arithmetic runs in long, matching the judge's long return type.
class Solution {
    public long maximumProduct(int[] nums, int m) {
        long best = Long.MIN_VALUE;
        long prefMax = nums[0];
        long prefMin = nums[0];
        for (int j = m - 1; j < nums.length; j++) {
            int i = j - m + 1;  // newest index eligible as the first element
            prefMax = Math.max(prefMax, nums[i]);
            prefMin = Math.min(prefMin, nums[i]);
            long cand = Math.max((long) nums[j] * prefMax, (long) nums[j] * prefMin);
            best = Math.max(best, cand);
        }
        return best;
    }
}
