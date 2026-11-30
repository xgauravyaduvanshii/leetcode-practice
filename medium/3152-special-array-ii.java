// LeetCode 3152. Special Array II — Medium
// https://leetcode.com/problems/special-array-ii/
// Submission 2206737628 — Accepted, Java
//
// My thinking: same idea as the Python version — mark every
// boundary between adjacent elements of the same parity, then a
// prefix sum over the marks answers each query: [l, r] is
// special exactly when it holds no bad boundary.

class Solution {
    public boolean[] isArraySpecial(int[] nums, int[][] queries) {
        int n = nums.length;
        int[] pref = new int[n];
        for (int i = 1; i < n; i++) {
            pref[i] = pref[i - 1] + ((nums[i] % 2) == (nums[i - 1] % 2) ? 1 : 0);
        }
        boolean[] ans = new boolean[queries.length];
        for (int q = 0; q < queries.length; q++) {
            int l = queries[q][0];
            int r = queries[q][1];
            ans[q] = pref[r] - pref[l] == 0;
        }
        return ans;
    }
}
