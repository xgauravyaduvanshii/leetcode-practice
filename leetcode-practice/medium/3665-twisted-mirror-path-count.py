# LeetCode 3665. Twisted Mirror Path Count — Medium
# https://leetcode.com/problems/twisted-mirror-path-count/
# Submission 2208059070 — Accepted, Python3 (521/521)
#
# My thinking: from any cell the robot only ever steps right
# or down, and a mirror just redirects the step — entering a
# mirror while moving right turns the robot down, entering
# while moving down turns it right — until it lands on a
# non-mirror cell or leaves the grid. A reflection chain
# always moves to larger row + column, so I can precompute,
# in reverse row-major order, where each of the two steps
# from each cell finally lands: stepping right into a mirror
# at (i, j + 1) is the same as stepping down from that mirror
# cell, and stepping down into a mirror at (i + 1, j) is the
# same as stepping right from it, so each landing reuses the
# already-computed landing of the mirror cell. A step that
# would leave the grid lands nowhere and contributes no
# paths. Then a plain DP in row-major order adds each cell's
# path count to its two landing cells (a landing is always
# strictly later in row-major order, so its count is final
# by the time it is processed), all modulo 1_000_000_007.
# The answer is the count at the bottom-right cell.
# O(m * n) time, O(m * n) extra space.
class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        MOD = 1_000_000_007
        m = len(grid)
        n = len(grid[0])
        # land_right[i][j] / land_down[i][j]: cell finally reached
        # by stepping right / down from (i, j), or None if the
        # reflection chain leaves the grid.
        land_right = [[None] * n for _ in range(m)]
        land_down = [[None] * n for _ in range(m)]
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if j + 1 < n:
                    if grid[i][j + 1] == 0:
                        land_right[i][j] = (i, j + 1)
                    else:
                        land_right[i][j] = land_down[i][j + 1]
                if i + 1 < m:
                    if grid[i + 1][j] == 0:
                        land_down[i][j] = (i + 1, j)
                    else:
                        land_down[i][j] = land_right[i + 1][j]
        ways = [[0] * n for _ in range(m)]
        ways[0][0] = 1
        for i in range(m):
            for j in range(n):
                if ways[i][j] == 0:
                    continue
                for landing in (land_right[i][j], land_down[i][j]):
                    if landing is not None:
                        r, c = landing
                        ways[r][c] = (ways[r][c] + ways[i][j]) % MOD
        return ways[m - 1][n - 1]
