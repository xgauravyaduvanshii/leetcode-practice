// LeetCode 3578. Count Partitions With Max-Min Difference at Most K — Medium
// https://leetcode.com/problems/count-partitions-with-max-min-difference-at-most-k/
// Submission 2207835801 — Accepted, C# (878/878)

// My thinking: same idea as the Python version — dp[i] counts the
// partitions of the first i numbers, and a segment ending at i-1
// can start at any j whose window nums[j..i-1] has max - min <= k.
// Two monotone deques slide that window and prefix sums of dp turn
// each dp[i] into one range sum, all mod 1e9+7. Prefix sums use
// long so the subtraction never goes negative before the mod.
public class Solution {
    public int CountPartitions(int[] nums, int k) {
        const long MOD = 1_000_000_007;
        int n = nums.Length;
        long[] dp = new long[n + 1];
        long[] pref = new long[n + 2]; // pref[i] = dp[0] + ... + dp[i-1]
        dp[0] = 1;
        pref[1] = 1;
        var maxD = new LinkedList<int>(); // decreasing, front is the window max
        var minD = new LinkedList<int>(); // increasing, front is the window min
        int left = 0;
        for (int i = 1; i <= n; i++) {
            int v = nums[i - 1];
            while (maxD.Count > 0 && nums[maxD.Last.Value] <= v) maxD.RemoveLast();
            maxD.AddLast(i - 1);
            while (minD.Count > 0 && nums[minD.Last.Value] >= v) minD.RemoveLast();
            minD.AddLast(i - 1);
            while (nums[maxD.First.Value] - nums[minD.First.Value] > k) {
                if (maxD.First.Value == left) maxD.RemoveFirst();
                if (minD.First.Value == left) minD.RemoveFirst();
                left++;
            }
            dp[i] = (pref[i] - pref[left] + MOD) % MOD;
            pref[i + 1] = (pref[i] + dp[i]) % MOD;
        }
        return (int)dp[n];
    }
}
