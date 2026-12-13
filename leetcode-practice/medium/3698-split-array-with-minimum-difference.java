// LeetCode 3698. Split Array With Minimum Difference — Medium
// https://leetcode.com/problems/split-array-with-minimum-difference/
// Submission 2208183685 — Accepted, Java (1004/1004)
//
// My thinking: same idea as the Python version — a split
// after index i is valid exactly when the left part is
// strictly increasing and the right part is strictly
// decreasing. The left part fails only at the first index
// j where nums[j] >= nums[j+1] (badInc, or n - 1 if none),
// so a valid split needs i <= badInc; the right part fails
// only at the last index j where nums[j] <= nums[j+1]
// (badDec, or -1 if none), so a valid split needs
// i >= badDec. Valid splits are therefore i in
// [max(0, badDec), min(n - 2, badInc)], and if that range
// is empty the answer is -1. With prefix sums, the
// difference for a split i is |pref[i+1] -
// (total - pref[i+1])|, and I take the minimum over the
// valid range. Sums can reach 10^10, so all sums use long.
// O(n) time, O(n) extra space.
class Solution {
    public long splitArray(int[] nums) {
        int n = nums.length;
        int badInc = n - 1;
        for (int j = 0; j < n - 1; j++) {
            if (nums[j] >= nums[j + 1]) {
                badInc = j;
                break;
            }
        }
        int badDec = -1;
        for (int j = n - 2; j >= 0; j--) {
            if (nums[j] <= nums[j + 1]) {
                badDec = j;
                break;
            }
        }
        int lo = Math.max(0, badDec);
        int hi = Math.min(n - 2, badInc);
        if (lo > hi) {
            return -1;
        }
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        long total = pref[n];
        long best = Long.MAX_VALUE;
        for (int i = lo; i <= hi; i++) {
            long diff = Math.abs(pref[i + 1] - (total - pref[i + 1]));
            best = Math.min(best, diff);
        }
        return best;
    }
}
