// LeetCode 3034. Number of Subarrays That Match a Pattern I — Medium
// https://leetcode.com/problems/number-of-subarrays-that-match-a-pattern-i/
// Submission 2206385586 — Accepted, Java
//
// My thinking: same idea as the Python version — only the up/down/
// flat steps between neighbours matter, so I compare the pattern
// against the steps of every length m + 1 window directly.
class Solution {
    public int countMatchingSubarrays(int[] nums, int[] pattern) {
        int n = nums.length, m = pattern.length, ans = 0;
        for (int i = 0; i + m < n; i++) {
            boolean ok = true;
            for (int k = 0; k < m; k++) {
                int d = Integer.compare(nums[i + k + 1], nums[i + k]);
                if (d != pattern[k]) { ok = false; break; }
            }
            if (ok) ans++;
        }
        return ans;
    }
}
