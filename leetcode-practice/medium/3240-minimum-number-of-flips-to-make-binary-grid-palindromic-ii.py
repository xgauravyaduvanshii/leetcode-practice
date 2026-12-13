# LeetCode 3240. Minimum Number of Flips to Make Binary Grid Palindromic II — Medium
# https://leetcode.com/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-ii/
# Submission 2206946664 — Accepted, Python3
#
# My thinking: row and column palindromes together force each group
# of four mirrored cells to be all equal, and a group of four made
# all 1s adds a multiple of 4 to the total, so the groups never
# break the divisibility rule. The only things that can break it
# are the pairs on the middle row or column — each pair made 1
# adds 2 — and the centre cell, which must be 0 because a single
# 1 there can never be fixed by pairs. So I price every group and
# pair at its cheapest, then, if the pairs I would make 1 are odd
# in number, flip the cheapest pair to fix the parity.

from typing import List


class Solution:
    def minFlips(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        for i in range(m // 2):
            for j in range(n // 2):
                ones = grid[i][j] + grid[i][n - 1 - j] + grid[m - 1 - i][j] + grid[m - 1 - i][n - 1 - j]
                ans += min(ones, 4 - ones)
        diffs = []
        if m % 2 == 1:
            i = m // 2
            for j in range(n // 2):
                s = grid[i][j] + grid[i][n - 1 - j]
                ans += min(s, 2 - s)
                diffs.append((2 - s) - s)
        if n % 2 == 1:
            j = n // 2
            for i in range(m // 2):
                s = grid[i][j] + grid[m - 1 - i][j]
                ans += min(s, 2 - s)
                diffs.append((2 - s) - s)
        if m % 2 == 1 and n % 2 == 1:
            ans += grid[m // 2][n // 2]
        ones_pairs = sum(1 for d in diffs if d < 0)
        if ones_pairs % 2 == 1:
            ans += min(abs(d) for d in diffs)
        return ans
