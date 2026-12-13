# LeetCode 3742. Maximum Path Score in a Grid — Medium
# https://leetcode.com/problems/maximum-path-score-in-a-grid/
# Submission 2208285047 — Accepted, Python3 (529/529)
#
# My thinking: a path visits m + n - 1 cells, so when
# k is at least that large the cost never binds and a
# plain max-score walk (best of top/left plus the cell)
# is enough. Otherwise I keep, for each cell, the best
# score for every exact cost up to k, rolling two rows:
# from the top or the left, shifted by the cell's cost
# (0 for a 0 cell, 1 otherwise), plus the cell's value.
# For large k the same table is built with numpy,
# vectorised over the cost axis; for small k the loops
# run in plain Python. The answer is the best score at
# the last cell, or -1 when no cost fits.
class Solution:
    def maxPathScore(self, grid: List[List[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        NEG = -10 ** 9
        if k >= m + n - 1:
            dp = [[0] * n for _ in range(m)]
            for i in range(m):
                for j in range(n):
                    if i == 0 and j == 0:
                        dp[i][j] = grid[i][j]
                    elif i == 0:
                        dp[i][j] = dp[i][j - 1] + grid[i][j]
                    elif j == 0:
                        dp[i][j] = dp[i - 1][j] + grid[i][j]
                    else:
                        dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]) + grid[i][j]
            return dp[m - 1][n - 1]
        K = min(k, m + n - 1)
        try:
            import numpy as np
        except Exception:
            np = None
        if np is not None and K > 30:
            prev = np.full((n, K + 1), NEG, dtype=np.int32)
            for i in range(m):
                cur = np.full((n, K + 1), NEG, dtype=np.int32)
                for j in range(n):
                    v = grid[i][j]
                    cost = 0 if v == 0 else 1
                    if i == 0 and j == 0:
                        cur[j, 0] = 0
                        continue
                    best = np.full(K + 1, NEG, dtype=np.int32)
                    if i > 0:
                        up = prev[j]
                        if cost == 0:
                            best = np.maximum(best, up)
                        else:
                            best[1:] = np.maximum(best[1:], up[:-1])
                    if j > 0:
                        left = cur[j - 1]
                        if cost == 0:
                            best = np.maximum(best, left)
                        else:
                            best[1:] = np.maximum(best[1:], left[:-1])
                    cur[j] = np.where(best < NEG // 2, NEG, best + v)
                prev = cur
            ans = int(np.max(prev[n - 1]))
            return ans if ans != NEG else -1
        prev = [[NEG] * (K + 1) for _ in range(n)]
        for i in range(m):
            cur = [[NEG] * (K + 1) for _ in range(n)]
            for j in range(n):
                v = grid[i][j]
                cost = 0 if v == 0 else 1
                if i == 0 and j == 0:
                    cur[j][0] = 0
                    continue
                row = cur[j]
                for c in range(cost, K + 1):
                    best = NEG
                    if i > 0 and prev[j][c - cost] > best:
                        best = prev[j][c - cost]
                    if j > 0 and cur[j - 1][c - cost] > best:
                        best = cur[j - 1][c - cost]
                    if best != NEG:
                        row[c] = best + v
            prev = cur
        ans = max(prev[n - 1])
        return ans if ans != NEG else -1
