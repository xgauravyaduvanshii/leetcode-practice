// LeetCode 2770. Maximum Number of Jumps to Reach the Last Index — Medium
// https://leetcode.com/problems/maximum-number-of-jumps-to-reach-the-last-index/
// Submission 2205261892 — Accepted, C#
//
// My thinking: same idea as the Python version — dp[i] is the
// most jumps reaching i; relax every later j within target,
// and answer dp[n-1] or -1 when unreachable.
public class Solution {
    public int MaximumJumps(int[] nums, int target) {
        int n = nums.Length;
        const int NEG = -1000000000;
        int[] dp = new int[n];
        for (int i = 0; i < n; i++) dp[i] = NEG;
        dp[0] = 0;
        for (int j = 1; j < n; j++) {
            for (int i = 0; i < j; i++) {
                if (dp[i] != NEG && Math.Abs((long)nums[j] - nums[i]) <= target) {
                    dp[j] = Math.Max(dp[j], dp[i] + 1);
                }
            }
        }
        return dp[n - 1] == NEG ? -1 : dp[n - 1];
    }
}
