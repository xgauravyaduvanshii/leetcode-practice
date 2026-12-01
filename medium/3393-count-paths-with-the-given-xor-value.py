# LeetCode 3393. Count Paths With the Given XOR Value — Medium
# https://leetcode.com/problems/count-paths-with-the-given-xor-value/
# Submission 2207286750 — Accepted, Python3
#
# My thinking: I walk the grid once, keeping for each cell how many ways
# reach it with each possible xor value (0..15, since every cell value and
# k are below 16). A cell's xor x can only come from the cell above or the
# cell to the left with xor x ^ value, so I add those two counts mod
# 1e9+7. Only two rows of 16-wide tables are needed, because a cell only
# looks up and left. The answer is the count for the bottom-right cell
# with xor exactly k.

from typing import List


class Solution:
    def countPathsWithXorValue(self, grid: List[List[int]], k: int) -> int:
        MOD = 10 ** 9 + 7
        m, n = len(grid), len(grid[0])
        prev_row = [[0] * 16 for _ in range(n)]
        for i in range(m):
            cur_row = [[0] * 16 for _ in range(n)]
            for j in range(n):
                v = grid[i][j]
                cell = cur_row[j]
                if i == 0 and j == 0:
                    cell[v] = 1
                else:
                    for x in range(16):
                        total = 0
                        if i > 0:
                            total += prev_row[j][x ^ v]
                        if j > 0:
                            total += cur_row[j - 1][x ^ v]
                        cell[x] = total % MOD
            prev_row = cur_row
        return prev_row[n - 1][k]
