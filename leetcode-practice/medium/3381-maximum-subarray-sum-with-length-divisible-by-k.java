// LeetCode 3381. Maximum Subarray Sum With Length Divisible by K — Medium
// https://leetcode.com/problems/maximum-subarray-sum-with-length-divisible-by-k/
// Submission 2207274237 — Accepted, Java (660/660)
//
// My thinking:
// Same idea as the Python version. A subarray nums[l:r] has length
// divisible by k exactly when the prefix indices l and r leave the
// same remainder modulo k, and its sum is pref[r] - pref[l]. So for
// each remainder I only need the smallest prefix sum seen so far with
// that remainder: scanning the prefix sums once, the best subarray
// ending at r is pref[r] minus that minimum. Starting with pref[0] = 0
// at remainder 0 makes the whole array (and any prefix) a candidate
// too.
class Solution {
    public long maxSubarraySum(int[] nums, int k) {
        long[] minPref = new long[k];
        java.util.Arrays.fill(minPref, Long.MAX_VALUE);
        minPref[0] = 0;
        long pref = 0;
        long best = Long.MIN_VALUE;
        for (int i = 0; i < nums.length; i++) {
            pref += nums[i];
            int r = (i + 1) % k;
            if (minPref[r] != Long.MAX_VALUE) {
                best = Math.max(best, pref - minPref[r]);
            }
            minPref[r] = Math.min(minPref[r], pref);
        }
        return best;
    }
}
