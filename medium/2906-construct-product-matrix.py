# LeetCode 2906. Construct Product Matrix — Medium
# https://leetcode.com/problems/construct-product-matrix/
# Submission 2206001014 — Accepted, Python3
#
# My thinking: the answer for a cell is the product of every other
# cell, modulo 12345 — and division is off the table because 12345
# is not prime. So I flatten the grid and build prefix and suffix
# products: the product of everything except position k is just
# prefix[k] times suffix[k + 1], all taken modulo 12345.
from typing import List


class Solution:
    def constructProductMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        MOD = 12345
        n = len(grid)
        m = len(grid[0])
        flat = [x for row in grid for x in row]
        N = len(flat)
        prefix = [1] * (N + 1)
        for i in range(N):
            prefix[i + 1] = (prefix[i] * flat[i]) % MOD
        suffix = [1] * (N + 1)
        for i in range(N - 1, -1, -1):
            suffix[i] = (suffix[i + 1] * flat[i]) % MOD
        ans = [[0] * m for _ in range(n)]
        for k in range(N):
            ans[k // m][k % m] = (prefix[k] * suffix[k + 1]) % MOD
        return ans
