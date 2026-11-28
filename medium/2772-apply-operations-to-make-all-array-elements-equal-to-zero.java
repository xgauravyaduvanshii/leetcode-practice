// LeetCode 2772. Apply Operations to Make All Array Elements Equal to Zero — Medium
// https://leetcode.com/problems/apply-operations-to-make-all-array-elements-equal-to-zero/
// Submission 2205268247 — Accepted, Java
//
// My thinking: same idea as the Python version — left to
// right, the remaining value at i forces exactly that many
// length-k operations starting at i; a difference array
// tracks when they stop applying.
class Solution {
    public boolean checkArray(int[] nums, int k) {
        int n = nums.length;
        int[] diff = new int[n + 1];
        long cur = 0;
        for (int i = 0; i < n; i++) {
            cur += diff[i];
            long need = nums[i] + cur;
            if (need < 0) return false;
            if (need > 0) {
                if (i + k > n) return false;
                cur -= need;
                diff[i + k] += (int) need;
            }
        }
        return true;
    }
}
