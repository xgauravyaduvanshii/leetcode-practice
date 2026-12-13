// LeetCode 3693. Climbing Stairs II — Medium
// https://leetcode.com/problems/climbing-stairs-ii/
// Submission 2208160292 — Accepted, C# (1005/1005)
//
// My thinking: same idea as the Python version — dynamic
// programming on the steps. dp[j] is the cheapest cost to
// reach step j (dp[0] is 0); to reach step j I come from
// one of the three previous steps i, paying costs[j - 1]
// plus the jump penalty (j - i)^2, so dp[j] is costs[j - 1]
// plus the minimum of dp[i] + (j - i)^2 over those i, and
// the answer is dp[n]. O(n) time, O(n) extra space.
public class Solution {
    public int ClimbStairs(int n, int[] costs) {
        int[] dp = new int[n + 1];
        for (int j = 1; j <= n; j++) {
            int best = int.MaxValue;
            for (int i = Math.Max(0, j - 3); i < j; i++) {
                best = Math.Min(best, dp[i] + (j - i) * (j - i));
            }
            dp[j] = costs[j - 1] + best;
        }
        return dp[n];
    }
}
