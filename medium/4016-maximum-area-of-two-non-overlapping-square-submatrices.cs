// LeetCode 4016. Maximum Area of Two Non-Overlapping Square Submatrices — Medium
// https://leetcode.com/problems/maximum-area-of-two-non-overlapping-square-submatrices/
// Submission 2209282267 — Accepted, C#
//
// My thinking: dp[i][j] is the side of the largest all-1 square
// ending at (i, j), built from the three neighbours above, left and
// diagonal. For a candidate side k, a k-by-k all-1 square can start
// at any (i, j) with dp[i + k - 1][j + k - 1] >= k. Two such squares
// fit without sharing a cell exactly when some pair of valid starts
// is at least k apart in rows or in columns — which is the same as
// the row spread or the column spread over all valid starts being
// at least k. That test is monotone in k, so I binary search the
// largest feasible k and return k * k.
public class Solution {
    public int MaxArea(int[][] mat) {
        int m = mat.Length;
        int n = mat[0].Length;
        int[,] dp = new int[m, n];
        for (int i = 0; i < m; i++) for (int j = 0; j < n; j++) dp[i, j] = mat[i][j] == 0 ? 0 : (i == 0 || j == 0 ? 1 : 1 + Math.Min(dp[i - 1, j], Math.Min(dp[i, j - 1], dp[i - 1, j - 1])));
        int lo = 1;
        int hi = Math.Min(m, n);
        int ans = 0;
        while (lo <= hi) { int k = (lo + hi) / 2; int minR = int.MaxValue; int maxR = int.MinValue; int minC = int.MaxValue; int maxC = int.MinValue; for (int i = 0; i + k <= m; i++) for (int j = 0; j + k <= n; j++) if (dp[i + k - 1, j + k - 1] >= k) { minR = Math.Min(minR, i); maxR = Math.Max(maxR, i); minC = Math.Min(minC, j); maxC = Math.Max(maxC, j); } bool ok = maxR != int.MinValue && (maxR - minR >= k || maxC - minC >= k); if (ok) { ans = k; lo = k + 1; } else hi = k - 1; }
        return ans * ans;
    }
}
