// LeetCode 3147. Taking Maximum Energy From the Mystic Dungeon — Medium
// https://leetcode.com/problems/taking-maximum-energy-from-the-mystic-dungeon/
// Submission 2206734575 — Accepted, C#
//
// My thinking: same idea as the Python version — the walk from i
// is forced along i, i + k, i + 2k, ..., so walk backwards with
// dp[i] = energy[i] + dp[i + k] and take the largest dp value.

public class Solution {
    public int MaximumEnergy(int[] energy, int k) {
        int n = energy.Length;
        int[] dp = new int[n];
        int ans = int.MinValue;
        for (int i = n - 1; i >= 0; i--) {
            dp[i] = energy[i] + (i + k < n ? dp[i + k] : 0);
            ans = Math.Max(ans, dp[i]);
        }
        return ans;
    }
}
