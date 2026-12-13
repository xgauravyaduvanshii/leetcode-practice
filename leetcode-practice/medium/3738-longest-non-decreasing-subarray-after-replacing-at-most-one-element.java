// LeetCode 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element — Medium
// https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
// Submission 2208281831 — Accepted, Java (579/579)
//
// My thinking: pref[i] is the length of the longest
// non-decreasing run ending at i and suff[i] the longest
// run starting at i, both built in one pass each. The
// best answer with no replacement is the longest run.
// Otherwise I try replacing each position i: the run
// ending just before it (pref[i - 1]) and the run
// starting just after it (suff[i + 1]) can be joined
// through i when nums[i - 1] <= nums[i + 1], because
// then some value between them fits at i; when they
// cannot be joined I can still extend one side by one.
// The longest of those candidates is the answer.
class Solution {
    public int longestSubarray(int[] nums) {
        int n = nums.length;
        if (n <= 2) return n;
        int[] pref = new int[n];
        int[] suff = new int[n];
        for (int i = 0; i < n; i++) {
            pref[i] = 1;
            suff[i] = 1;
        }
        for (int i = 1; i < n; i++) {
            if (nums[i] >= nums[i - 1]) pref[i] = pref[i - 1] + 1;
        }
        for (int i = n - 2; i >= 0; i--) {
            if (nums[i] <= nums[i + 1]) suff[i] = suff[i + 1] + 1;
        }
        int ans = 0;
        for (int v : pref) ans = Math.max(ans, v);
        for (int i = 0; i < n; i++) {
            int left = i > 0 ? pref[i - 1] : 0;
            int right = i < n - 1 ? suff[i + 1] : 0;
            if (left > 0 && right > 0) {
                if (nums[i - 1] <= nums[i + 1]) ans = Math.max(ans, left + 1 + right);
                else ans = Math.max(ans, Math.max(left + 1, right + 1));
            } else if (left > 0) {
                ans = Math.max(ans, left + 1);
            } else if (right > 0) {
                ans = Math.max(ans, right + 1);
            } else {
                ans = Math.max(ans, 1);
            }
        }
        return ans;
    }
}
