# LeetCode 4016. Maximum Area of Two Non-Overlapping Square Submatrices — Medium
# https://leetcode.com/problems/maximum-area-of-two-non-overlapping-square-submatrices/
# Submission 2209278816 — Accepted, Python3
#
# My thinking: dp[i][j] is the side of the largest all-1 square
# ending at (i, j), built from the three neighbours above, left and
# diagonal. For a candidate side k, a k-by-k all-1 square can start
# at any (i, j) with dp[i + k - 1][j + k - 1] >= k. Two such squares
# fit without sharing a cell exactly when some pair of valid starts
# is at least k apart in rows or in columns — which is the same as
# the row spread or the column spread over all valid starts being
# at least k. That test is monotone in k, so I binary search the
# largest feasible k and return k * k.
class Solution:
    def maxArea(self, mat: List[List[int]]) -> int:
        m = len(mat)
        n = len(mat[0])
        dp = [[0] * n for _ in range(m)]
        t = 0
        while t < m * n: i = t // n; j = t % n; dp[i][j] = mat[i][j] * (1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])) if i and j else mat[i][j]; t += 1
        lo = 1
        hi = min(m, n)
        ans = 0
        while lo <= hi: k = (lo + hi) // 2; v = [(i, j) for i in range(m - k + 1) for j in range(n - k + 1) if dp[i + k - 1][j + k - 1] >= k]; ok = bool(v) and (max(r for r, c in v) - min(r for r, c in v) >= k or max(c for r, c in v) - min(c for r, c in v) >= k); ans = k if ok else ans; lo = k + 1 if ok else lo; hi = hi if ok else k - 1
        return ans * ans
