// LeetCode 3599. Partition Array to Minimize XOR — Medium
// https://leetcode.com/problems/partition-array-to-minimize-xor/
// Submission 2207865910 — Accepted, Java (969/969)
//
// My thinking: same idea as the Python version — the XOR of any
// subarray is a difference of two prefix XORs, so with
// pre[i] = nums[0] ^ ... ^ nums[i-1] the XOR of nums[t..i-1] is
// pre[i] ^ pre[t]. I build a DP over the number of parts: dp[i]
// is the best (smallest possible largest part-XOR) for
// partitioning the first i elements into the current number of
// parts, and the transition tries every last cut t, taking
// max(dp[t], pre[i] ^ pre[t]). Only the previous row is kept.
class Solution {
    public int minXor(int[] nums, int k) {
        int n = nums.length;
        int[] pre = new int[n + 1];
        for (int i = 0; i < n; i++) {
            pre[i + 1] = pre[i] ^ nums[i];
        }
        final int INF = Integer.MAX_VALUE;
        int[] dp = new int[n + 1];
        java.util.Arrays.fill(dp, INF);
        dp[0] = 0;
        for (int part = 1; part <= k; part++) {
            int[] ndp = new int[n + 1];
            java.util.Arrays.fill(ndp, INF);
            for (int i = part; i <= n; i++) {
                int best = INF;
                for (int t = part - 1; t < i; t++) {
                    int cand = Math.max(dp[t], pre[i] ^ pre[t]);
                    if (cand < best) best = cand;
                }
                ndp[i] = best;
            }
            dp = ndp;
        }
        return dp[n];
    }
}
