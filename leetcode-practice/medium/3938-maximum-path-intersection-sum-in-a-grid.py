# LeetCode 3938. Maximum Path Intersection Sum in a Grid — Medium
# https://leetcode.com/problems/maximum-path-intersection-sum-in-a-grid/
# Submission 2208913731 — Accepted, Python3 (582/582 testcases)
#
# My thinking: the two paths can only meet in one row or one
# column. If two shared cells sat in different rows, player 1
# (who only moves right or down) would need their columns in one
# order while player 2 (who only moves right or up) would need
# them in the opposite order, which forces both cells into the
# same column; the same argument the other way round forces any
# two shared cells in different columns into the same row. So the
# shared cells always form one contiguous stretch of a single row
# or column. A lone shared cell is possible only strictly inside
# the grid: on any border, whichever way a player enters or leaves
# that cell, the neighbouring cell on that side is on the other
# player's route too. Every such row or column stretch of length
# at least two is achievable, and so is every interior cell on its
# own, so the answer is the best length-at-least-two subarray sum
# over all rows and columns — a small change to Kadane's algorithm
# that keeps only subarrays of length two or more — or the best
# strictly interior cell, whichever is larger.
class Solution:
    def maxScore(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def best_segment(values: list[int]) -> int:
            # Largest subarray sum using at least two elements.
            best = values[0] + values[1]
            cur = values[0] + values[1]
            for i in range(2, len(values)):
                cur = max(values[i - 1] + values[i], cur + values[i])
                best = max(best, cur)
            return best

        ans = max(best_segment(row) for row in grid)
        for j in range(n):
            ans = max(ans, best_segment([grid[i][j] for i in range(m)]))
        for i in range(1, m - 1):
            for j in range(1, n - 1):
                ans = max(ans, grid[i][j])
        return ans
